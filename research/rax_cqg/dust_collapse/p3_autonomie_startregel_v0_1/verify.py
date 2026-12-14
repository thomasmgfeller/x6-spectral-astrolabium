"""Verify the published files, then reproduce the archived analysis offline."""
import argparse
from hashlib import sha256
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parent
STUDY = "X6_Autonomie_Schritt_3"
ARCHIVE = STUDY + "_Pruefpaket.zip"
SHA = "5a5d3b9f63f924a91de5c7f2bc514ca588a85c5c400ad7ee13e6037245eb0491"
COPIES = (STUDY + ".html", "Nachweis.md")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--quick", action="store_true", help="verify files and both archived copies")
    mode.add_argument("--full", action="store_true", help="also compare six inputs with the original Step 2 archive")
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
        command = [sys.executable, "-B", "-E", "-s", "-S", "verify.py"]
        if opts.full:
            original = (ROOT.parent / "p3_autonomie_randbilanz_v0_1"
                        / "X6_Autonomie_Schritt_2_Pruefpaket.zip")
            if not original.is_file():
                raise SystemExit(f"Original Step 2 archive required for --full: {original}")
            command.extend(["--original", str(original)])
        subprocess.run(command, cwd=Path(tmp) / STUDY, check=True)


if __name__ == "__main__":
    main()
