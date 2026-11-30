# Maintenance

## AOC module

Change protocol and WinUSB handling in `Sillanmaki/aoc-light-control`. Refresh
the bundled module and adapter from a committed checkout:

```powershell
python tools/vendor_aoc.py --source ../aoc-light-control --revision COMMIT_SHA
python -m unittest discover -s tests -v
```

The manifest in `vendor/aoc-light-control.json` records the source commit and
file hashes. Do not edit the bundled protocol independently.

## Windows installer

Use 64-bit Windows, Python 3.10+, and Inno Setup 7. Install build dependencies
in a virtual environment, then run:

```powershell
python -m pip install -r installer/requirements.txt
python tools/build_windows.py --iscc "C:\path\to\Inno Setup 7\ISCC.exe"
```

The output is `dist/GlowbackAOCSetup.exe` and its SHA-256 checksum.
The Windows installer workflow builds the same installer on a disposable Windows
runner and checks installation and removal there. Updating the package version on
`main` triggers a pre-release after the build passes. For a manual run, select
`publish` to publish a pre-release; otherwise the installer remains an artifact.

The app, startup value, settings folder and installer AppId belong to this fork.
Home Assistant also uses a separate `aoc_` device prefix. Devices created by older
previews can be removed manually in Home Assistant.
Validate colour output, pause/quit, sleep/wake and reconnect on an AG276UZD before
publishing a release. Automated tests do not establish hardware compatibility.
