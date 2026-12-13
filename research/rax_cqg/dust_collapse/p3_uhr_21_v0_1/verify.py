"""Reproduce four X6 studies with Python 3.12 and its standard library."""
import argparse
from hashlib import sha256
from pathlib import Path, PurePosixPath
import re
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parent
STUDIES = (
    ("X6_Nullknoten_und_NQK", "X6_Nullknoten_und_NQK_Pruefpaket.zip", 19),
    ("X6_Y3_Praeparation", "X6_Y3_Pruefpaket.zip", 53),
    ("X6_Praeparation_und_Empfang", "X6_Praeparation_und_Empfang_Pruefpaket.zip", 47),
    ("X6_Retardierte_Uhr_21", "X6_Retardierte_Uhr_21_Pruefpaket.zip", 39),
)
PROBE = "X6_Fenster_Gegenprobe.py"


def require(ok, label):
    if not ok:
        raise ValueError(label)


def manifest(data):
    result = {}
    for line in data.decode("utf-8").splitlines():
        digest, name = line.split("  ", 1)
        path = PurePosixPath(name)
        require(re.fullmatch("[a-f0-9]{64}", digest) and name not in result
                and not path.is_absolute() and ".." not in path.parts
                and str(path) == name and "\\" not in name and ":" not in name, line)
        result[name] = digest
    return result


def check():
    outer = manifest((ROOT / "SHA256SUMS").read_bytes())
    expected = {PROBE, "verify.py", "README.md", "index.html"}
    for stem, archive, _ in STUDIES:
        expected.update((stem + ".html", archive))
    require(set(outer) == expected, "outer file list")
    for name, digest in outer.items():
        require(sha256((ROOT / name).read_bytes()).hexdigest() == digest, name)
    for stem, archive, count in STUDIES:
        with ZipFile(ROOT / archive) as z:
            prefix = stem + "/"
            entries = manifest(z.read(prefix + "SHA256SUMS"))
            members = {prefix + name for name in (*entries, "SHA256SUMS")}
            require(len(entries) == count and len(z.namelist()) == len(members)
                    and set(z.namelist()) == members, archive)
            for name, digest in entries.items():
                require(sha256(z.read(prefix + name)).hexdigest() == digest, prefix + name)
            report = stem + ".html"
            require(z.read(prefix + report) == (ROOT / report).read_bytes(), report)
            if stem == STUDIES[3][0]:
                require(z.read(prefix + "Eingaben/Vorarbeit.zip") ==
                        (ROOT / STUDIES[2][1]).read_bytes(), "Vorarbeit.zip")
        print(f"OK | {stem} | {count} SHA-256 | HTML identisch", flush=True)


def run(directory, *args):
    subprocess.run([sys.executable, "-B", *args], cwd=directory, check=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full", action="store_true",
                        help="Alle vier archivierten Rechnungen erneut ausführen")
    if not __debug__:
        raise SystemExit("Bitte ohne -O oder -OO starten.")
    args = parser.parse_args()
    check()
    run(ROOT, PROBE)
    if args.full:
        for i, (stem, archive, _) in enumerate(STUDIES):
            with TemporaryDirectory() as temp:
                with ZipFile(ROOT / archive) as z:
                    z.extractall(temp)
                directory = Path(temp) / stem
                if i == 2:
                    run(directory, "verify.py", "--quelle", str(ROOT / STUDIES[1][1]))
                run(directory, "verify.py", *(["--full"] if i else []))
        print("OK | Vier vollständige interne Reproduktionen.")


if __name__ == "__main__":
    main()
