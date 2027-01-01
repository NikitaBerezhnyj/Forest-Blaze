#define AppVersion GetEnv("VERSION")
#define AppExe "forest-blaze.exe"

[Setup]
AppId={{7C0E5B8A-3F1D-4C5E-9B7A-2D6F4A1E8C93}
AppName=Forest Blaze
AppVersion={#AppVersion}
AppPublisher=NikitaBerezhnyj
DefaultDirName={autopf}\Forest Blaze
PrivilegesRequired=lowest
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
LicenseFile=..\LICENSE
UninstallDisplayIcon={app}\{#AppExe}
WizardStyle=modern
OutputDir=..\dist
OutputBaseFilename=forest-blaze-setup

[Tasks]
Name: desktopicon; Description: "{cm:CreateDesktopIcon}"; Flags: unchecked

[Files]
Source: "..\dist\forest-blaze\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs

[Icons]
Name: "{autoprograms}\Forest Blaze"; Filename: "{app}\{#AppExe}"; AppUserModelID: "NikitaBerezhnyj.ForestBlaze"
Name: "{autodesktop}\Forest Blaze"; Filename: "{app}\{#AppExe}"; Tasks: desktopicon

[Run]
Filename: "{app}\{#AppExe}"; Description: "{cm:LaunchProgram,Forest Blaze}"; Flags: nowait postinstall skipifsilent
