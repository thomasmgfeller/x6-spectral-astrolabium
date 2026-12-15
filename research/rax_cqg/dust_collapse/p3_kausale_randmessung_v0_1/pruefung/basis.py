# SPDX-License-Identifier: Apache-2.0
from contextlib import contextmanager
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile
import json,sys
ROOT=Path(__file__).resolve().parent
ARC=ROOT/'X6_Uhrenkontrast_Pruefpaket.zip'
SHA='0a3aa87ecf495b7c0e850a639821ffe31db8459a36a8512d129836ec72c0521c'

@contextmanager
def basis():
    assert sha256(ARC.read_bytes()).hexdigest()==SHA
    with TemporaryDirectory() as d, ZipFile(ARC) as arc:
        assert arc.testzip() is None and len(set(arc.namelist()))==35
        assert all(p.startswith('X6_Uhrenkontrast/') and '..' not in Path(p).parts for p in arc.namelist())
        arc.extractall(d)
        home=Path(d)/'X6_Uhrenkontrast'
        for line in (home/'SHA256SUMS').read_text().splitlines():
            h,p=line.split('  ',1)
            assert sha256((home/p).read_bytes()).hexdigest()==h
        assert (home/'X6Rand/Variation.lean').read_bytes()==(ROOT/'X6Rand/Variation.lean').read_bytes()
        sys.path.insert(0,str(home))
        try:
            import vorstudie,tausch
            assert Path(tausch.__file__).resolve().parent==home
            with vorstudie.original() as (r,prev):
                yield home,tausch,r,json.loads((prev/'Ausgang.json').read_text())['masks']
        finally:
            sys.path.pop(0)
            for key in ('vorstudie','tausch','uhren','auslese'):
                sys.modules.pop(key,None)
