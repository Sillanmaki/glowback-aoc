"""Refresh the bundled AOC core and thin adapter from a reviewed local checkout.

No downloads. --revision verifies every input against the specified Git commit.
"""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[1]
BEGIN = "# BEGIN BUNDLED AOC ADAPTER\n"
END = "# END BUNDLED AOC ADAPTER\n"


def vendor(source, revision=None):
    source = Path(source).resolve()
    paths = sorted((source / 'aoc_light_control').glob('*.py'))
    paths += [source / 'LICENSE', source / 'integrations/glowback/aoc_adapter.py']
    if not paths or not (source / 'aoc_light_control/__init__.py').is_file():
        raise ValueError('Expected an aoc-light-control checkout')
    inputs = {}
    for path in paths:
        data = path.read_bytes()
        if revision:
            committed = subprocess.check_output(['git', '-C', str(source), 'show',
                                                 revision + ':' + path.relative_to(source).as_posix()])
            if committed != data:
                raise ValueError('Source differs from pinned commit: ' + str(path))
        inputs[path.relative_to(source).as_posix()] = data
    adapter = inputs['integrations/glowback/aoc_adapter.py'].decode('utf-8')
    app = ROOT / 'glowback.py'
    text = app.read_text(encoding='utf-8')
    if text.count(BEGIN) != 1 or text.count(END) != 1:
        raise ValueError('Expected exactly one bundled AOC adapter block')
    start, finish = text.index(BEGIN), text.index(END) + len(END)
    updated = text[:start] + BEGIN + adapter.rstrip() + '\n' + END + text[finish:]
    compile(updated, 'glowback.py', 'exec')
    bundled = {}
    for name, data in inputs.items():
        if name == 'integrations/glowback/aoc_adapter.py':
            continue
        target = 'aoc_light_control/LICENSE' if name == 'LICENSE' else name
        destination = ROOT / target
        destination.parent.mkdir(exist_ok=True)
        destination.write_bytes(data)
        bundled[target] = hashlib.sha256(data).hexdigest()
    app.write_bytes(updated.encode('utf-8'))
    manifest = {'source_repository': 'https://github.com/Sillanmaki/aoc-light-control',
                'source_commit': revision, 'files': bundled,
                'adapter_sha256': hashlib.sha256(adapter.encode('utf-8')).hexdigest()}
    (ROOT / 'vendor').mkdir(exist_ok=True)
    (ROOT / 'vendor/aoc-light-control.json').write_bytes((json.dumps(manifest, indent=2) + '\n').encode('utf-8'))
    print('Bundled AOC core and adapter:', revision or 'working tree (pin before publishing)')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source', required=True)
    parser.add_argument('--revision')
    args = parser.parse_args()
    vendor(args.source, args.revision)
