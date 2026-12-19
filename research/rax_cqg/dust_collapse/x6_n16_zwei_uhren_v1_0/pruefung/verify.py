"""Prüfe Integrität, N16-Ausgangsfall, exakte Zertifikate und alle Messrechnungen."""
from pathlib import Path
import sys,csv,hashlib,json,math,subprocess
root=Path(__file__).resolve().parent
if not __debug__: raise SystemExit('Bitte ohne -O ausführen.')
def verify():
    for line in (root/'SHA256SUMS').read_text().splitlines():
        expected,name=line.split('  ',1)
        if hashlib.sha256((root/name).read_bytes()).hexdigest()!=expected:
            raise SystemExit('Prüfsummenfehler bei '+name)
    print("SHA256SUMS PASS",flush=True)
    subprocess.run([sys.executable,str(root/'ausgangstest.py')],check=True)
    import beweis,messung
    ref=json.loads((root/'zertifikat.json').read_text())
    assert json.loads(json.dumps(beweis.generate()))==ref
    print("Exakte Polynome und Zweige PASS")
    rows=messung.run(ref)
    with (root/'messwerte_modell.csv').open(newline='') as f: reference=list(csv.DictReader(f))
    assert len(reference)==len(rows)==25
    for a,b in zip(reference,rows):
        assert a.keys()==b.keys() and a['mode']==b['mode']
        for key in b:
            if key!='mode':
                assert math.isclose(float(a[key]),float(b[key]),rel_tol=0.,abs_tol=1e-9 if key=='R' else 1e-12)
    print("Vierzweigphasen, klassische Kontrollen, partielle Transposition und Tabellen PASS")
if __name__=='__main__':verify()
