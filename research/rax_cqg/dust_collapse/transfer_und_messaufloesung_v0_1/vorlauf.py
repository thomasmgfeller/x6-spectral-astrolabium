"""Materialize the hash-pinned study and the unchanged order/certificate verifier."""
from contextlib import contextmanager
from fractions import Fraction as Q
from hashlib import sha256
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile

ROOT=Path(__file__).resolve().parent
PLAN=json.loads((ROOT/'Pruefplan.json').read_bytes())
MASS=list(map(Q,PLAN['massenparameter']))
EPS=Q(PLAN['epsilon'])


def canonical(x):
    return json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode()


def decode_box(z):
    return {k:tuple(map(Q,box)) for k,box in z.items()}


@contextmanager
def environment():
    with TemporaryDirectory() as td:
        tmp=Path(td)
        prev=tmp/'rand'
        archive=next((ROOT/'quellen').glob('*.zip'))
        assert sha256(archive.read_bytes()).hexdigest()==PLAN['archiv_sha256']
        with ZipFile(archive) as z:
            z.extractall(prev)
        for line in (prev/'SHA256SUMS').read_text().splitlines():
            h,name=line.split(maxsplit=1)
            assert sha256((prev/name).read_bytes()).hexdigest()==h
        sys.path.insert(0,str(prev))
        import pruefen as old
        import stromablesung as local
        import kragen
        order,states=old.read_sources(tmp/'seite')
        geos={n:old.geometry(order['ordnungen'],n) for n in (26,28,29)}
        material=json.loads((prev/'Randregister.json').read_bytes())
        native=tmp/'native'
        with ZipFile(tmp/'seite'/'basis'/'CST_DUST_Staubball_N25_N26_Pruefpaket.zip') as archive:
            archive.extractall(native)
        for line in (native/'SHA256SUMS').read_text().splitlines():
            h,name=line.split(maxsplit=1)
            assert sha256((native/name).read_bytes()).hexdigest()==h
        yield old,local,kragen,geos,states,material,native
        sys.path.remove(str(prev))
