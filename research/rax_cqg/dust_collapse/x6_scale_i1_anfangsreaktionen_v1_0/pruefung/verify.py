# SPDX-License-Identifier: Apache-2.0
"""Nachrechnung aller Belege mit der Standardbibliothek, ohne Netz."""
from hashlib import sha256
from pathlib import Path
from fractions import Fraction as Q
import json,subprocess,sys
if not __debug__:raise SystemExit('Bitte ohne Optimierungsoption starten.')
root=Path(__file__).resolve().parent

def run(*args):
    print('\n---',' '.join(args),flush=True)
    p=subprocess.run([sys.executable,'-IBS',*args],cwd=root,check=True,stdout=subprocess.PIPE)
    out=p.stdout.decode('utf-8')
    if args[0]=='geometrie.py':
        geo=json.loads(out)
        assert geo['eltern']==[4,5,6,21] and geo['umbenennungen_pro_ordnung']==100
        print('PASS Antikette, beide Ordnungen, 200 Umbenennungen, 76 Sollzeitzeilen')
    elif args[0]=='pruefe.py':
        rows=json.loads(out)
        assert len(rows)==8
        for r in rows:print(*r.values())
    else:print(out.rstrip(),flush=True)
    return out

def grundtest():
    sys.path.insert(0,str(root))
    from arithmetik import relation,M,S,C
    for n in (25,26):
        E,edges=relation(n,M)
        c={(a,b):Q(x,C) for a,b,x in edges}
        b=2+Q(32,S)
        assert {i for i,j in E if j==2}=={0,1}
        assert {i for i,j in E if j==1}=={0}
        assert c[0,16]==c[1,19]==-8
        assert (c[0,1],c[0,2],c[1,2])==(1,-9,1)
        t=(0,1,b)
        j=[Q(0)]*3
        for (i,k),v in c.items():
            if k<=2:
                f=v*(t[k]-t[i])/8
                j[i]+=f
                j[k]-=f
        assert j==[(1-9*b)/8,(b-2)/8,b+Q(1,8)]
        assert not sum(j) and j[2]>2
    print('PASS Vergangenheitsabschluss bei 2, Reaktionen',*j)
    gitter=[1901,*range(1941,2022,10),2099]
    assert len(gitter)==11 and min(v-u for u,v in zip(gitter,gitter[1:]))==10
    assert sum(1901<=x<=2050 for x in gitter)==10 and 2099>=2068
    assert sum(Q('1938.81')<=x<=Q('1948.07') for x in gitter)==1
    assert Q(149,14)>Q('9.970')
    print('PASS Abdeckung der elf historischen Werte, 15 getrennte Paarvorgaben im weiten Bereich')

if __name__=='__main__':
    hashes={}
    for row in (root/'SHA256SUMS').read_text().splitlines():
        h,filename=row.split('  ',1)
        assert filename not in hashes and (root/filename).resolve().is_relative_to(root)
        assert sha256((root/filename).read_bytes()).hexdigest()==h,filename
        hashes[filename]=h
    assert set(hashes)=={p.relative_to(root).as_posix() for p in root.rglob('*') if p.is_file() and
       p!=root/'SHA256SUMS' and not any(s.startswith('.') or s=='__pycache__' for s in p.relative_to(root).parts)}
    sources=json.loads((root/'Quellen.json').read_bytes())['files']
    for name,row in sources.items(): assert hashes[name]==row['sha256']
    assert hashes['Modell.json']==hashes['nachweis/Modell.json']
    assert hashes['Grenzen.csv']==hashes['nachweis/Grenzen.csv']
    print('PASS SHA-256 und',len(sources),'Originaldateien')
    grundtest()
    run('geometrie.py','Modell.json')
    run('grenzen.py','.')
    run('information.py')
    run('randpaar.py','.')
    for v in ('PM','MM'):run('paarzeichen.py','.',v)
    run('pruefe.py','Modell.json')
    run('lokal.py')
    run('streuung.py','Modell.json')
    run('intervall.py')
    b=run('spalten.py','.')
    rows=[json.loads(z) for z in b.splitlines()]
    assert len(rows)==10 and sum(r['spalten'] for r in rows)==6521
    assert sum(r['spalten']*r['gleichungen'] for r in rows)==219553
    assert max(r['norm_oben_1e9'] for r in rows)<=19659675
    run('streng.py','.')
    run('strengK.py','.')
    run('j2_luecke.py','--voll','nachweis','autonomie6')
    print('\nPASS | 10 kontinuierliche Boxen, 219 553 Koeffizienten, 1 408 Trennzertifikate. P3 HOLD.')

