"""Build with the verified embedded Python and FFmpeg payload, never an installed user profile."""
import argparse
import hashlib
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from app.version import VERSION, VERSION_TAG

def build(compiler, deps, output):
    if not re.fullmatch(r"\d+\.\d+\.\d+", VERSION) or any(int(n)>65535 for n in VERSION.split(".")):
        raise ValueError("Expected a numeric major.minor.patch Windows version")
    for rel in ("runtime/pythonw.exe","runtime/python.exe","runtime/sitecustomize.py","ffmpeg/ffmpeg.exe","ffmpeg/ffprobe.exe"):
        if not (deps / rel).is_file():
            raise FileNotFoundError(rel)
    output.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        stage = Path(tmp)
        files = subprocess.check_output(["git","ls-files","-z","app","main.py","requirements-lock-win-py314.txt"],cwd=ROOT).decode().split("\0")
        for name in filter(None, files):
            dest = stage / name
            if dest.suffix not in {".py",".md",".svg",".txt"}:
                raise ValueError(name)
            dest.parent.mkdir(parents=True,exist_ok=True)
            shutil.copyfile(ROOT/name,dest)
        if not (stage/"app/version.py").is_file():
            raise ValueError("Track app/version.py in Git first")
        # GUI uses pythonw; workers need the console interpreter for JSON stdout.
        for name in ("app/features/subtitles/job.py","app/ui/subtitle_audit.py"):
            f = stage/name
            data = f.read_bytes()
            if data.count(b"setProgram(sys.executable)") != 1:
                raise ValueError(f"Review worker launch in {name}")
            f.write_bytes(data.replace(b"setProgram(sys.executable)",b'setProgram(str(Path(sys.executable).with_name("python.exe")))'))
        subprocess.run([str(compiler),f"/DStudioVersion={VERSION}",f"/DStudioSource={stage}",
                        f"/DDeps={deps}",f"/O{output}",str(ROOT/"packaging/studio.iss")], check=True)
    exe = output/f"AI-Video-Studio-{VERSION}-Win64-Setup.exe"
    with exe.open("rb") as stream:
        digest = hashlib.file_digest(stream,"sha256").hexdigest().upper()
    readme = ROOT/"README.md"
    text = readme.read_bytes().decode()
    old = re.search(r"^# AI Video Studio [vV](\d+\.\d+\.\d+)",text)[1]
    intro,rest = text.split("## 개발자용",1)
    intro = intro.replace(old,VERSION).replace("Studio V"+VERSION,"Studio "+VERSION_TAG)
    intro = re.sub(r"(\*\*SHA-256\*\* )[A-Fa-f0-9]{64}",r"\g<1>"+digest,intro)
    if digest not in intro or f"/download/{VERSION_TAG}/{exe.name}" not in intro:
        raise ValueError("Check README release links")
    readme.write_bytes((intro+"## 개발자용"+rest).encode())
    print(VERSION_TAG,exe,digest)

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    for arg in ("compiler","deps","output"):
        parser.add_argument("--"+arg,type=Path,required=True)
    options=parser.parse_args()
    build(options.compiler.resolve(),options.deps.resolve(),options.output.resolve())
