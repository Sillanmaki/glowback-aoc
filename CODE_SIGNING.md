# Code signing

Glowback AOC builds are currently unsigned. This fork does not use the original
Glowback project's SignPath configuration or certificate.

The Windows build produces `GlowbackAOCSetup.exe` and a SHA-256 checksum:

```powershell
Get-FileHash .\GlowbackAOCSetup.exe -Algorithm SHA256
```

An unsigned installer can trigger a Windows reputation warning. A matching hash
verifies the download against the published build; it is not a digital signature.
