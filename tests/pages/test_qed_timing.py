"""Check the SW71–80 download against the public sources and replay offline."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
import zipfile

ROOT = Path(__file__).resolve().parents[2]
STUDY = ROOT / "research/x6_qed/sw71_sw80_v1_0"
NAME = "X6_QED_SW71_SW80"


class TimingStudy(unittest.TestCase):
    def test_download(self):
        for line in (STUDY / "SHA256SUMS").read_text().splitlines():
            digest, path = line.split("  ", 1)
            self.assertEqual(digest, hashlib.sha256((STUDY / path).read_bytes()).hexdigest(), path)
        relative = STUDY.relative_to(ROOT)
        files = {f.relative_to(ROOT).as_posix(): f for f in STUDY.iterdir() if f.is_file() and f.suffix != ".zip"}
        refs = json.loads((STUDY / "reference.json").read_bytes())
        files.update({p: ROOT / p for p in refs})
        with tempfile.TemporaryDirectory() as temp:
            with zipfile.ZipFile(STUDY / (NAME + "_Pruefpaket.zip")) as archive:
                self.assertEqual(sorted(archive.namelist()), sorted(NAME + "/" + p for p in [*files, "START.txt"]))
                archive.extractall(temp)
            package = Path(temp) / NAME
            for path, original in files.items():
                # The external list also covers the ZIP itself.
                if Path(path).name != "SHA256SUMS":
                    self.assertEqual((package / path).read_bytes(), original.read_bytes(), path)
            replay = subprocess.run(
                [sys.executable, "-IBS", "verify.py", "--quick"], cwd=package/relative, check=True,
                stdout=subprocess.PIPE, text=True,
            )
            self.assertIn("SW74 REPLAY OK", replay.stdout)

    def test_navigation(self):
        target = STUDY.relative_to(ROOT).as_posix() + "/"
        for lang, folder in (("en", ""), ("de", "de/")):
            html = ROOT / (folder + "index.html")
            markdown = ROOT / (folder + "index.md")
            prefix = "../" if folder else ""
            self.assertEqual(html.read_text().count(f'href="{prefix}{target}index.html#{lang}"'), 1)
            self.assertEqual(markdown.read_text().count(f"/{target}#{lang})"), 1)
