"""Real core + Glowback adapter, fork isolation and offline packaging tests."""
import ast
import hashlib
import io
import json
import math
import os
from pathlib import Path
import re
import sys
from contextlib import redirect_stdout
from types import SimpleNamespace
import unittest
from unittest.mock import Mock, patch

from aoc_light_control import LightFXController
from aoc_light_control.protocol import RELEASE
from aoc_light_control.winusb import DeviceInfo

ROOT = Path(__file__).resolve().parents[1]
SOURCE = (ROOT / 'glowback.py').read_text(encoding='utf-8')
compile(SOURCE, 'glowback.py', 'exec')
TREE = ast.parse(SOURCE)
PATH = r'\\?\USB#VID_05F6&PID_AC37&MI_00#private-instance#{guid}'


def definitions(names, namespace=None, imports=False):
    nodes = [node for node in TREE.body
             if isinstance(node, (ast.FunctionDef, ast.ClassDef)) and node.name in names
             or isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id in names for t in node.targets)
             or imports and isinstance(node, ast.ImportFrom) and (node.module or '').startswith('aoc_light_control')]
    ns = dict(os=os, sys=sys, re=re, math=math, NOT_AMBIENT_KINDS={1, 2, 3})
    ns.update(namespace or {})
    exec(compile(ast.Module(body=nodes, type_ignores=[]), 'glowback.py', 'exec'), ns)
    return ns


class AdapterTests(unittest.TestCase):
    def setUp(self):
        self.ns = definitions({'AocWinUSBDevice', 'Lamp', 'wanted', '_norm', 'lamp_uv', 'edge_point',
                               'open_aoc_devices', '_aoc_list'}, imports=True)
        self.transport = Mock()
        self.controller = LightFXController(self.transport, clock=lambda: 0, sleep=lambda _: None)

    def device(self):
        with patch.object(LightFXController, 'open', return_value=self.controller):
            return self.ns['AocWinUSBDevice'](PATH)

    def test_adapter_reaches_real_core_and_captured_packets(self):
        dev = self.device()
        dev.send_all((255, 0, 128))
        calls = self.transport.write.call_args_list
        self.assertEqual(len(calls), 7)
        self.assertEqual(calls[-2].args, (0xE9E0, bytes.fromhex('00000301ff008000d08e')))

    def test_send_averages_rgb_and_ignores_empty_colors(self):
        dev = self.device()
        dev.send([(0, 20, 40), (100, 60, 80)])
        self.assertEqual(self.transport.write.call_args_list[-2].args[1][4:7], bytes((50, 40, 60)))
        self.transport.write.reset_mock()
        dev.send([])
        self.transport.write.assert_not_called()

    def test_pause_release_resume_and_idempotent_close(self):
        dev = self.device()
        dev.set_autonomous(True)
        self.transport.write.assert_not_called()
        dev.send_all((1, 2, 3))
        self.transport.write.reset_mock()
        dev.set_autonomous(True)
        self.assertEqual([c.args for c in self.transport.write.call_args_list], list(RELEASE))
        self.transport.write.reset_mock()
        dev.set_autonomous(False)
        dev.send_all((4, 5, 6))
        self.assertEqual(self.transport.write.call_count, 7)
        dev.close()
        dev.close()
        self.transport.close.assert_called_once()

    def test_one_lamp_means_whole_screen_average(self):
        dev = self.device()
        uv = self.ns['lamp_uv'](dev.lamps)
        self.assertEqual(uv, [(0.5, 0.5)])
        self.assertIsNone(self.ns['edge_point'](*uv[0]))

    def test_filtering_and_known_paths_never_open_devices(self):
        enumerate_mock = self.ns['_aoc_enumerate'] = Mock(return_value=[DeviceInfo(PATH)])
        with patch.object(LightFXController, 'open') as opened:
            self.assertEqual(self.ns['open_aoc_devices']('unrelated'), ([], []))
            enumerate_mock.assert_not_called()
            self.assertEqual(self.ns['open_aoc_devices']('all', [PATH.lower()]), ([], []))
            opened.assert_not_called()

    def test_replug_discovery_recovers_without_taking_over(self):
        discover = self.ns['_aoc_enumerate'] = Mock(side_effect=[[], [DeviceInfo(PATH)]])
        with patch.object(LightFXController, 'open', return_value=self.controller):
            self.assertEqual(self.ns['open_aoc_devices']('05F6:AC37'), ([], []))
            devices, skipped = self.ns['open_aoc_devices']('05F6:AC37')
        self.assertEqual(len(devices), 1)
        self.assertFalse(skipped)
        self.transport.write.assert_not_called()
        devices[0].close()

    def test_busy_device_is_skipped_without_native_path_in_message(self):
        self.ns['_aoc_enumerate'] = Mock(return_value=[DeviceInfo(PATH)])
        with patch.object(LightFXController, 'open', side_effect=OSError(PATH)):
            devices, skipped = self.ns['open_aoc_devices']('all')
        self.assertFalse(devices)
        self.assertEqual(len(skipped), 1)
        self.assertNotIn('private-instance', skipped[0])

    def test_list_closes_devices_when_monitor_lookup_fails(self):
        dev = self.device()
        self.ns.update(open_aoc_devices=lambda _: ([dev], []), list_monitors=lambda: [],
                       pick_monitor=Mock(side_effect=RuntimeError('display lookup failed')))
        with redirect_stdout(io.StringIO()), self.assertRaises(RuntimeError):
            self.ns['_aoc_list'](SimpleNamespace(device='all', screen='auto'))
        self.transport.close.assert_called_once()


