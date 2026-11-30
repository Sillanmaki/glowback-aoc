; AOC fork installer identity. Current preview: use the Python ZIP.
; GlowbackAOC Windows installer (Inno Setup 6.3+). Built by .github/workflows/release.yml:
;   ISCC /DMyAppVersion=1.2.3 installer\glowback.iss
; Expects dist\GlowbackAOC\ (PyInstaller --onedir, no console) and dist\glowback.exe (command line).
; Code-signed releases add /DSignedUninstaller (see CODE_SIGNING.md).

#ifndef MyAppVersion
  #define MyAppVersion "0.0.0"
#endif

[Setup]
AppId={{B0A0C795-D848-4A8F-98C5-51C317562EA6}
AppName=Glowback AOC
AppVersion={#MyAppVersion}
AppVerName=Glowback AOC {#MyAppVersion}
AppPublisher=Sillanmaki (AOC fork)
AppPublisherURL=https://github.com/Sillanmaki/glowback
AppSupportURL=https://github.com/Sillanmaki/aoc-light-control/issues
AppUpdatesURL=https://github.com/Sillanmaki/glowback/releases
AppComments=Ambient light for the RGB LEDs on the back of your monitor
DefaultDirName={autopf}\GlowbackAOC
DisableDirPage=auto
DisableProgramGroupPage=yes
PrivilegesRequired=lowest
PrivilegesRequiredOverridesAllowed=dialog
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
MinVersion=10.0
OutputDir=..\dist
OutputBaseFilename=GlowbackAOCSetup
SetupIconFile=..\assets\glowback.ico
UninstallDisplayIcon={app}\GlowbackAOC.exe
UninstallDisplayName=Glowback AOC
ShowLanguageDialog=auto
Compression=lzma2/max
SolidCompression=yes
WizardStyle=modern
CloseApplications=yes
RestartApplications=no
; Code signing (SignPath Foundation) requires the product name and version on every signed file
VersionInfoVersion={#MyAppVersion}
VersionInfoTextVersion={#MyAppVersion}
VersionInfoProductName=Glowback AOC
VersionInfoProductVersion={#MyAppVersion}
VersionInfoProductTextVersion={#MyAppVersion}
VersionInfoCompany=Sillanmaki (AOC fork)
VersionInfoCopyright=Copyright (c) 2026 Ilyomix. MIT License.
VersionInfoDescription=GlowbackAOC installer
#ifdef SignedUninstaller
; A first compile writes the uninstaller to build\uninstaller and stops. Once that file is signed (together with the
; apps), the second compile embeds its signature, so the installed unins000.exe is signed too.
SignedUninstaller=yes
SignedUninstallerDir=..\build\uninstaller
#endif

[Languages]
Name: "english"; MessagesFile: "compiler:Default.isl"
Name: "french"; MessagesFile: "compiler:Languages\French.isl"
Name: "spanish"; MessagesFile: "compiler:Languages\Spanish.isl"
Name: "german"; MessagesFile: "compiler:Languages\German.isl"
Name: "italian"; MessagesFile: "compiler:Languages\Italian.isl"
Name: "brazilianportuguese"; MessagesFile: "compiler:Languages\BrazilianPortuguese.isl"
Name: "portuguese"; MessagesFile: "compiler:Languages\Portuguese.isl"

[CustomMessages]
; English is the default for every language; the lines below override it
Tools=GlowbackAOC tools
TestLeds=Test the LEDs (orientation)
Calibrate=Calibrate the white balance
Comment=Ambient light for the RGB LEDs on the back of your monitor
DynamicLighting=Tip: turn off Windows Dynamic Lighting for your monitor (Settings > Personalization > Dynamic Lighting), otherwise Windows and GlowbackAOC fight over the LEDs.
UpdatesGroup=Updates:
CheckUpdates=Check for a new version once a day (asks GitHub; only the GlowbackAOC version is sent)
french.Tools=Outils GlowbackAOC
french.TestLeds=Tester les LED (orientation)
french.Calibrate=Calibrer la balance des blancs
french.Comment=Lumière d'ambiance pour les LED RGB au dos de votre écran
french.DynamicLighting=Astuce : désactivez l'Éclairage dynamique de Windows pour votre écran (Paramètres > Personnalisation > Éclairage dynamique), sinon Windows et GlowbackAOC se disputent les LED.
french.UpdatesGroup=Mises à jour :
french.CheckUpdates=Rechercher une nouvelle version une fois par jour (sur GitHub ; seule la version de GlowbackAOC est envoyée)
spanish.Tools=Herramientas de GlowbackAOC
spanish.TestLeds=Probar los LED (orientación)
spanish.Calibrate=Calibrar el balance de blancos
spanish.Comment=Luz ambiental para los LED RGB de la parte trasera de tu monitor
spanish.DynamicLighting=Consejo: desactiva la Iluminación dinámica de Windows para tu monitor (Configuración > Personalización > Iluminación dinámica); si no, Windows y GlowbackAOC se disputarán los LED.
spanish.UpdatesGroup=Actualizaciones:
spanish.CheckUpdates=Buscar una nueva versión una vez al día (en GitHub; solo se envía la versión de GlowbackAOC)
german.Tools=GlowbackAOC-Werkzeuge
german.TestLeds=LEDs testen (Ausrichtung)
german.Calibrate=Weißabgleich kalibrieren
german.Comment=Umgebungslicht für die RGB-LEDs auf der Rückseite deines Monitors
german.DynamicLighting=Tipp: Schalte die dynamische Beleuchtung von Windows für deinen Monitor aus (Einstellungen > Personalisierung > Dynamische Beleuchtung), sonst streiten sich Windows und GlowbackAOC um die LEDs.
german.UpdatesGroup=Updates:
german.CheckUpdates=Einmal täglich nach einer neuen Version suchen (auf GitHub; nur die GlowbackAOC-Version wird gesendet)
italian.Tools=Strumenti di GlowbackAOC
italian.TestLeds=Prova i LED (orientamento)
italian.Calibrate=Calibra il bilanciamento del bianco
italian.Comment=Luce ambientale per i LED RGB sul retro del tuo monitor
italian.DynamicLighting=Suggerimento: disattiva l'Illuminazione dinamica di Windows per il tuo monitor (Impostazioni > Personalizzazione > Illuminazione dinamica), altrimenti Windows e GlowbackAOC si contendono i LED.
italian.UpdatesGroup=Aggiornamenti:
italian.CheckUpdates=Cercare una nuova versione una volta al giorno (su GitHub; viene inviata solo la versione di GlowbackAOC)
brazilianportuguese.Tools=Ferramentas do GlowbackAOC
brazilianportuguese.TestLeds=Testar os LEDs (orientação)
brazilianportuguese.Calibrate=Calibrar o balanço de branco
brazilianportuguese.Comment=Luz ambiente para os LEDs RGB na traseira do seu monitor
brazilianportuguese.DynamicLighting=Dica: desative a Iluminação dinâmica do Windows para o seu monitor (Configurações > Personalização > Iluminação dinâmica), senão o Windows e o GlowbackAOC disputam os LEDs.
brazilianportuguese.UpdatesGroup=Atualizações:
brazilianportuguese.CheckUpdates=Procurar uma nova versão uma vez por dia (no GitHub; só a versão do GlowbackAOC é enviada)
portuguese.Tools=Ferramentas do GlowbackAOC
portuguese.TestLeds=Testar os LEDs (orientação)
portuguese.Calibrate=Calibrar o equilíbrio de brancos
portuguese.Comment=Luz ambiente para os LEDs RGB na traseira do seu monitor
portuguese.DynamicLighting=Dica: desative a Iluminação dinâmica do Windows para o seu monitor (Definições > Personalização > Iluminação dinâmica), caso contrário o Windows e o GlowbackAOC disputam os LEDs.
portuguese.UpdatesGroup=Atualizações:
portuguese.CheckUpdates=Procurar uma nova versão uma vez por dia (no GitHub; apenas é enviada a versão do GlowbackAOC)

[Tasks]
Name: "autostart"; Description: "{cm:AutoStartProgram,GlowbackAOC}"; GroupDescription: "{cm:AutoStartProgramGroupDescription}"
Name: "desktopicon"; Description: "{cm:CreateDesktopIcon}"; GroupDescription: "{cm:AdditionalIcons}"
; Shown during installation as SignPath Foundation's terms ask for anything that contacts a server (PRIVACY.md)

[Files]
Source: "..\dist\GlowbackAOC\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs
Source: "..\dist\glowback.exe"; DestDir: "{app}"; DestName: "glowback-cli.exe"; Flags: ignoreversion
Source: "..\LICENSE"; DestDir: "{app}"; DestName: "LICENSE.txt"; Flags: ignoreversion

[InstallDelete]
; "glowback --install" from pip made this Start menu shortcut to python glowback.py. Under the same name as the
; installed app's, it opened the old version, which quits silently while GlowbackAOC runs: the window never showed.
; For an install for the current user only, it is the same path as the shortcut below, which is made again.
Type: files; Name: "{userprograms}\Glowback AOC.lnk"

[Icons]
Name: "{autoprograms}\Glowback AOC"; Filename: "{app}\GlowbackAOC.exe"; Comment: "{cm:Comment}"
Name: "{autoprograms}\{cm:Tools}\{cm:TestLeds}"; Filename: "{app}\glowback-cli.exe"; Parameters: "--test --pause-at-end"; IconFilename: "{app}\GlowbackAOC.exe"
Name: "{autoprograms}\{cm:Tools}\{cm:Calibrate}"; Filename: "{app}\glowback-cli.exe"; Parameters: "--calibrate --pause-at-end"; IconFilename: "{app}\GlowbackAOC.exe"
Name: "{autodesktop}\Glowback AOC"; Filename: "{app}\GlowbackAOC.exe"; Comment: "{cm:Comment}"; Tasks: desktopicon

[Registry]
; Same value the tray menu's "Start with Windows" toggles
Root: HKCU; Subkey: "Software\Microsoft\Windows\CurrentVersion\Run"; ValueType: string; ValueName: "GlowbackAOC"; ValueData: """{app}\GlowbackAOC.exe"" --background --from-autostart"; Tasks: autostart; Flags: uninsdeletevalue

[Run]
; Saves the "check for updates" box. Silent installs (in-app updates) keep the setting as it is.
Filename: "{app}\glowback-cli.exe"; Parameters: "--check-updates off"; Flags: runhidden runasoriginaluser waituntilterminated; Check: InteractiveInstall
Filename: "{app}\GlowbackAOC.exe"; Description: "{cm:LaunchProgram,GlowbackAOC}"; Flags: nowait postinstall skipifsilent
; In-app updates run this installer silently with /RELAUNCH=1: start the new version afterwards
Filename: "{app}\GlowbackAOC.exe"; Parameters: "--after-update"; Flags: nowait; Check: ShouldRelaunch
; Phones on the same network reach the Matter light (Apple Home, Google Home...): local subnet only, whatever type
; Windows gave the network (many homes are "Public"). An install for the current user only can't add the rule:
; Windows then asks the first time Matter is turned on.
Filename: "{sys}\netsh.exe"; Parameters: "advfirewall firewall delete rule name=""GlowbackAOC (Matter)"""; Flags: runhidden waituntilterminated; Check: IsAdminInstallMode
Filename: "{sys}\netsh.exe"; Parameters: "advfirewall firewall add rule name=""GlowbackAOC (Matter)"" dir=in action=allow protocol=UDP program=""{app}\GlowbackAOC.exe"" remoteip=localsubnet profile=any enable=yes"; Flags: runhidden waituntilterminated; Check: IsAdminInstallMode

[UninstallRun]
; Stops GlowbackAOC (LEDs go back to the monitor's own effect) and removes startup entry, settings and logs
Filename: "{app}\GlowbackAOC.exe"; Parameters: "--uninstall"; RunOnceId: "GlowbackAOCCleanup"; Flags: runhidden waituntilterminated
Filename: "{sys}\netsh.exe"; Parameters: "advfirewall firewall delete rule name=""GlowbackAOC (Matter)"""; RunOnceId: "GlowbackAOCFirewall"; Flags: runhidden waituntilterminated; Check: IsAdminInstallMode

[Code]
const
  RunKey = 'Software\Microsoft\Windows\CurrentVersion\Run';

procedure CurStepChanged(CurStep: TSetupStep);
var
  Command: String;
begin
  { The pip version started python glowback.py with Windows, under the same name: start the installed app instead }
  if (CurStep = ssPostInstall) and RegQueryStringValue(HKCU, RunKey, 'GlowbackAOC', Command) and
     ((Pos('pythonw', Lowercase(Command)) > 0) or (Pos('glowback.py', Lowercase(Command)) > 0)) then
    RegWriteStringValue(HKCU, RunKey, 'GlowbackAOC',
      '"' + ExpandConstant('{app}\GlowbackAOC.exe') + '" --background --from-autostart');
end;

function ShouldRelaunch: Boolean;
begin
  Result := ExpandConstant('{param:RELAUNCH|0}') = '1';
end;

function InteractiveInstall: Boolean;
begin
  Result := not WizardSilent;
end;

function PrepareToInstall(var NeedsRestart: Boolean): String;
var
  ResultCode: Integer;
begin
  Result := '';
  { An older GlowbackAOC may be running: ask it to hand the LEDs back and quit before files are replaced }
  if FileExists(ExpandConstant('{app}\GlowbackAOC.exe')) then
  begin
    Exec(ExpandConstant('{app}\GlowbackAOC.exe'), '--stop', '', SW_HIDE, ewWaitUntilTerminated, ResultCode);
    Sleep(1500);
  end;
end;

procedure CurPageChanged(CurPageID: Integer);
begin
  if CurPageID = wpFinished then
    WizardForm.FinishedLabel.Caption := WizardForm.FinishedLabel.Caption + #13#10#13#10 + CustomMessage('DynamicLighting');
end;
