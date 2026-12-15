# SPDX-License-Identifier: Apache-2.0
from contextlib import contextmanager
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile
import sys
ROOT=Path(__file__).resolve().parent
ARC=ROOT/'X6_Randprognose_Pruefpaket.zip'
SHA='59630b9a72e8c7e14ff959b552b21c5ec1ec81b529ead1f3f23c964ab37e5168'

@contextmanager
def archive():
    assert sha256(ARC.read_bytes()).hexdigest()==SHA
    with TemporaryDirectory() as d,ZipFile(ARC) as arc:
        assert arc.testzip() is None and len(set(arc.namelist()))==len(arc.namelist())==36
        assert all(p.startswith('X6_Randprognose/') and '..' not in Path(p).parts for p in arc.namelist())
        arc.extractall(d)
        home=Path(d)/'X6_Randprognose'
        for line in (home/'SHA256SUMS').read_text().splitlines():
            h,p=line.split('  ',1)
            assert sha256((home/p).read_bytes()).hexdigest()==h
        sys.path.insert(0,str(home))
        try:
            import archiv,schnitt,frueh
            assert all(Path(m.__file__).resolve().parent==home for m in (archiv,schnitt,frueh))
            with archiv.archive() as args:
                yield home,schnitt,frueh,*args
        finally:
            sys.path.pop(0)
            for name in ('archiv','schnitt','frueh'):sys.modules.pop(name,None)
