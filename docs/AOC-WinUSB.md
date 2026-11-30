# AG276UZD fork validation

Development happens on `Sillanmaki/glowback`, branch `aoc-ag276uzd-winusb`.
Upstream PR #7 is closed. No new upstream PR is planned until validation is
complete and the upstream maintainer has accepted the vendor-backend approach.
The upstream contributing guide requires descriptor-driven HID LampArray
behaviour; this WinUSB interface does not provide that descriptor. Passing tests
does not resolve that architectural difference.

## Confirmed results

The maintainer confirmed sleep/wake, USB reconnect, pause/exit and sustained
HDR/game usage on the earlier Glowback 0.8.0 AOC preview on 2026-11-30.
These results remain valid for that preview; they are not a hardware test report
for every subsequent fork revision. Exact restoration of a previous G-Menu effect
has not been separately recorded.

Automated tests use mocked USB operations and do not put the PC to sleep or
physically disconnect a monitor. They cover packet contents, timestamp wrapping,
takeover/release, handle cleanup, discovery retries and backend integration.
Windows CI also compiles the application, runs CLI smoke checks and installs the
package on Python 3.9 and 3.13. A green CI run does not replace hardware testing.

On 2026-11-30, all 24 regression tests, compilation and a wheel build passed on
Linux with Python 3.12.14. Windows CI and physical testing of the fork are still
pending; Linux results do not establish Windows API or device behaviour.

## Upstream readiness

| Contributing requirement | Fork status |
| --- | --- |
| One application file, no external runtime dependencies | Met: production code stays in `glowback.py`, using the standard library and ctypes |
| Python 3.9+ | Python 3.9 syntax checked locally; Windows CI on 3.9/3.13 still pending |
| Run `--list` and `--test` on hardware before opening a PR | Pending for this exact revision; record the commands and results above |
| Device behaviour comes from the HID LampArray descriptor | Not met: direct WinUSB support needs an explicit architectural exception |

The fork reuses Glowback's device filter, monitor discovery and existing output
lifecycle. Its captured USB packet sequence and one-zone mapping are unchanged.
Listing devices closes every opened AOC handle even if rendering a result fails.

There are two honest paths to upstream compatibility: obtain agreement for the
vendor backend, or implement the device support externally through OpenRGB and
use Glowback's existing OpenRGB output. Renaming the backend or wrapping the
hard-coded protocol in a generic class would not satisfy the descriptor rule.
Do not change `CONTRIBUTING.md` to make this fork appear compliant.

## Test the exact fork build on Windows

Connect the AG276UZD USB upstream cable. Exit other Glowback instances, G-Menu
and other RGB controllers before running these commands from the fork checkout.

```powershell
git switch aoc-ag276uzd-winusb
git pull --ff-only
git rev-parse HEAD
py -3 -m unittest discover -s tests -v
py -3 -m py_compile glowback.py
py -3 glowback.py --list
py -3 glowback.py --device AG276UZD --test
```

Record the commit SHA, Windows/Python versions and observed results. The listing
must show `05F6:AC37`, one RGB zone and a maximum of 30 Hz. The test pattern
changes the whole backlight together: separate left/right or top/bottom colours
are not expected with one logical zone. Other monitor models remain unverified.

For a screen-reactive session:

```powershell
py -3 glowback.py --device AG276UZD --mode average --fps 30 --verbose
```

| Check | Expected result | Exact fork build |
| --- | --- | --- |
| `--list` | Supported device is listed without changing its lighting | Pending |
| `--test` | Whole-backlight test pattern, clean exit | Pending |
| Pause/resume | Releases control, then resumes colour updates | Pending |
| Exit | Process exits and USB handles are released | Pending |
| USB unplug/replug | Recovers through device discovery without restarting | Pending |
| Sleep/wake | Resumes updates without restarting | Pending |
| Sustained HDR/game session | Smooth updates; record duration and any errors | Pending |

Do not accept upstream update installation prompts while testing this fork:
upstream releases do not contain this backend. The fork currently shares the
normal Glowback settings and update mechanism. Use G-Menu if a previous lighting
effect needs to be selected again after testing. Do not publish USB captures,
device serial numbers or unsanitised logs.
