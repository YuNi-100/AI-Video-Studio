"""Publish a new version from the committed Windows build. Never overwrite an existing tag."""
import argparse
import hashlib
from pathlib import Path
import subprocess
import sys

root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root))
from app.version import VERSION, VERSION_TAG


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("output",type=Path)
    parser.add_argument("--publish",action="store_true")
    args = parser.parse_args()
    exe = args.output.resolve()/f"AI-Video-Studio-{VERSION}-Win64-Setup.exe"
    with exe.open("rb") as stream:
        digest = hashlib.file_digest(stream,"sha256").hexdigest().upper()
    readme = (root/"README.md").read_text(encoding="utf8")
    if digest not in readme or f"/download/{VERSION_TAG}/{exe.name}" not in readme:
        raise SystemExit("Rebuild and check the README before publishing")
    title = f"AI Video Studio {VERSION} · Windows x64"
    print(VERSION_TAG, title, exe, digest)
    if not args.publish:
        return
    def git(*args):
        return subprocess.check_output(["git", *args],cwd=root,text=True).strip()
    if git("status","--porcelain","--untracked-files=no"):
        raise SystemExit("Commit your changes before publishing")
    head = git("rev-parse","HEAD")
    if git("ls-remote","origin","refs/heads/main").split()[0] != head:
        raise SystemExit("Push the tested commit to main first")
    if git("ls-remote","origin","refs/tags/"+VERSION_TAG):
        raise SystemExit("This version already exists")
    subprocess.run(["gh","release","create",VERSION_TAG,str(exe),"--target",head,
                    "--title",title,"--generate-notes","--notes",f"SHA-256: {digest}"],cwd=root,check=True)


if __name__ == "__main__":
    main()
