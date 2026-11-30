# Glowback AOC

An unofficial AOC fork of [Glowback by Ilyomix](https://github.com/Ilyomix/glowback).
Adds the AG276UZD's existing WinUSB lighting interface through the independent
[AOC Light Control](https://github.com/Sillanmaki/aoc-light-control) package.

**AG276UZD support is one whole-monitor RGB zone.** Average mode follows the
whole screen; this does not add individually addressable LEDs.

## Run the Python preview

Requires Windows 10/11, Python 3.9+ and the monitor's USB upstream cable.

1. Download the AOC development branch or the complete Python preview ZIP.
2. Extract the whole folder, including `aoc_light_control` beside `glowback.py`.
3. Exit G-Menu, OpenRGB and other lighting controllers.
4. Run `list-aoc.cmd` to check detection.
5. Run `start-aoc.cmd` to open Glowback AOC in whole-screen average mode.
6. Quit through its tray icon or use `stop-aoc.cmd`.

No package install, new USB driver or runtime source download is needed.
The existing HID LampArray and OpenRGB output backends remain available.

For a console session:

```powershell
py -3 glowback.py --list --openrgb off
py -3 glowback.py --device 05F6:AC37 --screen AG276UZD --openrgb off --mode average --fps 30
py -3 glowback.py --stop
```

The device's AG276QZD2 USB product string does not establish support for that
physical monitor model. Only AG276UZD is the target of this experimental backend.

## Separate from the original app

Settings, logs and pairings are under `%LOCALAPPDATA%\GlowbackAOC`.
The fork has its own stop event, window classes, startup registry value,
Start menu shortcut and installer identity. It does not migrate the original
Glowback's preferences. Do not run both apps against the same physical LEDs.

**Updates are manual.** Stop Glowback AOC and replace the complete extracted
folder with a reviewed newer AOC build. Automatic checks and installation are
disabled, including manual and Home Assistant update entry points. An upstream
update cannot silently remove the bundled AOC support.

The current deliverable is a Python preview. This fork has no Microsoft Store,
SignPath or certified-driver distribution claim.

## Development

```powershell
python -m unittest discover -s tests -v
python tools/make_portable.py
```

AOC protocol and transport changes belong in `Sillanmaki/aoc-light-control`.
Refresh the bundle and adapter with `tools/vendor_aoc.py --source CHECKOUT
--revision COMMIT_SHA`; do not edit the bundled protocol by hand. The manifest
in `vendor/aoc-light-control.json` pins the source commit and file hashes.

[Maintenance notes](docs/FORK-MAINTENANCE.md) describe identities, packaging and
checks. [AOC details](docs/AOC-WinUSB.md) describe the verified protocol scope.

The original protocol and previous preview have physical AG276UZD test results.
**This refactor still needs a fresh visual, sleep/wake and reconnect test.**
Automated tests use fake USB transports and do not change hardware or startup
settings. Sustained 30 Hz output is not guaranteed; record actual measurements.

## Licence and attribution

Original Glowback copyright (c) 2026 Ilyomix, MIT License; see [LICENSE](LICENSE).
The bundled AOC implementation has its own retained MIT notice at
`aoc_light_control/LICENSE`. AOC and Light FX identify the relevant products.
This fork is not affiliated with AOC or endorsed by Glowback's upstream author.