class ForkIsolationTests(unittest.TestCase):
    def test_settings_stop_event_and_shortcut_are_separate(self):
        ns = definitions({'PACKAGE', 'LOCAL_APPDATA', 'LOG_DIR', 'LOG_PATH', 'LOG_PREVIOUS',
                          'SETTINGS_PATH', 'START_MENU_LNK', 'STOP_EVENT', 'REPO_URL', '__version__'})
        self.assertIsNone(ns['PACKAGE'])
        self.assertEqual(Path(ns['LOG_DIR']).name, 'GlowbackAOC')
        self.assertEqual(Path(ns['START_MENU_LNK']).name, 'Glowback AOC.lnk')
        self.assertEqual(ns['STOP_EVENT'], r'Local\GlowbackAOC.Stop')
        self.assertEqual(ns['REPO_URL'], 'https://github.com/Sillanmaki/glowback')
        self.assertEqual(ns['__version__'], '0.8.0+aoc.1')

    def test_autostart_only_modifies_fork_registry_value(self):
        registry = Mock()
        registry.OpenKey.return_value.__enter__ = Mock(return_value='key')
        registry.OpenKey.return_value.__exit__ = Mock(return_value=False)
        ns = definitions({'RUN_KEY', 'set_autostart', 'autostart_enabled'},
                         {'subprocess': __import__('subprocess'), 'launch_command': lambda args: ['fork-python', *args]})
        with patch.dict(sys.modules, {'winreg': registry}):
            ns['set_autostart'](True)
            self.assertTrue(ns['autostart_enabled']())
            ns['set_autostart'](False)
        self.assertEqual(registry.SetValueEx.call_args.args[1], 'GlowbackAOC')
        self.assertEqual(registry.QueryValueEx.call_args.args[1], 'GlowbackAOC')
        self.assertEqual(registry.DeleteValue.call_args.args[1], 'GlowbackAOC')

    def test_update_entry_points_cannot_download_or_replace_files(self):
        fetch = Mock()
        ns = definitions({'latest_release', 'apply_update', 'update_checker'}, {'_fetch': fetch})
        for name, args in (('latest_release', ()), ('apply_update', ({'assets': {}},))):
            with self.subTest(name=name), self.assertRaisesRegex(OSError, 'manual updates'):
                ns[name](*args)
        stop = Mock()
        ns['update_checker'](Mock(), stop, Mock())
        stop.wait.assert_not_called()
        fetch.assert_not_called()

    def test_fork_never_migrates_upstream_settings(self):
        ns = definitions({'store_first_run'}, {'PACKAGE': 'unexpected-package'})
        with patch('shutil.copyfile') as copied:
            ns['store_first_run']()
        copied.assert_not_called()

    def test_uninstall_only_targets_fork_data_and_shortcut(self):
        fake_os, fake_shutil = Mock(), Mock()
        ns = definitions({'cmd_uninstall'}, {'os': fake_os, 'sys': SimpleNamespace(frozen=False),
                         'request_stop': lambda **kw: False, 'set_autostart': Mock(),
                         'START_MENU_LNK': 'fork-shortcut', 'LOG_DIR': 'fork-data', 'ha_forget_now': Mock()})
        with patch.dict(sys.modules, {'shutil': fake_shutil}), redirect_stdout(io.StringIO()):
            ns['cmd_uninstall']()
        fake_os.remove.assert_called_once_with('fork-shortcut')
        fake_shutil.rmtree.assert_called_once_with('fork-data', ignore_errors=True)
        ns['set_autostart'].assert_called_once_with(False)

    def test_installer_has_independent_identity(self):
        source = (ROOT / 'installer/glowback.iss').read_text(encoding='utf-8')
        self.assertIn('B0A0C795-D848-4A8F-98C5-51C317562EA6', source)
        self.assertNotIn('8E1F5C2A-6B7D-4E7A-9C51-3F2B7A9D0C41', source)
        self.assertIn('ValueName: "GlowbackAOC"', source)
        self.assertNotIn('ValueName: "Glowback"', source)


class VendorTests(unittest.TestCase):
    def test_bundled_files_and_adapter_match_manifest(self):
        manifest = json.loads((ROOT / 'vendor/aoc-light-control.json').read_text(encoding='utf-8'))
        for name, expected in manifest['files'].items():
            self.assertEqual(hashlib.sha256((ROOT / name).read_bytes()).hexdigest(), expected, name)
        actual = {p.relative_to(ROOT).as_posix() for p in (ROOT / 'aoc_light_control').glob('*.py')}
        actual.add('aoc_light_control/LICENSE')
        self.assertEqual(actual, set(manifest['files']))
        adapter = SOURCE.split('# BEGIN BUNDLED AOC ADAPTER\n', 1)[1].split('# END BUNDLED AOC ADAPTER\n', 1)[0]
        self.assertEqual(hashlib.sha256(adapter.encode('utf-8')).hexdigest(), manifest['adapter_sha256'])


if __name__ == '__main__':
    unittest.main()
