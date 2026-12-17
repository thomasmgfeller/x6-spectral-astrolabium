# SPDX-License-Identifier: Apache-2.0
"""Offline-Prüfung der Versuche. Aufruf python3 -I -B -S verify.py"""
import sys
import argparse
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import hashlib
ROOT=Path(__file__).resolve().parent
def check():
    if not __debug__:raise SystemExit('Optimierungen deaktivieren.')
    path=ROOT/'SHA256SUMS'
    if not path.exists():raise SystemExit('SHA256SUMS fehlt')
    records={}
    for line in path.read_text().splitlines():
        h,s=line.split('  ',1)
        assert s not in records and '..' not in Path(s).parts and not Path(s).is_absolute()
        records[s]=h
    for f,h in records.items():
        assert hashlib.sha256((ROOT/f).read_bytes()).hexdigest()==h,f
    for name in ('SHA256SUMS','SHA256_536'):
        for line in (ROOT/'quellen'/name).read_text().splitlines():
            h,f=line.split('  ',1)
            if name=='SHA256_536' and not f.endswith('/Zertifikat.lean'):continue
            src=ROOT/'quellen'/Path(f).name
            if src.exists():assert hashlib.sha256(src.read_bytes()).hexdigest()==h
    print('SHA-256 PASS',len(records),'Dateien',flush=True)
def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--jobs',type=int,default=2)
    parser.add_argument('--hash-only',action='store_true')
    args=parser.parse_args()
    assert 1<=args.jobs<=8
    check()
    if args.hash_only:return
    sys.path.insert(0,str(ROOT))
    import ablauf,auswertung,nachtest,zusatz,zertifikat,kontrolle,differenzen
    with TemporaryDirectory() as tmp:
        z=Path(tmp)/'daten'
        ablauf.run(z,args.jobs)
        auswertung.compare(z)
        print('Erstversuch abgeschlossen',flush=True)
        nachtest.run(z,args.jobs)
        zusatz.run(z,args.jobs)
        print('Nachtests abgeschlossen',flush=True)
        zertifikat.run(z,args.jobs)
        kontrolle.run(z)
        differenzen.run(z)
        expected=ROOT/'daten'
        assert sorted(p.name for p in z.iterdir())==sorted(p.name for p in expected.iterdir())
        for f in sorted(z.iterdir()):assert f.read_bytes()==(expected/f.name).read_bytes(), f.name
        print('Reproduktion PASS',len(list(z.iterdir())),'Dateien bytegleich')
        a=json.loads((z/'Zusatzvergleich.json').read_text())
        print('Treffer mit Kräften / mit Gewicht 4:',a['base']['Alle']['both'],a['9']['Alle']['both'],'von',a['9']['Alle']['cases'])
if __name__=='__main__':main()
