# SPDX-License-Identifier: Apache-2.0
from contextlib import contextmanager
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile
import json,sys
ROOT=Path(__file__).resolve().parent
ARC=ROOT/'X6_Randdynamik_Pruefpaket.zip'
SHA='9ca6af674334251064e6da1719f69a69b37c7e1e7a225d8a036eeba3bf63a363'

@contextmanager
def archive():
    assert sha256(ARC.read_bytes()).hexdigest()==SHA
    with TemporaryDirectory() as d, ZipFile(ARC) as arc:
        assert arc.testzip() is None and len(set(arc.namelist()))==31
        assert all(p.startswith('X6_Randdynamik/') and '..' not in Path(p).parts for p in arc.namelist())
        arc.extractall(d)
        home=Path(d)/'X6_Randdynamik'
        for line in (home/'SHA256SUMS').read_text().splitlines():
            h,p=line.split('  ',1)
            assert sha256((home/p).read_bytes()).hexdigest()==h
        for name in ('Kette','Glied'):
            rel=f'X6Dynamik/{name}.lean'
            assert (home/rel).read_bytes()==(ROOT/rel).read_bytes()
        sys.path.insert(0,str(home))
        try:
            import start,randfeld
            assert all(Path(m.__file__).resolve().parent==home for m in (start,randfeld))
            with start.bundle() as (_,r,masks,_,box):
                yield home,r,masks,randfeld,box
        finally:
            sys.path.pop(0)
            for key in ('start','randfeld'):
                sys.modules.pop(key,None)
