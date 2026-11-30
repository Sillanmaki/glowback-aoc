# AOC AG276UZD WinUSB output

The current standalone-core development branch is `chatgpt/aoc-standalone`.
It builds on the earlier `aoc-ag276uzd-winusb` work. No upstream PR is opened
by this change. Glowback's upstream policy remains descriptor-driven
HID LampArray support; maintaining an experimental fork does not change it.

## Scope

- One logical RGB zone, mapped to the whole-screen average.
- 05F6:AC37 MI_00 through the existing Windows WinUSB driver.
- Maximum observed hardware brightness step 03; normal Glowback software
  brightness, colour processing and profiles still apply.
- AOC packets and USB resource handling live in the bundled
  `aoc_light_control` module, not in Glowback's capture or UI code.
- No new driver, firmware, individual-LED addressing or Windows Dynamic
  Lighting device is installed.

See [maintenance notes](FORK-MAINTENANCE.md) for the pinned source manifest,
separate application identity and manual updates.

## Validation

The maintainer confirmed sleep/wake, USB reconnect, pause/exit and sustained
HDR/game usage on an earlier Glowback 0.8.0 AOC preview on 30 November 2026.
The separately compiled OpenRGB controller harness was visually confirmed and
measured 150 frames in 6.889 seconds (21.77 Hz). These are historical results for
those exact implementations, not a test of the standalone-core refactor.

The new core has automated captured-packet, validation, retry, rate-limit,
resource-lifecycle, transport and CLI tests. The fork has real-core adapter,
whole-screen mapping, discovery, isolation and vendor-hash tests.
The legacy preview builder is also checked against its pinned upstream source.

Read-only discovery found the AG276UZD in the development environment. Opening
its USB interface returned Windows error 5 with both the new exclusive-open
mode and the previous shared-open mode. No physical protocol writes were made
from this environment for the refactor.

## Remaining manual checks

Extract the complete Python preview, close other lighting controllers, run
`list-aoc.cmd`, then `start-aoc.cmd`. Confirm visible colours and at least
30 minutes of screen-average output. Test pause/quit, sleep/wake and USB
unplug/replug. Measure actual sustained update rate. A second AOC controller
must report the interface as unavailable instead of interleaving writes.

Confirm `stop-aoc.cmd` stops only the AOC fork; enabling or disabling its startup
entry must affect only `GlowbackAOC`. Native LampArray/OpenRGB hardware and a
compiled installer still need separate validation.

The captured release sequence attempts to return control to the monitor.
Restoration of a particular previous G-Menu effect has not been verified.
