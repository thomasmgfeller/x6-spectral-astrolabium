#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Offline-Prüfung der Studie X6-SCALE Phase und Tempo mit python3 -IBS verify.py."""
import argparse,hashlib,stat,subprocess,sys,tempfile,zipfile
from pathlib import Path,PurePosixPath
ROOT=Path(__file__).resolve().parent
OLD='X6_SCALE_Synchronisierung'
PIN='31c45cbd6ea6fffa6a6de64cb5f9ffaeb5c7456484e87a315e52253d3b2153f0'

def digest(f):
    return hashlib.sha256(f.read_bytes()).hexdigest()

def check(folder):
    names=set()
    for entry in (folder/'SHA256SUMS').read_text('utf-8').splitlines():
        expected,name=entry.split('  ',1)
        f=folder/name
        assert folder in f.resolve().parents and not f.is_symlink()
        assert not Path(name).is_absolute() and '..' not in Path(name).parts
        assert f.is_file() and expected==digest(f) and name not in names,name
        names.add(name)
    files={f.relative_to(folder).as_posix() for f in folder.rglob('*')
           if f.is_file() and f!=folder/'SHA256SUMS' and '__pycache__' not in f.parts
           and not f.name.startswith('.')}
    assert files==names,files^names

def run(quick):
    if not __debug__ or sys.version_info<(3,10):
        raise SystemExit('Bitte Python 3.12 ohne Optimierung verwenden.')
    check(ROOT)
    pack=ROOT/'basis'/(OLD+'_Pruefpaket.zip')
    assert digest(pack)==PIN
    with tempfile.TemporaryDirectory() as tmp:
        with zipfile.ZipFile(pack) as z:
            assert len(set(z.namelist()))==len(z.namelist())==22 and z.testzip() is None
            for info in z.infolist():
                p=PurePosixPath(info.filename)
                assert p.parts[0]==OLD and '..' not in p.parts and not p.is_absolute()
                assert not stat.S_ISLNK(info.external_attr>>16)
            z.extractall(tmp)
        old=Path(tmp).resolve()/OLD
        check(old)
        print('PASS | Manifest und Originalpaket #589',flush=True)
        if not quick:
            subprocess.run([sys.executable,'-IBS','verify.py'],check=True,cwd=old)
        else:
            print('KURZ | Verkettete Standardläufe bis einschliesslich #589 ausgelassen.')
        # Nur die exakt festgelegte Rechenhilfe aus dem ebenfalls gepinnten Unterarchiv.
        orig=old/'basis'/'X6_SCALE_Auslaufkanal_Pruefpaket.zip'
        assert digest(orig)=='76084740a4ed19c5183a6329cfeb3c3a35bbd8666cb3df4a07d9c8e9284867bf'
        with zipfile.ZipFile(orig) as z:
            assert len(set(z.namelist()))==len(z.namelist())==23 and z.testzip() is None
            for item in z.infolist():
                path=PurePosixPath(item.filename)
                assert path.parts[0]=='X6_SCALE_Auslaufkanal' and '..' not in path.parts
                assert not path.is_absolute() and not stat.S_ISLNK(item.external_attr>>16)
            z.extractall(tmp)
        channel=Path(tmp).resolve()/'X6_SCALE_Auslaufkanal'
        check(channel)
        basis=channel/'basis'/'X6_SCALE_Rueckstellung_Pruefpaket.zip'
        assert digest(basis)=='045137648e15897b0aaca7e94ce749b4469035827006d1f89036464cdb80de11'
        with zipfile.ZipFile(basis) as z:
            data=z.read('X6_SCALE_Rueckstellung/mechanik.py')
        assert hashlib.sha256(data).hexdigest()=='017a15857010c3810add81436ec4047815d5f67b4320a47cbd4207e6c1303480'
        (Path(tmp)/'mechanik.py').write_bytes(data)
        sys.path[:0]=[str(ROOT),str(old),str(channel),tmp]
        import rechnen
        out=rechnen.compute(old,channel)
        assert len(out)==8 and set(out)=={f.name for f in (ROOT/'daten').iterdir()}
        for name,content in out.items():
            assert content==(ROOT/'daten'/name).read_bytes(),name
        print('PASS | 8 Dateien bytegleich. 1515 Zustände, 5475 Variationszeilen, 1515 Energien.')
        print('PASS | 5491 Leseproben, 17 eingeschlossene Integrale und 49 Durchgänge.')
        print('PASS | Drei Konstruktionen F, Z, R. Interne Modellprüfung. P3 HOLD.')

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--kurz',action='store_true',help='Nur neue Rechnungen und Integrität der Basis.')
    run(p.parse_args().kurz)
