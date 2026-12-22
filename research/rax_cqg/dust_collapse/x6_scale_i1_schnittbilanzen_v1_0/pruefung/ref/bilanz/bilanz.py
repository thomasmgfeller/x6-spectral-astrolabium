# SPDX-License-Identifier: Apache-2.0
"""Signierte S1-Flüsse an 19 und über echte Zeitschnitte, alle neun Quader."""
from pathlib import Path
import sys

if not __debug__:
    raise SystemExit('Bitte ohne -O starten.')
HIER = Path(__file__).resolve().parent
sys.path.insert(0, str(HIER.parent/'impuls'))
from impuls import (P, S, I, Q, GRENZEN, U, dbox, teilen, spalten, dsystem,
                    normiere, sym, fix, h, lo, hi, schalte, FEST, DW, drin)
assert P == HIER.parent/'ref'


def modell(m, n, j):
    """Wie in I1.12. Beide Enden behalten Gewicht h, die Zeiten sind T±u."""
    s = 2*n-51
    _,r,q,eq,b,frei,G,t,w,z,status,krit = dbox(m,s,j)
    delta,E = teilen(n,j)
    u = U*sym(-50)
    if delta:
        H,b0,f0,G0,_ = dsystem(m,s,j)
        assert (b0,f0,G0)==(b,frei,G) and normiere(H,z)==eq
        ids = [i for i in range(n-1) if i not in (8,9,10)]
        for i,v in delta.items():
            H[len(H)-len(ids)+ids.index(i)] -= h*v*u
        _,r,q,_ = fix(H,z)
    assert status=='OK' and q<Q('.06') and min(lo(k,r) for k in krit.values())>0
    assert all(lo(t[-1]-t[i],r)>U for i,k in E if k>=n-1)
    c = spalten(n+1,E)
    assert set(c)==E and FEST.keys()<=E
    for edge,v in FEST.items():
        c[edge] += v
    return E,c,t[:-1]+[t[-1]+u,t[-1]-u],w[:-1]+[h,h],r


def pruefe(m,n,j):
    E,c,t,w,r = modell(m,n,j)
    L = {(i,k) for i,k in E if not any((i,z) in E and (z,k) in E for z in range(n+1))}
    assert {(22,7),(19,7),(19,21),(16,19)}<=L
    assert {(i,k) for i,k in L if 19 in (i,k)} == {(16,19),(19,7),(19,21)}
    assert c[22,7]==-Q(81,8) and c[19,7]==c[19,21]==c[16,19]==1

    def box(v):
        return I(lo(v,r),hi(v,r))

    # An 8,9,10 ist X_i=w_i t_i gespeichert. Kein betrachteter Strom beginnt dort.
    offen = (8,9,10)
    def f(i,k):
        assert i not in offen
        return c[i,k]*(t[k]-w[k]*t[i] if k in offen else w[k]*(t[k]-t[i]))

    negativ,positiv = box(f(22,7)),box(f(19,7))
    drin(negativ,'-.074272','-.074271')
    drin(positiv,'.007866','.007867')
    ein = sum(f(i,k) for i,k in E if k==19)
    aus = sum(f(i,k) for i,k in E if i==19)
    assert ein == w[19]*(8*t[1]-16*t[2]+9*t[15]-t[16])
    drin(box(ein),'-.00704','-.00630')
    # Stationarität setzt aus=ein. Die Einschliessungen dürfen sich nicht widersprechen.
    assert lo(aus-ein,r)<=0<=hi(aus-ein,r)
    rest = f(19,7)+f(19,21)-f(16,19)
    assert lo(f(19,21),r)>0 and lo(f(19,7)-f(16,19),r)>Q('.00084')
    drin(box(rest),'.00369','.00442')

    a = {0,1,2,15}
    assert {(7,8),(8,9),(9,10)}<=E
    for zeit,ideal in ((Q('3.1'),a),(Q('3.2'),a|{3})):
        for i in range(n+1):
            if i in offen:
                continue   # t_10 > t_9 > t_8 > t_7
            if i in ideal:
                assert hi(t[i],r)<zeit
            else:
                assert lo(t[i],r)>zeit
        assert all(k not in ideal or i in ideal for i,k in E)

    # J_0,J_1,J_2 sind affin in D. J_15=p_15=0. J_3 ist die Stellerreaktion.
    ends = [schalte(m,d,2*n-51,0)[:3] for d in GRENZEN[m]]
    assert all(row[0]<=Q('-.187') and row[0]+row[1]>=Q('3.278') for row in ends)
    vals = list(map(sum,ends))
    vorher = I(min(vals),max(vals))
    nachher = vorher+box(S*(t[3]-Q(19,6))-1-DW*sym(-3))
    drin(vorher,'3.579','3.712')
    drin(nachher,'-.372','-.124')
    direkt = []
    for ideal,last in ((a,vorher),(a|{3},nachher)):
        strom = sum(f(i,k) for i,k in E if i in ideal and k not in ideal)
        assert lo(strom,r)<=last.h and hi(strom,r)>=last.l
        direkt.append(box(strom))
    drin(direkt[0],'3.579','3.712')
    drin(direkt[1],'-.334','-.205')
    print(m,'N'+str(n),'D'+str(j),*(box(x).ints(10**6) for x in (ein,rest)),
          *(x.ints(10**6) for x in direkt),flush=True)


if __name__=='__main__':
    print('×10⁶ | Eingang 19 | Rest 19 nur Hasse | Schnitt 3,1 | Schnitt 3,2')
    for n,j in ((25,1),(26,1),(26,2)):
        for m in 'LBU':
            pruefe(m,n,j)
    print('PASS | 9 Quader, vorzeichenwechselnde Flüsse und Schnitte')
