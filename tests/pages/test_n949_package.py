# SPDX-License-Identifier: Apache-2.0
"""Run the public N949–N958 archive as a reader would."""
import hashlib
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
import zipfile

STUDY = Path(__file__).resolve().parents[2] / "research/rax_cqg/dust_collapse/x6_scale_n949_n958_v1_0"
NAME = "X6_SCALE_N949_N958"


class FreeReferenceStudy(unittest.TestCase):
    def test_published_archive(self):
        for line in (STUDY / "SHA256SUMS").read_text("utf-8").splitlines():
            digest, path = line.split("  ", 1)
            self.assertEqual(hashlib.sha256((STUDY / path).read_bytes()).hexdigest(), digest, path)
        with tempfile.TemporaryDirectory() as temp:
            public = Path(temp) / NAME
            source = STUDY / "pruefung"
            expected = {p.name for p in source.iterdir() if p.is_file()}
            with zipfile.ZipFile(STUDY / (NAME + "_Pruefpaket.zip")) as archive:
                self.assertEqual(sorted(archive.namelist()), sorted(NAME + "/" + f for f in expected))
                archive.extractall(temp)
            for f in expected:
                self.assertEqual((public / f).read_bytes(), (source / f).read_bytes(), f)
            # Recompute N940 and the five current checks. The N929 package covers the earlier inputs.
            subprocess.run([sys.executable, "-IBS", "verify.py", "--kurz"], cwd=public, check=True)
