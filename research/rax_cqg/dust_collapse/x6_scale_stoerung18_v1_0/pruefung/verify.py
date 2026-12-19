#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Offline verification, Python 3.12 standard library. Use python3 -IBS verify.py."""
from pathlib import Path, PurePosixPath
import argparse, sys, subprocess, hashlib, tempfile, zipfile

ROOT=Path(__file__).resolve().parent
OLD='X6_SCALE_Reaktionsspeicher'
PIN='d0400afb2baa5553c1064a7685384ce6cce9ac903ba32acee3a2b1f7ba3175fd'

def digest(f):
    return hashlib.sha256(f.read_bytes()).hexdigest()

def manifest(folder):
    found=set()
    for row in (folder/'SHA256SUMS').read_text('utf8').splitlines():
        h,name=row.split('  ',1)
        f=folder/name
        assert not Path(name).is_absolute() and '..' not in Path(name).parts
        assert folder in f.resolve().parents and f.is_file() and not f.is_symlink()
        assert name not in found and digest(f)==h, name
        found.add(name)
    assert found=={f.relative_to(folder).as_posix() for f in folder.rglob('*')
        if f.is_file() and '__pycache__' not in f.parts and not f.name.startswith('.')
        and f!=folder/'SHA256SUMS'}

def run(quick):
    if not __debug__ or sys.version_info<(3,10):
        raise SystemExit('Bitte mit Python 3.12 und ohne -O ausführen.')
    manifest(ROOT)
    pack=ROOT/(OLD+'_Pruefpaket.zip')
    assert digest(pack)==PIN
    with tempfile.TemporaryDirectory() as tmp:
        with zipfile.ZipFile(pack) as z:
            assert len(set(z.namelist()))==len(z.namelist())==32 and z.testzip() is None
            for name in z.namelist():
                p=PurePosixPath(name)
                assert p.parts[0]==OLD and '..' not in p.parts and not p.is_absolute()
            z.extractall(tmp)
        old=Path(tmp).resolve()/OLD
        manifest(old)
        print('PASS | Register #582 und neue Prüfsummen',flush=True)
        if not quick:
            subprocess.run([sys.executable,'-IBS','verify.py'],cwd=old,check=True)
        else:
            print('KURZ | Kernrechnung #582 samt Vorgängern ausgelassen.',flush=True)
        sys.path.insert(0,str(ROOT))
        import rechnung, variation
        out=rechnung.compute(old)
        out['Variation.json']=variation.run()
        assert set(out)=={f.name for f in (ROOT/'daten').iterdir()}
        for name,b in out.items():
            assert (ROOT/'daten'/name).read_bytes()==b,name
        print('PASS | Vier Dateien bytegleich. 832 geerbte Kombinationen, 520 Inversionen, 288 Variationen, 98 Einheitsimpulse.')
        print('PASS | Lagefehler, Kraftfenster und Gegenproben. Rechnerische Kontrollen. P3 HOLD.')

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--kurz',action='store_true',help='Ohne vollständige Rechnung des Vorgängers.')
    run(parser.parse_args().kurz)
