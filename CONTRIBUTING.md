# Contributing

For AOC protocol and WinUSB changes, work in
[aoc-light-control](https://github.com/Sillanmaki/aoc-light-control), then refresh
this fork's pinned module with `tools/vendor_aoc.py`. Keep the Glowback adapter
small; capture and effects belong in Glowback.

Run `python -m unittest discover -s tests -v`. Include real-device results when
changing hardware behaviour. Report the physical monitor model and Windows
version without private USB identifiers.

For contributions to the original Glowback project, follow its
[contributing guide](https://github.com/Ilyomix/glowback/blob/main/CONTRIBUTING.md).
