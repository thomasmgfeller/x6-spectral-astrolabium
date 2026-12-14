"""Verify the published files, then reproduce the archived analysis offline."""
import argparse
from hashlib import sha256
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parent
STUDY = "X6_Autonomie_Schritt_2"
ARCHIVE = STUDY + "_Pruefpaket.zip"
SHA = "9d1031b51575bac5d61f9d2c17a924b3c30717421ff7e8e7323df72315d87de9"
COPIES = (STUDY + ".html", "Nachweis.md")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--quick", action="store_true", help="verify files and both archived copies")
    mode.add_argument("--full", action="store_true", help="also recompute the two earlier studies")
    opts = parser.parse_args()
    lines = (ROOT / "SHA256SUMS").read_text(encoding="utf-8").splitlines()
    expected = {name: h for h, name in (line.split("  ", 1) for line in lines)}
    if len(lines) != 3 or set(expected) != {ARCHIVE, *COPIES} or expected[ARCHIVE] != SHA:
        raise SystemExit("Invalid release manifest")
    for name, h in expected.items():
        if sha256((ROOT / name).read_bytes()).hexdigest() != h:
            raise SystemExit(f"SHA-256 mismatch: {name}")
    with TemporaryDirectory() as tmp:
        with ZipFile(ROOT / ARCHIVE) as package:
            for name in COPIES:
                if package.read(f"{STUDY}/{name}") != (ROOT / name).read_bytes():
                    raise SystemExit(f"Archived copy differs: {name}")
            if opts.quick:
                print("PASS · SHA-256 and archived copies")
                return
            package.extractall(tmp)
        subprocess.run([sys.executable, "-B", "-E", "-s", "-S", "verify.py"]
                       + (["--full"] if opts.full else []),
                       cwd=Path(tmp) / STUDY, check=True)


if __name__ == "__main__":
    main()
