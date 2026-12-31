"""Check the SW41–50 download against the public sources and replay offline."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
import zipfile

ROOT = Path(__file__).resolve().parents[2]
STUDY = ROOT / "research/x6_qed/sw41_sw50_v1_0"
NAME = "X6_QED_SW41_SW50"


class MinimumStudy(unittest.TestCase):
    def test_download(self):
        for line in (STUDY / "SHA256SUMS").read_text().splitlines():
            digest, path = line.split("  ", 1)
            self.assertEqual(digest, hashlib.sha256((STUDY / path).read_bytes()).hexdigest(), path)
        files = {f.name: f for f in STUDY.iterdir() if f.is_file() and f.suffix != ".zip"}
        refs = json.loads((STUDY / "reference.json").read_bytes())
        files.update({"reference/" + p: ROOT / p for p in refs})
        with tempfile.TemporaryDirectory() as temp:
            with zipfile.ZipFile(STUDY / (NAME + "_Pruefpaket.zip")) as archive:
                self.assertEqual(sorted(archive.namelist()), sorted(NAME + "/" + p for p in files))
                archive.extractall(temp)
            package = Path(temp) / NAME
            for path, original in files.items():
                # The external list also covers the ZIP itself.
                if path != "SHA256SUMS":
                    self.assertEqual((package / path).read_bytes(), original.read_bytes(), path)
            subprocess.run([sys.executable, "-IBS", "verify.py"], cwd=package, check=True)
