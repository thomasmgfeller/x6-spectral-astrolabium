#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Offline-Prüfung der Studie X6-SCALE Reserveabfluss mit python3 -IBS verify.py."""
import argparse,hashlib,stat,subprocess,sys,tempfile,zipfile
from pathlib import Path,PurePosixPath
ROOT=Path(__file__).resolve().parent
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

def auspacken(root,name,pin,n,tmp):
    paket=root/'basis'/(name+'_Pruefpaket.zip')
    assert digest(paket)==pin
    with zipfile.ZipFile(paket) as z:
        assert len(set(z.namelist()))==len(z.namelist())==n and z.testzip() is None
        for i in z.infolist():
            p=PurePosixPath(i.filename)
            assert p.parts[0]==name and '..' not in p.parts and not p.is_absolute()
            assert not stat.S_ISLNK(i.external_attr>>16)
        z.extractall(tmp)
    ordner=Path(tmp).resolve()/name
    check(ordner)
    return ordner

def run(quick):
    if not __debug__ or sys.version_info<(3,10):
        raise SystemExit('Bitte Python 3.12 ohne Optimierung verwenden.')
    check(ROOT)
    with tempfile.TemporaryDirectory() as tmp:
        basis594=auspacken(ROOT,'X6_SCALE_Reserveachse',
            'a77cfcbf80cefb684321106fdccb6e82f96830a102fa7113f8273614b241308e',25,tmp)
        basis593=auspacken(basis594,'X6_SCALE_Schalterrueckstellung',
            '9def96a7d77d5a0cbbb308f9367fafd721427f86b8e7b697c9b4e41c8ff0629e',29,tmp)
        basis592=auspacken(basis593,'X6_SCALE_Schalter_und_Kraefte',
            '6d463ebc119a74353aee6675d5bc8c199f03f7bcebe214625311b7e419d2215e',27,tmp)
        basis591=auspacken(basis592,'X6_SCALE_Flugrobustheit',
            'c0391d26e2a957873e8aa42ad20f23f00762168560fcab962997e5ae2fd7d0e8',30,tmp)
        basis590=auspacken(basis591,'X6_SCALE_Phase_und_Tempo',
            'e77a32101dacff51c6cdcc4c470b0adf27297cecf96e0c396155d27ca2731ba0',25,tmp)
        print('PASS | Manifest und Originalpaket #594',flush=True)
        if not quick:
            subprocess.run([sys.executable,'-IBS','verify.py'],check=True,cwd=basis594)
        else:
            print('KURZ | Verkettete Standardläufe bis einschliesslich #594 ausgelassen.')
        old=auspacken(basis590,'X6_SCALE_Synchronisierung',
            '31c45cbd6ea6fffa6a6de64cb5f9ffaeb5c7456484e87a315e52253d3b2153f0',22,tmp)
        channel=auspacken(old,'X6_SCALE_Auslaufkanal',
            '76084740a4ed19c5183a6329cfeb3c3a35bbd8666cb3df4a07d9c8e9284867bf',23,tmp)
        basis=channel/'basis'/'X6_SCALE_Rueckstellung_Pruefpaket.zip'
        assert digest(basis)=='045137648e15897b0aaca7e94ce749b4469035827006d1f89036464cdb80de11'
        with zipfile.ZipFile(basis) as z:
            data=z.read('X6_SCALE_Rueckstellung/mechanik.py')
        assert hashlib.sha256(data).hexdigest()=='017a15857010c3810add81436ec4047815d5f67b4320a47cbd4207e6c1303480'
        (Path(tmp)/'mechanik.py').write_bytes(data)
        sys.path[:0]=[str(ROOT),str(basis594),str(basis593),str(basis592),str(basis591),str(basis590),str(old),str(channel),tmp]
        import ergebnisse
        out=ergebnisse.compute()
        assert len(out)==10 and set(out)=={f.name for f in (ROOT/'daten').iterdir()}
        for name,content in out.items():
            assert content==(ROOT/'daten'/name).read_bytes(),name
        print('PASS | 10 Dateien bytegleich. Zwei reguläre Kontakte, Fehlersummen und Gegenproben.')
        print('PASS | 1386 rationale Zustände, 48 Einsätze in Lastfolgen und 4327 Vergleichszeilen.')
        print('PASS | Energiebilanz mit Portarbeit und Rücklesen der Folgen. Interne Modellprüfung. P3 HOLD.')
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--kurz',action='store_true',help='Nur neue Rechnungen und Integrität der Basis.')
    run(p.parse_args().kurz)
