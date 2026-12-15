# SPDX-License-Identifier: Apache-2.0
from contextlib import contextmanager
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile
import sys
ROOT=Path(__file__).resolve().parent
ARC=ROOT/'X6_Drittgroesse_Pruefpaket.zip'
SHA='3404bbd54faa14b80626db8a8e8da6d10a86c2eb33428dba39776f629ab59762'

@contextmanager
def archive():
    assert sha256(ARC.read_bytes()).hexdigest()==SHA
    with TemporaryDirectory() as d,ZipFile(ARC) as arc:
        assert arc.testzip() is None and len(set(arc.namelist()))==len(arc.namelist())==28
        assert all(p.startswith('X6_Drittgroesse/') and '..' not in Path(p).parts for p in arc.namelist())
        arc.extractall(d)
        home=Path(d)/'X6_Drittgroesse'
        for line in (home/'SHA256SUMS').read_text().splitlines():
            h,p=line.split('  ',1)
            assert sha256((home/p).read_bytes()).hexdigest()==h
        sys.path.insert(0,str(home))
        try:
            import ursprung,antwort,versuch
            assert all(Path(m.__file__).resolve().parent==home for m in (versuch,antwort))
            assert Path(ursprung.__file__).resolve().parent==home
            with ursprung.archive() as args:
                yield home,*args
        finally:
            sys.path.pop(0)
            for name in ('ursprung','versuch','antwort'):sys.modules.pop(name,None)
