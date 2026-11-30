# Privacy

Glowback AOC processes screen images and sound in memory to calculate lighting.
It does not save or transmit screen images or audio, and has no telemetry.
App profiles inspect running windows and audio activity locally.

## Optional connections

| Feature | Connection |
| --- | --- |
| OpenRGB | Colour commands to the SDK server you select; off by default |
| Home Assistant | MQTT connection to your configured broker |
| Matter | Encrypted sessions with paired controllers on your local network; local discovery uses mDNS |

Home Assistant receives lighting state, version information and an identifier
derived from the Windows machine ID, with a separate prefix for this fork.
Broker credentials are stored locally;
the password is encrypted for your Windows account. Use `mqtts://` for TLS.
Matter stores its setup code and pairings locally, with pairing keys encrypted
for your Windows account. Disable these features in the app to stop their
connections.

There are no automatic GitHub update checks. Opening a project or support link
uses your browser as usual.

## Local files

`%LOCALAPPDATA%\GlowbackAOC` contains settings, logs and optional Matter pairings.
Profiles include the names and paths of apps you select. Uninstalling removes
this fork's settings, startup entry and shortcuts, and attempts to remove its
Home Assistant discovery entries. The original Glowback settings are separate.
