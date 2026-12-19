# SPDX-License-Identifier: Apache-2.0
"""Kompensation bei der Geburt. Nur Standardbibliothek, keine Netzzugriffe."""
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile
from tempfile import TemporaryDirectory
import argparse,json,sys,subprocess as sp

P=Path(__file__).resolve().parent
PREVIOUS='X6_SCALE_A7_Zweigwahl'
BASEHASH='51767054543bd5c47c59a192f9fd5c93223acf93bba3affb6f019f5cb8834a41'
if not __debug__:
    raise RuntimeError('Ohne -O ausführen.')

def manifest(folder):
    covered=set()
    for row in (folder/'SHA256SUMS').read_text('utf8').splitlines():
        h,name=row.split('  ',1)
        f=folder/name
        assert not Path(name).is_absolute() and '..' not in Path(name).parts
        assert name not in covered and not f.is_symlink() and f.is_file()
        assert sha256(f.read_bytes()).hexdigest()==h,name
        covered.add(name)
    assert covered=={f.relative_to(folder).as_posix() for f in folder.rglob('*')
                     if f.is_file() and f!=folder/'SHA256SUMS' and
                     '__pycache__' not in f.parts and not f.name.startswith('.')}


def entpacken(z,folder,digest,count):
    assert sha256(z.read_bytes()).hexdigest()==digest
    with ZipFile(z) as data:
        assert data.testzip() is None and len(set(data.namelist()))==len(data.namelist())==count
        assert all(not Path(f).is_absolute() and '..' not in Path(f).parts for f in data.namelist())
        data.extractall(folder)

def run(temp,opt):
    manifest(P)
    s1=P/'grundlagen'
    labels=dict(reversed(row.split('  ',1)) for row in (s1/'S1_original_SHA256SUMS.txt').read_text('utf8').splitlines())
    for f in s1.glob('*.md'):
        assert sha256(f.read_bytes()).hexdigest()==labels[f.name]
    previous='X6_SCALE_Schnittstellen'
    digest='dd860371da18017e3863f16a47394b0eb7551d7bff7629223ffc2bc1826b573a'
    entpacken(P/(previous+'_Pruefpaket.zip'),temp,digest,45)
    old=temp/previous
    manifest(old)
    entpacken(old/(PREVIOUS+'_Pruefpaket.zip'),temp,BASEHASH,57)
    base=temp/PREVIOUS
    manifest(base)
    print('PASS | Prüfsummen, drei S1-Auszüge und Archive #580 und #579',flush=True)
    if not opt.kurz:
        sp.run([sys.executable,'-IBS','verify.py'],cwd=old,check=True)
    else:
        print('AUSGELASSEN | Kernlauf #580 einschliesslich des A7-Vorlaufs',flush=True)
    sys.path.insert(0,str(P))
    import pruefungen
    out=pruefungen.run(base/'basis/quellen')
    assert set(out)=={f.name for f in (P/'daten').iterdir() if not f.name.startswith('.')}
    for name,buf in out.items():
        assert buf==(P/'daten'/name).read_bytes(),name
    print('PASS |',len(out),'Ergebnisdateien bytegleich. Keine externe Replikation. P3 HOLD.',flush=True)

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--kurz',action='store_true',help='Setzt die Einschliessungen aus dem Vorlauf voraus.')
    with TemporaryDirectory() as folder:
        run(Path(folder),parser.parse_args())
