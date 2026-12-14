"""Verify the release and reproduce the finite X6 metric tests offline."""
import argparse
from hashlib import sha256
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parent
STUDY = "X6_Metrikpruefung"
ARCHIVE = STUDY + "_Pruefpaket.zip"
SHA = "8f0533694f752d32849de16e6a71e81b3c6f37413393dbb2f2b0af02b8edbfff"
COPIES = (STUDY + ".html", "Gutachten.md")
SOURCE = ROOT.parent / "p3_autonomie_ereignis_21_v0_1" / "X6_Autonomie_Schritt_5_Pruefpaket.zip"


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    mode = cli.add_mutually_exclusive_group()
    mode.add_argument("--quick", action="store_true", help="verify files and archived copies only")
    mode.add_argument("--full", action="store_true", help="also compare inputs to the archive from #527")
    cli.add_argument("--node", action="store_true", help="also verify the interactive display")
    opts = cli.parse_args()
    if opts.quick and opts.node:
        cli.error("--node requires reproduction, omit --quick")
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
            print("PASS · SHA-256 and archived copies", flush=True)
            if opts.quick:
                return
            package.extractall(tmp)
        work = Path(tmp) / STUDY
        command = [sys.executable, "-I", "-S", "-B"]
        if opts.full and not SOURCE.is_file():
            raise SystemExit(f"Source file required for --full: {SOURCE}")
        source_args = ["--quelle", str(SOURCE)] if opts.full else []
        subprocess.run([*command, "pruefung.py", *source_args], cwd=work, check=True)
        subprocess.run([*command, "gegenprobe.py"], cwd=work, check=True)
        if opts.node:
            subprocess.run(["node", "anzeige.cjs"], cwd=work, check=True)


if __name__ == "__main__":
    main()
