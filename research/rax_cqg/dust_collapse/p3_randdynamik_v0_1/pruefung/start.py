# SPDX-License-Identifier: Apache-2.0
from contextlib import contextmanager
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile
import json,sys
ROOT=Path(__file__).resolve().parent
ARC=ROOT/'X6_Randmessung_Pruefpaket.zip'
SHA='19cfeb78fddf510cf9360e78a47b1743f03460cd1124ecd4d9eaa7a4a7094af6'

@contextmanager
def bundle():
    assert sha256(ARC.read_bytes()).hexdigest()==SHA
    with TemporaryDirectory() as d, ZipFile(ARC) as arc:
        assert arc.testzip() is None and len(set(arc.namelist()))==35
        assert all(p.startswith('X6_Randmessung/') and '..' not in Path(p).parts for p in arc.namelist())
        arc.extractall(d)
        home=Path(d)/'X6_Randmessung'
        for line in (home/'SHA256SUMS').read_text().splitlines():
            h,p=line.split('  ',1)
            assert sha256((home/p).read_bytes()).hexdigest()==h
        assert (home/'X6Rand/Variation.lean').read_bytes()==(ROOT/'X6Rand/Variation.lean').read_bytes()
        sys.path.insert(0,str(home))
        try:
            import basis,leser,box
            assert all(Path(m.__file__).resolve().parent==home for m in (basis,leser,box))
            with basis.basis() as (_,_,r,masks):
                yield home,r,masks,leser,box
        finally:
            sys.path.pop(0)
            for key in ('basis','leser','box'):
                sys.modules.pop(key,None)
