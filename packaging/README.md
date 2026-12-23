## Windows 배포판 빌드

버전은 app/version.py의 VERSION에 숫자 세 자리 형식(주.부.패치)으로 지정합니다. 화면과 창 제목, Qt 앱 정보, 설치 관리자, EXE 이름, README 설치 링크와 체크섬은 빌드 과정에서 이 값을 사용합니다. AppId는 기존 사용자에게 같은 앱으로 업데이트되도록 유지합니다.

Inno Setup 6, Git, Python 3.14와 별도로 준비한 깨끗한 의존성 폴더가 필요합니다. 이 폴더에는 runtime(내장 Python, packages, sitecustomize.py, Python 경로 설정 및 라이선스)과 ffmpeg(FFmpeg, FFprobe 및 라이선스)가 있어야 합니다. 개인 데이터가 있는 설치 폴더는 사용하지 마세요. 출력 폴더는 저장소 밖에 지정합니다.

~~~powershell
py -3.14 packaging/build.py --compiler C:\Tools\Inno\ISCC.exe --deps C:\StudioBuild\payload --output C:\StudioBuild\dist
py -3.14 packaging/publish.py C:\StudioBuild\dist
~~~

두 번째 명령은 버전, 파일명, 체크섬을 확인합니다. 설치 및 실행 테스트 후 README와 소스를 커밋하고 main에 푸시합니다. 새 버전을 게시할 때만 두 번째 명령에 --publish를 추가하세요. GitHub CLI 인증이 필요하며 기존 태그는 덮어쓰지 않습니다.
