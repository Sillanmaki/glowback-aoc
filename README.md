# Glowback AOC

An unofficial AOC fork of [Glowback](https://github.com/Ilyomix/glowback), with
[AOC Light Control](https://github.com/Sillanmaki/aoc-light-control) support for
the AG276UZD's rear RGB lighting.

## Install

Download **GlowbackAOCSetup.exe** from [GitHub Releases](https://github.com/Sillanmaki/glowback-aoc/releases) and run it. It installs the app, a Start menu shortcut and an
uninstaller for your Windows account. Python is included. Starting with Windows
is optional.

Connect the monitor's USB upstream cable and close G-Menu or other apps controlling
the same LEDs. Open **Glowback AOC** from the Start menu.

AG276UZD currently supports one whole-monitor colour zone. Screen mode uses the
whole-screen average; individual LED control is not available.

## Settings and updates

Settings and logs are stored in `%LOCALAPPDATA%\GlowbackAOC`, separately from
the original Glowback. Update by running a newer AOC installer. Automatic
updates are disabled.

Other AOC models are unverified, even if their USB product name matches.
The refactored backend still needs a fresh physical hardware test.

## Development

Source users can run `start-aoc.cmd`, `list-aoc.cmd` and `stop-aoc.cmd` with Python
3.9+. Run tests with `python -m unittest discover -s tests -v`.

[Maintenance notes](docs/FORK-MAINTENANCE.md) cover the pinned AOC module and
Windows installer build. See [privacy](PRIVACY.md) and [code signing](CODE_SIGNING.md).

## Licence

Original Glowback copyright (c) 2026 Ilyomix, MIT; see [LICENSE](LICENSE).
The bundled AOC module retains its MIT notice in `aoc_light_control/LICENSE`.
This fork is not affiliated with AOC or endorsed by Glowback's upstream author.
