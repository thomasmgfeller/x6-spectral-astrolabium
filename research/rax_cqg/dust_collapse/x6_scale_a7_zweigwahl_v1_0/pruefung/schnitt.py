# SPDX-License-Identifier: Apache-2.0
"""Sechs Ausgangsdaten aus dem strikten Ideal von 8. Keine Zeitfortschreibung."""
from pathlib import Path
from fractions import Fraction as Q
from itertools import permutations,product
from collections import defaultdict
import sys,json
BASE=Path(__file__).resolve().parent/'basis'
sys.path.insert(0,str(BASE))
import zweige as z
from transfer import decimal
if not __debug__:raise RuntimeError("Ohne -O prüfen")
I=(11,12,13,14,18,7)
B=(8,9,10)
R=((-8,0,0),(16,-8,0),(16,-8,0),(-9,16,-8),(-9,16,-8),(1,-9,16))

def poly_det():
    """Leibniz-Entwicklung über alle Permutationen mit Monomen in den Zeitvariablen."""
    a=defaultdict(int)
    for p in permutations(range(6)):
        sign=(-1)**sum(p[i]>p[j] for i in range(6) for j in range(i+1,6))
        v,idx=sign,[]
        for k,j in enumerate(p):
            v*=R[k][j%3]
            if j>=3:
                v=-v
                idx.append(I[k])
        a[tuple(sorted(idx))]+=v
    b=defaultdict(int)
    for m in product((0,1),repeat=3):
        key=tuple(sorted(pair[k] for k,pair in zip(m,((13,12),(18,14),(7,11)))))
        b[key]+=-950272*(-1)**sum(m)
    assert {i:j for i,j in a.items() if j}==b and len(b)==8
    assert 950272*Q('.10957')*Q('.60341')*Q('1.60522')>100852
    return {'*'.join(f't{j}' for j in k):v for k,v in sorted(b.items())}

def inverse(M):
    rows=[list(map(Q,r))+[Q(i==j) for j in range(6)] for i,r in enumerate(M)]
    det=Q(1)
    for i in range(6):
        p=next(j for j in range(i,6) if rows[j][i])
        if i!=p:
            rows[i],rows[p]=rows[p],rows[i]
            det*=-1
        d=rows[i][i]
        det*=d
        rows[i]=[v/d for v in rows[i]]
        for j in range(6):
            if j==i:continue
            rows[j]=[u-rows[j][i]*v for u,v in zip(rows[j],rows[i])]
    return det,[r[6:] for r in rows]

def predict(n,rel,ci,t,w,sg):
    """Erhält nur Zeit und Gewicht auf J^-(8). Die Struktur der Fortsetzung ist vorgegeben."""
    past={i for i,j in rel if j==8}
    assert len(past)==19 and set(t)==set(w)==past and set(I)<=past
    assert 18 in past and (18,7) in rel and (18,n-1) not in rel and (n-1,18) not in rel
    assert all((i,8) in rel for i in (17,20))
    assert all((i,8) in rel for i,j in rel if j in past)
    assert all(j in past or j in B for i,j in rel if i in I)
    assert tuple(tuple(ci.get((i,j),0) for j in B) for i in I)==R
    assert all((i in past and i not in z.kw.Z) for i in I)
    # Die S2-Hüllkurve wird auf den archivierten Zentren aus den Paarzeiten bestimmt.
    x=t[20]-t[17]
    s=max(-1,min(1,x/z.H))
    assert s==sg
    c={(i,j):a for (i,j),a in ci.items() if i in past and j in past}
    c[17,18]=1-z.eps*(1+s)/2
    c[20,18]=1-z.eps*(1-s)/2
    rest=[]
    for i in I:
        g=sum(a*w[k]*(t[k]-t[j])*(int(i==j)-int(i==k))
              for (j,k),a in c.items() if i in (j,k))
        if i==7:g-=2**21*(t[7]-7)
        if i==18:g+=z.eps*w[18]*z.H*(1-s*s)/4
        rest.append(-g)
    M=[list(r)+[-t[i]*a for a in r] for i,r in zip(I,R)]
    det,inv=inverse(M)
    assert det==-950272*(t[13]-t[12])*(t[18]-t[14])*(t[7]-t[11])
    assert abs(det)>100852
    sol=[z.dot(row,rest) for row in inv]
    assert all(z.dot(row,sol)==a for row,a in zip(M,rest))
    assert all(0<u<1 for u in sol[3:])
    return [sol[j]/sol[j+3] for j in range(3)]+sol[3:],abs(det),inv

def run():
    p=poly_det()
    cases=json.loads((BASE/'Zweige.json').read_bytes())
    centers=json.loads((BASE/'Zentren_neu.json').read_bytes())
    err=[];ds=[];ts=[];ws=[];residual=[];gain=[]
    for n in (25,26):
        rel=set(map(tuple,z.model[str(n)]['E']))
        _,_,extra=z.s2.roles(rel,(0,1,2),(3,7))
        ci=z.s2.kernel(rel,extra)
        past={i for i,j in rel if j==8}
        for a in cases:
            if not a['valid'] or a['N']!=n:continue
            v=list(map(Q,centers[a['id']]))
            t={i:v[i] for i in past};w={i:v[n+i] for i in past}
            sol,d,M=predict(n,rel,ci,t,w,a['s'])
            # Erst nach der Rekonstruktion kommen die sechs Archivwerte zum Einsatz.
            target=[v[j] for j in B]+[v[n+j] for j in B]
            checks=[abs(x-y) for x,y in zip(sol,target)]
            err+=checks
            ts.append(max(checks[:3]));ws.append(max(checks[3:]))
            ds.append(d)
            assert target[3]>Q('.00325')
            # Differenz der Zeile 18 bei alleinigem Wechsel von t8.
            residual.append(9*target[3]*Q('2e-7'))
            gain.append(sum(abs(e-target[0]*f) for e,f in zip(M[0],M[3])))
    assert len(err)==180 and max(err)<Q("1e-61")
    return dict(Zeilen=I, Matrix=R, Entwicklung=p, Permutationen=720, Pruefungen=len(err),
                Vergleiche=len(ds),det_min_Zentren=decimal(min(ds),False),
                MaxZeitfehler_Zentren=decimal(max(ts),True),MaxGewichtsfehler_Zentren=decimal(max(ws),True),
                min_Betrag_Differenz_R18_bei_2e_7_Zentren=decimal(min(residual),False),
                max_Zeilennorm_an_Zentren=decimal(max(gain),True),
                Vorbehalt="Mittenkontrolle, kein Fehlerbudget für gestörte Messwerte oder unbekannte Geometrie.")
if __name__=='__main__':print(json.dumps(run(),ensure_ascii=False,indent=2))
