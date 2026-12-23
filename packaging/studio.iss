[Setup]
AppId=AI.Video.Studio.0.3.Desktop
AppName=AI Video Studio
AppVersion={#StudioVersion}
VersionInfoVersion={#StudioVersion}.0
VersionInfoProductVersion={#StudioVersion}.0
DefaultDirName={localappdata}\Programs\AI Video Studio
PrivilegesRequired=lowest
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
MinVersion=10.0
WizardStyle=modern
DisableProgramGroupPage=yes
OutputBaseFilename=AI-Video-Studio-{#StudioVersion}-Win64-Setup
Compression=lzma2/fast
SolidCompression=yes
CloseApplications=no
UninstallDisplayIcon={app}\runtime\pythonw.exe
[Languages]
Name: "ko"; MessagesFile: "compiler:Languages\Korean.isl"
[Tasks]
Name: desktopicon; Description: "바탕 화면에 바로 가기 만들기"
[Files]
Source: "{#StudioSource}\*"; DestDir: "{app}"; Flags: recursesubdirs ignoreversion
Source: "{#Deps}\ffmpeg\*"; DestDir: "{app}\ffmpeg"; Flags: ignoreversion
Source: "{#Deps}\runtime\*"; DestDir: "{app}\runtime"; Flags: recursesubdirs ignoreversion; Excludes: "__pycache__\*,*.pyc,*.avsp,*.mp4,*.mov,*.bak,*.srt,model.bin,logreg_iris.onnx,mul_1.onnx,sigmoid.onnx"
[Icons]
Name: "{userprograms}\AI Video Studio"; Filename: "{app}\runtime\pythonw.exe"; Parameters: """{app}\main.py"""; WorkingDir: "{app}"
Name: "{userdesktop}\AI Video Studio"; Filename: "{app}\runtime\pythonw.exe"; Parameters: """{app}\main.py"""; WorkingDir: "{app}"; Tasks: desktopicon
[Run]
Filename: "{app}\runtime\pythonw.exe"; Parameters: """{app}\main.py"""; WorkingDir: "{app}"; Description: "AI Video Studio 실행"; Flags: postinstall nowait skipifsilent
