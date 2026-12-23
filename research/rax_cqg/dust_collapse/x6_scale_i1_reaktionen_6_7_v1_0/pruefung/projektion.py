# SPDX-License-Identifier: Apache-2.0
"""I1.16 · Strukturtest der Projektionsformel, Gegenfall und 216 Vorbereiche."""
import sys
from pathlib import Path
from itertools import combinations_with_replacement
if not __debug__:raise SystemExit('Ohne -O starten.')
R=Path(__file__).resolve().parent
sys.path[:0]=[str(R),str(R/'ref'),str(R/'ref'/'ref')]
from vorgaenger import Q, S, W7, C7, REIN, RAUS, F21, FK, P, anforderung
from auswahl import regel
from positiv import kandidaten
from gegenprobe import daten,HALB
from intervalle import I
from monoton import uhren
from auswahl import quellen
from schalter import GRENZEN

def grenzfall():
    """Beide Zeugen aus I1.14 erneut einschliessen. Äste und Endbeitrag testen."""
    from gegenprobe import (referenz,ordnung,sym,sub,direkt,beweis,lo,hi,Poly,OFFEN,pruefe_felder)
    _, z, G, x, b, _ = referenz()
    _, past, _, _=daten(26)
    h=[]; systeme=[]
    for k,eltern in enumerate((((14,23,24),(12,23,24)),((13,23,24),(13,15,17,20)))):
        E=ordnung(G,past,eltern)
        L={i:sym(i+36*k) for i in range(36)}
        t=[sub(p,L) for p in z[:26]+[sym(35)]]
        w=[sub(p,L) for p in z[26:-1]+[Poly(HALB)]*2]
        g,c=direkt(E,t,w)
        h+=g
        systeme.append((t,w,c))
    h.extend(systeme[0][1][i]-systeme[1][1][i] for i in (16,19))
    shift,r,_,_=beweis(h,2*(x+[b[25]]),72)
    for k,(t,w,c) in enumerate(systeme):
        t,w=([sub(a,shift) for a in row] for row in (t,w))
        pruefe_felder(c,t,w,[w[i] if i in OFFEN else Poly(1) for i in range(27)],b,r)
        for j,row in [(21,F21),(23,FK),(24,FK)]:
            assert row=={i:a for (i,l),a in c.items() if l==j and a}
            assert lo(sum(a*(t[j]-t[i]) for i,a in row.items()),r)>0
        assert w[7]==Poly(W7) and t[15]==Poly(Q(196609,65536))
        assert all(c.get((i,j),0)==int((k,i,j)==(1,15,26)) for i in REIN for j in (25,26))
    assert Q('10.376420917774')<lo(t[26],r)<=hi(t[26],r)<Q('10.376420917775')
    return (I(lo(t[26],r),hi(t[26],r))-Q(196609,65536))*HALB/(8*W7)

