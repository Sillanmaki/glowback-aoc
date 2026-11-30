"""Build an offline Python preview ZIP from the fork's checked-in files."""
import hashlib
from pathlib import Path
import zipfile

ROOT = Path(__file__).resolve().parents[1]


def main():
    files = [ROOT / name for name in ('glowback.py', 'README.md', 'LICENSE',
                                     'start-aoc.cmd', 'list-aoc.cmd', 'stop-aoc.cmd',
                                     'vendor/aoc-light-control.json', 'docs/AOC-WinUSB.md')]
    files += sorted((ROOT / 'aoc_light_control').glob('*.py'))
    files += [ROOT / 'aoc_light_control/LICENSE']
    if not all(path.is_file() for path in files):
        raise ValueError('Required preview files are missing')
    destination = ROOT / 'dist/glowback-aoc-python.zip'
    destination.parent.mkdir(exist_ok=True)
    with zipfile.ZipFile(destination, 'w', zipfile.ZIP_DEFLATED) as archive:
        for path in files:
            archive.write(path, 'glowback-aoc/' + path.relative_to(ROOT).as_posix())
    digest = hashlib.sha256(destination.read_bytes()).hexdigest()
    destination.with_suffix('.zip.sha256').write_text(digest + '  ' + destination.name + '\n', encoding='utf-8')
    print(destination)


if __name__ == '__main__':
    main()
