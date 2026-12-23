# SPDX-License-Identifier: Apache-2.0
"""I1.17. Ein variabler Geschwisteranteil bei festem Stamm und sechs Enden."""
import sys
from pathlib import Path
from itertools import combinations
if not __debug__:raise SystemExit('Ohne -O starten.')
R=Path(__file__).resolve().parent
sys.path.insert(0,str(R/'ref'))
from sechs import (Q,N,H,HALB,INFO,RHO,OFFEN,Z,JIDS,FIDS,Poly,sym,sub,lo,hi,
                    daten,ordnung,referenz,direkt,beweis,differenzen,eingang,grenzen)
from gegenprobe import pruefe_felder
TYP=((),(11,),(13,),(11,13),(12,),(12,13),(14,))
RICHTUNG=(-1,5,1,-5,-4,4,0)
def grundlage():
    _,z,G,x,b,_=referenz()
    K,P,sp,alt=daten(N)
    erweiterungen=[frozenset((*e,23,24)).union(*(P[i] for i in (*e,23,24))) for e in TYP]
    assert set(erweiterungen)=={u for u in sp if K<=u and 7 not in u and 18 not in u}
    E={(i,j) for i,j in G if j<25}
    for j,u in enumerate(erweiterungen[:6],25):
        E.update((i,j) for i in u)
    t=z[:25]+[z[25]]*6;w=z[N:-1]+[Poly(9*H/40)]*4+[Poly(H/20)]*2
    h,c=direkt(E,t,w)
    assert len(h)==35 and set(c)==E
    L,r,m,q=beweis(h,x,35)
    t,w=([sub(p,L)for p in u]for u in (t,w))
    d=[w[j] if j in OFFEN else Poly(1) for j in range(31)]
    pruefe_felder(c,t,w,d,b,r)
    assert m<Q('1.53e-21') and q<Q('3.06e-21')
    assert all(t[j]==t[25] for j in range(26,31))
    assert sum(w[25:])==Poly(H)
    assert all(eingang(c,j)=={0:-8,1:16,2:-9,3:1}for j in (4,5,6))
    B=16-9*t[2]+t[3]
    assert Q('1.1665')<lo(B,r)<=hi(B,r)<Q('1.1666')
    assert all(c.get((4,j),0)==c.get((5,j),0) for j in range(31))
    # Für den Identitätstest dürfen die durch F erzwungenen gleichen Uhren eingesetzt werden.
    t[5]=t[6]=t[4]
    for j in range(25,31):
        assert all(c.get((i,j),0)==sp[erweiterungen[j-25]][i] for i in JIDS)
    before=direkt(E,t,w)[0]
    D=Q('1.25e-6')*sym(-1)
    tr=t[:]
    wr=w[:]
    for i,fac in zip((4,5,6),(1,1,-2)):
        wr[i]+=D*fac
    for j,k in enumerate(RICHTUNG[:6],25):
        tr[j]+=D*B*k/(64*w[j][()])
    assert sum(wr[4:7])==sum(w[4:7])
    assert sum(wr[j]*tr[j]for j in range(25,31))==H*t[25]
    assert direkt(E,tr,wr)[0]==before
    assert min(lo(tr[j]-tr[i],r) for i,j in c if j>=25)>Q('.04')
    assert all(Q('.03')<lo(wr[i],r)<=hi(wr[i],r)<Q('.04')for i in (4,5,6))
    print('Sechs Enden | × 10^18 ab für t3, f, M, w4, w5, w6, T, B, u')
    print(*(grenzen(p,r,18)for p in (t[3],t[4],sum(w[4:7]),*w[4:7],t[25],B,t[23])))
    print('PASS | 35 identische Gleichungen für |delta| <= 1.25e-6, Endabstände > 0.04.')
    return sp,erweiterungen,K

def minimal(sp,U,K):
    # Bei allen Hauptkindern und freier Wahl von 18 ändern sich für unsere Zeilen
    # nur die sieben hier abgebildeten Typen.
    allowed={u for u in sp if K<=u and 7 not in u}
    assert allowed==set(U)|{u|{18} for u in U} and len(allowed)==14
    for u in U:
        assert all(sp[u][i]==sp[u|{18}][i] for i in (4,5,6,11,12,13,14,23,24))
    M=[[Q(sp[u][i])for u in U]for i in (23,11,12,13,14)]
    M.append([Q(2*sp[u][4]+sp[u][6])for u in U])
    assert all(sum(a*b for a,b in zip(row,RICHTUNG))==0 for row in M)
    assert [sum(a*sp[u][i]for u,a in zip(U,RICHTUNG))for i in (4,5,6)]==[-64,-64,128]
    # Die sechs Spalten ohne die erste sind linear unabhängig.
    for i in range(6):
        k=next(j for j in range(i,6)if M[j][i+1])
        M[k],M[i]=M[i],M[k]
        for j in range(i+1,6):
            q=M[j][i+1]/M[i][i+1]
            M[j]=[a-q*b for a,b in zip(M[j],M[i])]
    assert all(M[j][j+1] for j in range(6))
    print('PASS | 14 Ideale, 7 projizierte Typen, Rang 6, Richtung',RICHTUNG)
if __name__=='__main__':minimal(*grundlage())