def struktur(s):
    e,g,f,w=regel(s)
    n=e+1
    _,past,sp,_=daten(n)
    assert set(past[7])==P and set(past[6])=={0,1,2,3}
    assert w[7]==W7 and sum(C7.values())!=0
    for i in REIN:
        assert REIN[i]=={k:v for (k,j),v in g.items() if j==i and v}
        assert RAUS[i]=={j:v for (k,j),v in g.items() if k==i and j in P and v}
    kinder=frozenset(range(23,e))
    for j,row in [(7,C7),(21,F21),*((i,FK) for i in kinder)]:
        assert row=={i:v for (i,k),v in g.items() if k==j and v}
    assert F21.keys()<=P and FK.keys()-{21}<=P
    assert {k:g.get((k,21),0) for k in REIN}=={2:-8,3:0,15:16}
    for j in kinder:
        assert {k:g[k,j] for k in REIN}=={2:0,3:-8,15:-8}
    assert {k:g[k,7] for k in REIN}=={2:0,3:0,15:-8}
    assert not any(v for (i,j),v in g.items() if i in REIN and j in (8,9,10))
    for m in 'LBU':
        lo,hi=GRENZEN[m]
        p=quellen(I('-1.5e-9','1.5e-9'),I(lo,hi)/10**6)
        for k in range(-32,34,6):
            t,_=uhren(s,g,f,I(k,k+6),p)
            v,u=t[21],t[23]
            r=(v-t[15])/(v-t[2]); z=(u-t[15])/(u-t[3])
            ratio=2*r*(t[15]-t[2])/(z*(t[3]-t[15]))
            assert v.l>t[15].h>t[2].h and u.l>v.h and u.l>t[3].h>t[15].h
            assert Q('7.7')<ratio.l<=ratio.h<8
    gut=[]
    for U,col in sp.items():
        def c(i):
            if i not in U:return 0
            return (1,-9,16,-8,0)[min(4,sum(i in past[k] for k in U))]
        assert all(c(i)==col[i] for i in REIN)
        if c(2) and c(3):assert not Q('7.7')<abs(Q(c(3),c(2)))<8
        sicher=not any(c(i)for i in REIN)
        if U&kinder:assert sicher
        if sicher:gut.append(U)
    mit=sum(bool(U&kinder) for U in sp)
    assert (len(sp),len(gut),mit)==((452,73,18) if s<0 else (488,109,54))
    paare=sum(kinder<=A|B for A,B in combinations_with_replacement(gut,2))
    assert paare==(1161 if n==25 else 2133)
    print('N',n,'| Spalten',len(sp),'neutral',len(gut),'mit Kind',mit,
          '| neutrale ungeordnete Paare mit allen Kindern',paare)
    u0=[U for U in sp if 7 not in U]
    gut0=[U for U in gut if 7 not in U]
    klasse=(len(u0),len(gut0),sum(bool(U&kinder)for U in gut0),
            sum(kinder<=A|B for A,B in combinations_with_replacement(gut0,2)))
    assert klasse==((440,61,14,763) if n==25 else (468,89,42,1351))
    print('Ohne 7 und Ausgänge in der Endvergangenheit',*klasse)
    if n==26:
        # I1.14, zweites hälftiges System Y. Der Zeitwert ist dort separat bewiesen.
        def ideal(*parents):
            return frozenset(parents).union(*(past[i]for i in parents))
        A=ideal(13,23,24);B=ideal(13,15,17,20)
        assert A in gut and [sp[B][i] for i in REIN]==[0,0,1]
        diff=grenzfall()
        assert Q('0.0001118233577602')<diff.l<=diff.h<Q('0.0001118233577603')
        dA=(S+W7*sum(C7.values()))*diff
        assert Q('234.5105884310')<dA.l<=dA.h<Q('234.5105884311')
        print('Grenzfall Y | Fehler Uhr × 1e16',diff.ints(10**16),
              'Fehler A7 × 1e10',((S+W7*sum(C7.values()))*diff).ints(10**10))
    return paare

def fall(row):
    m,s,D,a,W,start,t,w,k=row
    e,g,_,_=regel(s)
    tp={i:t[i] for i in P}
    wp={i:w[i] for i in P}
    T,A,b,r,z=anforderung(tp,wp,s,start[2],W)
    def nach(i):return sum(c*w[j]*(t[j]-t[i]) for (k,j),c in g.items() if k==i and c)
    def ein(j):return w[j]*sum(c*(t[j]-t[i]) for (i,k),c in g.items() if k==j and c)
    assert sum(1 for i in P if i in (7,21,23,24))==0
    assert abs(ein(6)-nach(6))<Q('1e-87')
    assert ein(6)==w[6]*(9*t[2]-16-t[3])
    return T,A,abs(T-t[7]),abs(A-nach(7)),b,r,z,ein(6)
if __name__=='__main__':
    for s in (-1,1):struktur(s)
    datenliste=[fall(row) for row in kandidaten()]
    assert len(datenliste)==216
    dt,da=[max(x[i] for x in datenliste)for i in (2,3)]
    assert dt<Q('3.3e-92') and da<Q('6.8e-86')
    print('PASS | 216 Fälle, maximale Abweichung Uhr < 3.3e-92, A7 < 6.8e-86.')
