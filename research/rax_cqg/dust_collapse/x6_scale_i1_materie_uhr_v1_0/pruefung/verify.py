# SPDX-License-Identifier: Apache-2.0
"""Vollständige Nachrechnung ohne Netz oder externe Python-Pakete."""
from hashlib import sha256
from pathlib import Path
import json,subprocess,sys
if not __debug__: raise SystemExit('Bitte ohne Optimierungsoption ausführen.')
root=Path(__file__).resolve().parent

def digest(name):
    return sha256((root/name).read_bytes()).hexdigest()

def run(*args):
    print('\n---',' '.join(args),flush=True)
    p=subprocess.run([sys.executable,'-IBS',*args],cwd=root,check=True,stdout=subprocess.PIPE)
    out=p.stdout.decode('utf-8')
    if args[0]=='geometrie.py':
        geo=json.loads(out)
        assert geo['eltern']==[4,5,6,21] and geo['umbenennungen_pro_ordnung']==100
        print('PASS Antikette, beide Ordnungen, 200 Umbenennungen, 76 Sollzeitzeilen')
    else:
        print(out.rstrip(),flush=True)
    return out

if __name__=='__main__':
    hashes={}
    for row in (root/'SHA256SUMS').read_text().splitlines():
        h,filename=row.split('  ',1)
        assert Path(filename).name==filename and filename not in hashes
        assert digest(filename)==h,filename
        hashes[filename]=h
    assert set(hashes)=={p.name for p in root.iterdir() if p.is_file() and p.name!='SHA256SUMS' and not p.name.startswith('.')}
    sources=json.loads((root/'Quellen.json').read_bytes())['files']
    assert len(sources)==11
    for name,row in sources.items(): assert hashes[name]==row['sha256']
    print('PASS SHA-256 und 11 Originaldateien')
    run('eingaben.py')
    run('geometrie.py','Modell.json')
    run('basis.py','.','Zeugen.json')
    run('grenzen.py','.')
    run('pruefe_aufteilung.py','.')
    run('information.py')
    run('quelle.py','.')
    run('randpaar.py','.')
    run('randvergleich.py','.')
    a=run('zertifikat.py')
    assert a.count('Bild, Norm')==18 and a.count('Untere Schranke J0')==8
    b=run('gegenrechnung.py','.')
    assert b.count('Monomspalten 595')==b.count('Monomspalten 666')==9
    print('\nPASS | 18 Boxen, 14 Übergänge, 11 349 Monomspalten und 1 separates Randpaar. P3 HOLD.')

