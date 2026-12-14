"""Check the two released objects and run the archived verifier offline."""
import argparse
from hashlib import sha256
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parent
STUDY = "X6_Etappe_2_15"
REPORT = STUDY + ".html"
ARCHIVE = STUDY + "_Pruefpaket.zip"
ARCHIVE_SHA256 = "e27d167d0a50cfaa8d16b9a5a46f10d815d4d1ea01725f23622ff80b11544413"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--full", action="store_true")
    group.add_argument("--quick", action="store_true")
    args = parser.parse_args()
    checks = (ROOT / "SHA256SUMS").read_text(encoding="utf-8").splitlines()
    expected = {name: digest for digest, name in (r.split("  ", 1) for r in checks)}
    if set(expected) != {REPORT, ARCHIVE} or expected[ARCHIVE] != ARCHIVE_SHA256:
        raise SystemExit("Invalid release manifest")
    for name, digest in expected.items():
        if sha256((ROOT / name).read_bytes()).hexdigest() != digest:
            raise SystemExit(f"SHA-256 mismatch: {name}")
    with TemporaryDirectory() as tmp:
        with ZipFile(ROOT / ARCHIVE) as package:
            if package.read(f"{STUDY}/{REPORT}") != (ROOT / REPORT).read_bytes():
                raise SystemExit("Report differs from the archived copy")
            package.extractall(tmp)
        mode = ["--full"] if args.full else ["--quick"] if args.quick else []
        subprocess.run([sys.executable, "-B", "-E", "-s", "-S", "verify.py", *mode],
                       cwd=Path(tmp) / STUDY, check=True)


if __name__ == "__main__":
    main()
