# SPDX-License-Identifier: Apache-2.0
"""Ausführung mit genau drei Laufzeitdateien. Erst anschliessend Abgleich mit der Referenz."""
from pathlib import Path
from itertools import product
from fractions import Fraction as Q
import sys,subprocess,shutil,json
from tempfile import TemporaryDirectory
ROOT=Path(__file__).resolve().parent
if not __debug__:raise SystemExit('Ohne -O ausführen.')
def isoliert():
    with TemporaryDirectory() as td:
        for name in ['abschluss.py','wachstum.py','Felder.json']:
            shutil.copyfile(ROOT/name,Path(td)/name)
        prog="""import sys,json
from itertools import product
sys.path.insert(0,'.')
from wachstum import *
for m in 'LBU':
    for s in (-1,1):
        l,h=FENSTER[m]
        grid=list(product((-A,Q(),A),(l,(l+h)/2,h),(Q('2048.99'),Q(2049),Q('2049.01'))))
        grid += [(Q(),Q(1941),Q(2049)),(A*Q(2,7),l+(h-l)*Q(3,11),Q(2049)-Q(1,333))]
        for a,d,w in grid:
            alt=None
            for seed in (0,11,269):
                past,felder,k=wachse(m,d,a,s,w,seed)
                assert k[18]==k[21]==k['T']==(m,d,a,s,w)
                assert k[15]==(ALPHA*felder[16][1],(BETA+ELL)*felder[19][1])
                assert k[16]==k[15][1]
                assert k[22]==(m,d)
                assert all(set(list(past)[:j])>=past[v] for j,v in enumerate(past))
                n=len(past)
                nr=lambda i:n-1 if i=='T' else i
                edges=sorted((nr(i),nr(j)) for j,v in past.items() for i in v)
                f={nr(i):list(map(str,row))for i,row in felder.items()}
                assert alt is None or alt==(edges,f)
                alt=edges,f
            print(json.dumps([m,s,str(d),str(a),str(w),edges,f]))
"""
        result=subprocess.run([sys.executable,'-IBS','-c',prog],cwd=td,check=True,stdout=subprocess.PIPE)
        assert len(list(Path(td).iterdir()))==3
        return [json.loads(z)for z in result.stdout.splitlines()]
def original(daten):
    sys.path.insert(0,str(ROOT/'ref'/'ref'))
    from schalter import schalte
    S=2**21
    eps=Q(1,10**11)
    models,tau=json.loads((ROOT/'ref/ref/old/i13/Modell.json').read_bytes())
    korrekturen={(i,j):-eps for i,j in [(15,16),(16,18),(17,18),(18,7)]}
    korrekturen.update({(22,7):Q(-89,8),(22,21):Q(19969,256)})
    vorher=json.loads((ROOT/'ref/Beispiele.json').read_bytes())
    nzeilen=0
    grenze=Q()
    cases=[]
    for m,s,d,a,W,e,f in daten:
        d,a,W=map(Q,(d,a,W))
        n=len(f); T=n-1
        assert n==25+(s+1)//2
        E=set(map(tuple,e))
        assert len(E)==len(e)==(190 if n==25 else 207)
        assert E==set(map(tuple,models[str(n)]['E']))|({(11,T),(13,T)} if s==1 else set())
        t,w=zip(*(tuple(map(Q,f[str(i)])) for i in range(n)))
        assert t[:3]==(0,1,2+Q(32,S))
        assert all(0<w[i]<1 if i not in (15,17,20,22) else w[i]==0 for i in range(n))
        for i in (0,1,2,3,7):assert w[i]==Q(models[str(n)]['fixed'][str(n+i)])
        assert w[T]==Q(1,2**20)
        assert w[4]==w[5] and t[4]==t[5]==t[6]
        if s==1:assert w[23]==w[24] and t[23]==t[24]
        impuls=(0,(a-d*eps/10**6)/2,(a+d*eps/10**6)/2,-a)
        Z=dict(zip((15,17,20,22),impuls))
        for j,mu in zip(Z,tau['H']['32']):assert t[j]==Q(mu)+Z[j]/(2*S)
        F=[Q(19)]*n;J=[Q()]*n
        for i,j in E:
            assert t[i]<t[j]
            k=sum((i,b)in E and (b,j)in E for b in range(n))
            c=(1,-9,16,-8,0)[min(k,4)]+korrekturen.get((i,j),0)
            F[j]+=c*(t[j]-t[i])**2
            wert=c*w[j]*(t[j]-t[i])
            J[i]+=wert
            J[j]-=wert
        assert sum(J)==0
        j0,j1,j2,*_=schalte(m,d,s,0)
        for j,v in {0:j0,1:j1,2:j2,3:S*(t[3]-Q(19,6))-(W-2048),7:S*(t[7]-7),**Z}.items():
            J[j]-=v
        residual=[F[j]for j in (4,5,6,11,12,13,14,16,18,19,21,*range(23,T))]
        residual+=[J[j]for j in range(T)if j not in (8,9,10)]
        assert len(residual)==2*n-17
        nzeilen+=len(residual)
        grenze=max(grenze,max(map(abs,residual)))
        if (a,d,W)==(0,1941,2049):
            if n==26:
                alt=next(g for g in vorher if g['Modus']==m and g['extra']==[11,13])
                assert abs(Q(alt['x'])-w[16])<Q('2.2e-23') and abs(Q(alt['y'])-w[19])<Q('1e-24')
            cases.append((m,n,w[16],w[19],w[4],w[6]))
    assert len(cases)==6 and len(daten)==174 and nzeilen==5916
    assert grenze<Q('7e-21')
    print('PASS 174 Eingaben, 522 Vorwärtsläufe, 5916 direkte Gleichungen. Maximaler Rest < 7e-21.')
    print('D=1941, a=0, W=2049. Spalten w16 w19 w4 w6')
    for m,n,*ws in cases:print(m,n,*[format(float(x),'.13f')for x in ws])
if __name__=='__main__':original(isoliert())
