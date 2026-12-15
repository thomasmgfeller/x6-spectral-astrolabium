# SPDX-License-Identifier: Apache-2.0
"""Import unveränderter Vorläufer aus dem versiegelten Prüfarchiv."""
from pathlib import Path
from hashlib import sha256
from zipfile import ZipFile
from tempfile import TemporaryDirectory
from contextlib import contextmanager
import sys
from fractions import Fraction as Q
PRE=Path(__file__).resolve().parent/'X6_Randwirkung_Pruefpaket.zip'
SHA='66580e3e1b58779e9e4d05b977f6a39fc2ebbfcb66ba2532fc1e4479e54c04fb'
@contextmanager
def original():
    assert sha256(PRE.read_bytes()).hexdigest()==SHA
    with TemporaryDirectory() as d,ZipFile(PRE) as z:
        assert z.testzip() is None
        assert all(f.startswith('X6_Randwirkung/') and '..' not in Path(f).parts for f in z.namelist())
        z.extractall(d)
        root=Path(d)/'X6_Randwirkung'
        for row in (root/'SHA256SUMS').read_text().splitlines():
            h,name=row.split('  ',1)
            assert sha256((root/name).read_bytes()).hexdigest()==h
        assert (root/'X6Rand/Variation.lean').read_bytes()==(PRE.parent/'X6Rand/Variation.lean').read_bytes()
        sys.path.insert(0,str(root))
        try:
            import randantwort as r
            assert Path(r.__file__).resolve().parent==root
            yield r,root
        finally:
            sys.path.pop(0)
            for name in ['randantwort','input_x6']:
                sys.modules.pop(name,None)
