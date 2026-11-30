"""Build the Windows application and its per-user Inno Setup installer."""
import argparse
import ast
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]


def build(iscc):
    if sys.platform != 'win32' or sys.maxsize <= 2 ** 32:
        raise SystemExit('Build with 64-bit Python on Windows')
    if not iscc or not Path(iscc).is_file():
        raise SystemExit('Pass --iscc with the path to the Inno Setup compiler')
    manifest = json.loads((ROOT / 'vendor/aoc-light-control.json').read_text(encoding='utf-8'))
    if not manifest.get('source_commit'):
        raise ValueError('Pin the bundled AOC source before building')
    for name, digest in manifest['files'].items():
        if hashlib.sha256((ROOT / name).read_bytes()).hexdigest() != digest:
            raise ValueError('Bundled AOC source differs from its manifest: ' + name)

    tree = ast.parse((ROOT / 'glowback.py').read_text(encoding='utf-8'))
    version = next(node.value.value for node in tree.body if isinstance(node, ast.Assign)
                   and any(isinstance(target, ast.Name) and target.id == '__version__' for target in node.targets))
    numbers = re.findall(r'\d+', version)
    file_version = '.'.join((numbers + ['0'] * 4)[:4])
    env = dict(os.environ, PYINSTALLER_CONFIG_DIR=str(ROOT / 'build/pyinstaller-cache'))

    def run(arguments):
        subprocess.run([str(value) for value in arguments], cwd=ROOT, env=env, check=True)

    run([sys.executable, 'installer/version_info.py', version, 'build/version'])
    shutil.copyfile(Path(sys.base_prefix) / 'LICENSE.txt', ROOT / 'build/Python-LICENSE.txt')
    common = [sys.executable, '-m', 'PyInstaller', '--noconfirm', '--clean',
              '--distpath', ROOT / 'dist', '--specpath', ROOT / 'build/spec',
              '--paths', ROOT, '--collect-submodules', 'aoc_light_control',
              '--collect-data', 'aoc_light_control', '--icon', ROOT / 'assets/glowback.ico']
    run(common + ['--onedir', '--windowed', '--name', 'GlowbackAOC',
                  '--workpath', ROOT / 'build/pyinstaller-app',
                  '--version-file', ROOT / 'build/version/app.txt', ROOT / 'glowback.py'])
    run(common + ['--onefile', '--console', '--name', 'glowback-aoc',
                  '--workpath', ROOT / 'build/pyinstaller-cli',
                  '--version-file', ROOT / 'build/version/cli.txt', ROOT / 'glowback.py'])
    output = subprocess.check_output([str(ROOT / 'dist/glowback-aoc.exe'), '--version'],
                                     cwd=ROOT, text=True, timeout=60)
    if version not in output:
        raise ValueError('Compiled application version check failed')
    subprocess.run([str(ROOT / 'dist/GlowbackAOC/GlowbackAOC.exe'), '--version'],
                   cwd=ROOT, timeout=30, check=True)
    run([iscc, '/DMyAppVersion=' + version, '/DMyFileVersion=' + file_version,
         ROOT / 'installer/glowback.iss'])
    installer = ROOT / 'dist/GlowbackAOCSetup.exe'
    digest = hashlib.sha256(installer.read_bytes()).hexdigest()
    installer.with_suffix('.exe.sha256').write_bytes((digest + '  ' + installer.name + '\n').encode('ascii'))
    print('Built:', installer)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--iscc', default=shutil.which('ISCC.exe'))
    args = parser.parse_args()
    build(args.iscc)
