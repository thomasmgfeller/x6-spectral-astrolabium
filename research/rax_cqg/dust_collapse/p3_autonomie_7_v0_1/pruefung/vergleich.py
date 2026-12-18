# SPDX-License-Identifier: Apache-2.0
"""Verifikation der Gleichheit der Vorgängerdaten und der getrennten Gewichtsmengen."""
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path
import sys, json, hashlib, csv, io
if not __debug__:raise RuntimeError('Ohne Optimierung starten.')
base=Path(__file__).resolve().parent
if __name__=='__main__':
    sys.path.insert(0,str(Path(sys.argv[1]).resolve()))
    sys.path.insert(0,str(base))
from modell import graph,S,EPS,target,grid,SCALE as D
from zeugen import inputs,S72,rad
from grenzen import data
def lines(streifen,W):
    keys={(n,j,sg) for n in [25,26]for j in [16,19]for sg in [-1,1]}
    out={}
    for r in streifen:
        if r['W']!=W:continue
        a,b,m,C=[Q(r[k],D) for k in ('a','b','m','L')]
        j=19 if b else 16
        sg=b if b else a
        assert abs(sg)==1
        key=(r['n'],j,int(sg))
        keys.remove(key)
        out[key]=(a,m,C)
    assert not keys
    def box(n,d,j,x=0):
        z=[]
        for sg in [1,-1]:
            a,m,C=out[n,j,sg]
            z.append(sg*(C-m*d-(a*x if j==19 else 0)))
        return tuple(z)
    return box
def audit():
    raw=(base/'Plan.json').read_bytes()
    assert hashlib.sha256(raw).hexdigest()=='5d259cd608c68d79b14d5885bd47f7aa273998d1c07c4421a6daba694f74fdf8'
    plan=json.loads(raw)
    assert (plan['g'],plan['k'],plan['W'],plan['K'])==('H',32,2049,2*S)
    X=Q(plan['bei_19_festes_w16'])
    assert X==Q('0.048') and X*5/36==Q(1,150)
    A,B=([Q(i,plan['d_Nenner'])for i in plan[k]]for k in ('pruefe_16','pruefe_19'))
    assert len(A)==2 and len(B)==9 and len(set(A+B))==11
    rows=json.loads((base/'Zeugen.json').read_bytes())
    assert len(rows)==22
    centers={(r['n'],Q(r['d'])):r for r in rows}
    assert set(centers)=={(n,d)for n in (25,26)for d in A+B}
    for g,k in grid():
        assert Q(target[g][str(k)][0])==3+Q(k,S)
    chain=[0,1,2,15,16,19]
    for n in (25,26):
        src,c,o=graph(n)
        for idx,i in enumerate(chain):
            assert src[i]==set(chain[:idx])
            assert c[i]==graph(51-n)[1][i]
        assert c[16]=={0:-8,1:16,2:-9,15:1-EPS}
        assert c[19]=={1:-8,2:16,15:-9,16:1}
        assert all(i not in src[j]and j not in src[i]for i in (3,17,20,22)for j in (16,19))
        assert 18 in o[16] and 18 not in src[19] and 19 not in src[18]
    for r in rows:
        n=r['n'];d=Q(r['d'])
        assert all(r[k]==plan[k] for k in ('g','k','W','K'))
        g,p=inputs(r)
        assert p=={15:0,17:-EPS*d/2,20:EPS*d/2,22:0}
        assert [g[i] for i in chain[:4]]==[0,1,2+Q(32,S),3+Q(32,S)]
        assert [g[i+n]for i in chain[:4]]==[Q(1,8)]*3+[0]
        if d in B:assert g[n+16]==X
    print('PASS | Je 11 vollständige Lösungen, identische Daten vor 16, neun je Ordnung zusätzlich mit w16 = 0,048.')
    streifen=data()
    res={};table=[]
    for W in ([0,4096],[2048,2049]):
        f=lines(streifen,W)
        upper=max(f(n,A[0],16)[1]for n in [25,26])
        lower=min(f(n,A[1],16)[0]for n in [25,26])
        assert upper<lower
        ll=sorted(centers)
        for n,d in ll:
            r=centers[n,d]
            x=Q(r['x']);y=Q(r['center'][n+19],S72)
            lo,hi=f(n,d,16)
            assert lo<x<hi<Q(1,10)
            l,h=f(n,d,19,x)
            assert l<y-rad<y+rad<h
            if d in B:assert h<Q(1,150) or l>Q(1,150)
            if W==[2048,2049]:
                table.append([n,int(d*10**6),lo*D//1,-(-hi*D//1),x*D//1,l*D//1,-(-h*D//1),y*D//1,-(-y*D//1)])
        # Differenzen zweier affiner Schranken haben ihr Minimum an einem Rand.
        def gap(pair1,pair2,x):
            return f(*pair2,19,x)[0]-f(*pair1,19,x)[1]
        tests={}
        for key,dl,xs in [('neun bei 0.048',B,[X]),('neun allgemein',B,[0,Q(1,10)]),('elf allgemein',A+B,[0,Q(1,10)])]:
            pairs=list(combinations([r for r in ll if r[1]in dl],2))
            mi=min(gap(u,v,x) for u,v in pairs for x in xs)
            assert mi>0
            tests[key]=mi
        assert upper<X and X<lower if W==[2048,2049] else True
        assert tests['elf allgemein']>Q('0.00000064')
        assert tests['neun bei 0.048']>Q('0.00000067')
        if W==[2048,2049]:
            assert upper<Q('0.045879') and lower>Q('0.059621') and lower-upper>Q('.013742')
        else:
            assert upper<Q('0.052175')and lower>Q('0.058523')and lower-upper>Q('.006349')
        v={'max16_A':-(-upper*D//1),'min16_B':lower*D//1,'Abstand16':(lower-upper)*D//1}
        v.update({k:h*D//1 for k,h in tests.items()})
        res[str(W)]=v
        print('PASS | W',W,'in 10^-18',v)
    header='N d_in_Millionsteln untere_Grenze_w16 obere_Grenze_w16 exaktes_w16_im_Zeugen untere_Grenze_w19_bei_diesem_w16 obere_Grenze_w19_bei_diesem_w16 Zentrum_w19_ab Zentrum_w19_auf'.split()
    b=io.StringIO();cw=csv.writer(b,lineterminator='\n')
    cw.writerow(header);cw.writerows(table)
    return {'Grenzen.csv':b.getvalue().encode(),'Bilanz.json':(json.dumps(res,indent=2)+'\n').encode()}
if __name__=='__main__':
    for path,result in audit().items():
        assert (base/path).read_bytes()==result,path
    print('PASS | Grenzen.csv und Bilanz.json bytegleich. Keine gemeinsame lokale Auswahl.')
