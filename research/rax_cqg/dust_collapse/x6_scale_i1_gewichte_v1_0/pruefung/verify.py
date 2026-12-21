# SPDX-License-Identifier: Apache-2.0
"""Offline-Nachrechnung des Gewichtsmodells, ohne Netz oder Zusatzpakete."""
from pathlib import Path
from hashlib import sha256
import subprocess,sys,json,tempfile,shutil
if not __debug__:raise RuntimeError('Bitte ohne -O starten.')
root=Path(__file__).resolve().parent
def digest(f):return sha256(f.read_bytes()).hexdigest()
def hashes():
    h={}
    for line in (root/'SHA256SUMS').read_text().splitlines():
        d,name=line.split('  ',1)
        assert name not in h and (root/name).resolve().is_relative_to(root)
        assert digest(root/name)==d,name
        h[name]=d
    assert set(h)=={str(p.relative_to(root))for p in root.rglob('*')if p.is_file() and p!=root/'SHA256SUMS'
       and not any(s.startswith('.') or s=='__pycache__'for s in p.relative_to(root).parts)}
    assert h['i13/SHA256SUMS']=='f705f0cadbb735a516b4c159ff093b3dcbcf7ff50ca43953232a923f947aade6'
    for line in (root/'i13/SHA256SUMS').read_text().splitlines():
        d,name=line.split('  ',1)
        assert h['i13/'+name]==d
    print('PASS SHA-256, Referenz I1.3 und neue Dateien.',flush=True)
def run(*args,base=root):
    print('\n---',' '.join(args),flush=True)
    p=subprocess.run([sys.executable,'-IBS',*args],cwd=base,stdout=subprocess.PIPE,check=True)
    if args[0]=='affin.py':
        assert json.loads(p.stdout)==json.loads((root/'Befund.json').read_bytes())
        print('PASS alle Aussagen zu affinen Regeln und Grenzwerten aus Befund.json')
    elif args[0]=='i13/verify.py':
        assert p.stdout.decode('utf-8').splitlines()[-1].startswith('PASS | 10')
        print(p.stdout.decode('utf-8').splitlines()[-1])
    else:print(p.stdout.decode('utf-8').rstrip(),flush=True)
    return p.stdout
def isoliert():
    with tempfile.TemporaryDirectory() as tmp:
        t=Path(tmp)
        (t/'i13').mkdir()
        for name in ['entwurf.py','reihe.py','erzeugen.py','i13/Modell.json','i13/basis.py','i13/arithmetik.py','i13/intervalle.py']:
            shutil.copyfile(root/name,t/name)
        assert not (t/'Tafel.json').exists()
        run('erzeugen.py','--schreiben',base=t)
        assert digest(t/'Tafel.json')==digest(root/'Tafel.json')
    with tempfile.TemporaryDirectory() as tmp:
        t=Path(tmp)
        for name in ['empfaenger.py','Tafel.json','kanal.py']:shutil.copyfile(root/name,t/name)
        run('kanal.py',base=t)
        for p in ['0.388394','0.328655']:run('empfaenger.py','L','0.001941',p,base=t)
    print('PASS Neuerzeugung ohne alte Lösungen. Empfänger ohne Modell, Ordnungsdatei oder Gleichungslöser.')
if __name__=='__main__':
    hashes()
    isoliert()
    run('abgleich.py')
    run('eindeutigkeit.py','i13')
    run('skalar.py','i13')
    run('affin.py','i13')
    run('endgewicht.py','i13')
    run('stellwort.py','i13')
    run('i13/verify.py')
    print('\nPASS 6 stationäre Familien. Eindeutigkeit, Kanal, affine Gegenprobe und zwei unabhängige Eingriffe. P3 HOLD.')

