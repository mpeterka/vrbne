"""Sestaví build/lambda.zip pro AWS Lambda (Python 3.14, x86_64)."""
import pathlib
import shutil
import subprocess
import sys
import zipfile

ROOT = pathlib.Path(__file__).resolve().parent
BUILD = ROOT / "build"
PACKAGE = BUILD / "package"

shutil.rmtree(PACKAGE, ignore_errors=True)
subprocess.run([
    sys.executable, "-m", "pip", "install", "--quiet", "--no-compile",
    "--target", str(PACKAGE),
    "--platform", "manylinux2014_x86_64", "--implementation", "cp",
    "--python-version", "3.14", "--only-binary=:all:",
    "-r", str(ROOT / "requirements.txt"),
], check=True)
for source in ROOT.glob("handler*.py"):
    shutil.copy(source, PACKAGE)

with zipfile.ZipFile(BUILD / "lambda.zip", "w", zipfile.ZIP_DEFLATED) as archive:
    for path in sorted(PACKAGE.rglob("*")):
        if path.is_file():
            archive.write(path, path.relative_to(PACKAGE).as_posix())
print(BUILD / "lambda.zip")
