"""Offline reproduction from the public SW11–20 ZIP."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
import zipfile

ROOT = Path(__file__).resolve().parents[2]
STUDY = ROOT / "research/x6_qed/sw11_sw20_v1_0"
NAME = "X6_QED_SW11_SW20"


class AcquisitionStudy(unittest.TestCase):
    def test_download(self):
        for line in (STUDY/"SHA256SUMS").read_text().splitlines():
            sha, path = line.split("  ")
            self.assertEqual(sha, hashlib.sha256((STUDY/path).read_bytes()).hexdigest())
        with tempfile.TemporaryDirectory() as temp:
            files = {f.name:f for f in STUDY.iterdir() if f.is_file() and f.suffix!=".zip"}
            refs = json.loads((STUDY/"reference.json").read_bytes())
            files.update({"reference/"+p:ROOT/p for p in refs})
            with zipfile.ZipFile(STUDY/(NAME+"_Pruefpaket.zip")) as z:
                self.assertEqual(sorted(z.namelist()), sorted(NAME+"/"+p for p in files))
                z.extractall(temp)
            package = Path(temp)/NAME
            for path, orig in files.items():
                if path != "SHA256SUMS":
                    self.assertEqual((package/path).read_bytes(), orig.read_bytes())
            subprocess.run([sys.executable,"-IBS","verify.py"],cwd=package,check=True)
