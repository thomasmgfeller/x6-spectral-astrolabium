"""Check SW191–200 links and replay the public download in isolation."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
import zipfile

ROOT = Path(__file__).resolve().parents[2]
STUDY = Path("research/x6_qed/sw191_sw200_v1_0")
NAME = "X6_QED_SW191_SW200"


class FiltersStudy(unittest.TestCase):
    def test_download(self):
        folder = ROOT / STUDY
        manifest = folder / "SHA256SUMS"
        expected = sorted(
            hashlib.sha256(f.read_bytes()).hexdigest() + "  " + f.name
            for f in folder.iterdir() if f.is_file() and f != manifest
        )
        self.assertEqual(sorted(manifest.read_text().splitlines()), expected)
        sources = {f.relative_to(ROOT) for f in folder.iterdir() if f.is_file() and f.suffix != ".zip"}
        sources.update(Path(p) for p in json.loads((folder / "reference.json").read_bytes()))
        with tempfile.TemporaryDirectory() as temp:
            with zipfile.ZipFile(folder / (NAME + "_Pruefpaket.zip")) as archive:
                self.assertEqual(sorted(archive.namelist()), sorted(
                    NAME + "/" + p.as_posix() for p in [*sources, Path("START.txt")]
                ))
                archive.extractall(temp)
            package = Path(temp) / NAME
            for path in sources:
                # The external manifest additionally covers the ZIP itself.
                if ROOT / path != manifest:
                    self.assertEqual((package / path).read_bytes(), (ROOT / path).read_bytes(), path)
            subprocess.run([sys.executable, "-IBS", "verify.py", "--quick"], cwd=package / STUDY, check=True)

    def test_navigation(self):
        target = STUDY.as_posix() + "/"
        study = (ROOT / STUDY / "index.html").read_text()
        for lang, folder, prefix, title in (
            ("en", ROOT, "", "When can an instantaneous voltage be verified?"),
            ("de", ROOT / "de", "../", "Wann lässt sich ein Momentanpegel sicher prüfen?"),
        ):
            with self.subTest(lang=lang):
                html = (folder / "index.html").read_text()
                markdown = (folder / "index.md").read_text()
                self.assertEqual(html.count("qed-filters-launch"), 1)
                self.assertEqual(html.count(f'href="{prefix}{target}index.html#{lang}"'), 1)
                self.assertEqual(markdown.count(f"/{target}#{lang})"), 1)
                self.assertIn(title, html)
                self.assertIn(title, markdown)
                self.assertEqual(study.count(f'id="{lang}"'), 1)

        for item in (NAME + ".pdf", NAME + "_Pruefpaket.zip", "SHA256SUMS", "status.json"):
            self.assertIn(f'href="{item}"', study)
            self.assertTrue((ROOT / STUDY / item).is_file())
