# Maintaining Glowback AOC

This is an unofficial AOC fork of Ilyomix's MIT-licensed Glowback. The upstream
`main` branch stays unchanged. Development branches build on the AOC feature branch.
No upstream pull request is implied by this fork.

## Updating AOC support

Change protocol, discovery and lifecycle code in `Sillanmaki/aoc-light-control`,
test it and commit it there. In this checkout, run:

```powershell
python tools/vendor_aoc.py --source ../aoc-light-control --revision COMMIT_SHA
python -m unittest discover -s tests -v
```

The vendor command verifies inputs against the source commit, copies the package
and its MIT licence, updates the small adapter block and writes
`vendor/aoc-light-control.json`. Review the manifest and commit the result.
Runtime never downloads code or needs a separate AOC package installation.

## Fork identity

| Item | AOC fork |
| --- | --- |
| Application name | Glowback AOC |
| Distribution / console command | glowback-aoc |
| Settings, logs and pairings | `%LOCALAPPDATA%\GlowbackAOC` |
| Start menu shortcut created by Python | Glowback AOC.lnk |
| HKCU Run value | GlowbackAOC |
| Stop event | Local\GlowbackAOC.Stop |
| Installer AppId | B0A0C795-D848-4A8F-98C5-51C317562EA6 |

The fork neither imports upstream settings nor checks or installs executable
updates. Update by replacing the complete extracted fork folder while it is
stopped. Do not copy only `glowback.py`, because its bundled AOC package must match.
The inherited upstream release/signing workflow is disabled for this repository.
The separate AOC preview workflow runs only when manually requested and produces
an unsigned Python ZIP artifact; it does not publish a release.

## Checks

The tests exercise the real bundled controller through the adapter and verify
whole-screen mapping, busy/disconnected devices, resource cleanup, separate
registry/event/data identities, disabled update entry points and vendor hashes.
They do not access physical hardware or alter the registry, startup or settings.

The current deliverable is the Python preview. Installer identity has been
separated, but no installer/MSIX or signed executable is built or validated by
this change. Upstream Store and SignPath approval do not apply to this fork.

Before distributing a new preview, test the actual extracted ZIP on an AG276UZD:
list, visible colors, screen-average output, pause/quit, sleep/wake, reconnect and
exclusive ownership. Confirm `--stop` affects only the AOC fork. The native
LampArray and OpenRGB backends remain available but still need regression testing
on compatible physical hardware.
