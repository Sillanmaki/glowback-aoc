; Glowback AOC: per-user application, bundled Python runtime, no driver install.
#ifndef MyAppVersion
  #error MyAppVersion must be supplied by tools/build_windows.py
#endif
#ifndef MyFileVersion
  #define MyFileVersion "0.0.0.0"
#endif

[Setup]
AppId={{B0A0C795-D848-4A8F-98C5-51C317562EA6}
AppName=Glowback AOC
AppVersion={#MyAppVersion}
AppPublisher=Sillanmaki (AOC fork)
AppPublisherURL=https://github.com/Sillanmaki/glowback-aoc
AppSupportURL=https://github.com/Sillanmaki/aoc-light-control/issues
DefaultDirName={localappdata}\Programs\GlowbackAOC
DefaultGroupName=Glowback AOC
DisableProgramGroupPage=yes
PrivilegesRequired=lowest
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
MinVersion=10.0
OutputDir=..\dist
OutputBaseFilename=GlowbackAOCSetup
SetupIconFile=..\assets\glowback.ico
UninstallDisplayIcon={app}\GlowbackAOC.exe
UninstallDisplayName=Glowback AOC
Compression=lzma2
SolidCompression=yes
WizardStyle=modern
CloseApplications=yes
RestartApplications=no
VersionInfoVersion={#MyFileVersion}
VersionInfoProductName=Glowback AOC
VersionInfoProductTextVersion={#MyAppVersion}
VersionInfoCompany=Sillanmaki (AOC fork)
VersionInfoCopyright=Copyright (c) 2026 Ilyomix. MIT License.

[Languages]
Name: "english"; MessagesFile: "compiler:Default.isl"
Name: "finnish"; MessagesFile: "compiler:Languages\Finnish.isl"

[Tasks]
Name: "autostart"; Description: "{cm:AutoStartProgram,Glowback AOC}"; Flags: unchecked
Name: "desktopicon"; Description: "{cm:CreateDesktopIcon}"; Flags: unchecked

[Files]
Source: "..\dist\GlowbackAOC\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs
Source: "..\dist\glowback-aoc.exe"; DestDir: "{app}"; Flags: ignoreversion
Source: "..\LICENSE"; DestDir: "{app}"; DestName: "LICENSE.txt"; Flags: ignoreversion
Source: "..\aoc_light_control\LICENSE"; DestDir: "{app}"; DestName: "AOC-LICENSE.txt"; Flags: ignoreversion
Source: "..\licenses\Inter-OFL.txt"; DestDir: "{app}"; DestName: "Inter-OFL.txt"; Flags: ignoreversion
Source: "..\build\Python-LICENSE.txt"; DestDir: "{app}"; DestName: "Python-LICENSE.txt"; Flags: ignoreversion

[InstallDelete]
Type: files; Name: "{userprograms}\Glowback AOC.lnk"

[Icons]
Name: "{autoprograms}\Glowback AOC"; Filename: "{app}\GlowbackAOC.exe"
Name: "{autoprograms}\Glowback AOC tools\Test lighting"; Filename: "{app}\glowback-aoc.exe"; Parameters: "--test --pause-at-end"; IconFilename: "{app}\GlowbackAOC.exe"
Name: "{autodesktop}\Glowback AOC"; Filename: "{app}\GlowbackAOC.exe"; Tasks: desktopicon

[Registry]
Root: HKCU; Subkey: "Software\Microsoft\Windows\CurrentVersion\Run"; ValueType: string; ValueName: "GlowbackAOC"; ValueData: """{app}\GlowbackAOC.exe"" --background --from-autostart"; Tasks: autostart; Flags: uninsdeletevalue

[Run]
Filename: "{app}\GlowbackAOC.exe"; Description: "{cm:LaunchProgram,Glowback AOC}"; Flags: nowait postinstall skipifsilent

[UninstallRun]
Filename: "{app}\GlowbackAOC.exe"; Parameters: "--uninstall"; RunOnceId: "GlowbackAOCCleanup"; Flags: runhidden waituntilterminated

[Code]
function PrepareToInstall(var NeedsRestart: Boolean): String;
var
  ResultCode: Integer;
begin
  Result := '';
  if FileExists(ExpandConstant('{app}\GlowbackAOC.exe')) then
  begin
    Exec(ExpandConstant('{app}\GlowbackAOC.exe'), '--stop', '', SW_HIDE, ewWaitUntilTerminated, ResultCode);
    Sleep(1500);
  end;
end;
