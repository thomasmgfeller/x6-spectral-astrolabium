# SPDX-License-Identifier: Apache-2.0
from contextlib import contextmanager
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile
import sys
ROOT=Path(__file__).resolve().parent
ARC=ROOT/'X6_Nettostrom_Pruefpaket.zip'
SHA='b5f06534cbe2662b5e99e6b21bfc05ccd518df8747185e46842717588d5d5631'

@contextmanager
def archive():
    assert sha256(ARC.read_bytes()).hexdigest()==SHA
    with TemporaryDirectory() as d,ZipFile(ARC) as arc:
        assert arc.testzip() is None and len(set(arc.namelist()))==len(arc.namelist())==27
        assert all(p.startswith('X6_Nettostrom/') and '..' not in Path(p).parts for p in arc.namelist())
        arc.extractall(d)
        home=Path(d)/'X6_Nettostrom'
        for line in (home/'SHA256SUMS').read_text().splitlines():
            h,p=line.split('  ',1)
            assert sha256((home/p).read_bytes()).hexdigest()==h
        sys.path.insert(0,str(home))
        try:
            import eingang
            assert Path(eingang.__file__).resolve().parent==home
            with eingang.archive() as args:
                yield home,*args
        finally:
            sys.path.pop(0)
            for name in ('eingang','vergleich','messer'):sys.modules.pop(name,None)
