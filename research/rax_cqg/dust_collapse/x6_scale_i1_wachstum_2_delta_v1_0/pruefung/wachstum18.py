# SPDX-License-Identifier: Apache-2.0
"""I1.18. Frühe Übertragung und ein konstruktives Beispiel mit offenen Enden."""
from fractions import Fraction as Q
from pathlib import Path
from functools import lru_cache
import sys

if not __debug__:raise SystemExit('Ohne -O ausführen.')
HOME=Path(__file__).resolve().parent
SW=HOME.joinpath(*(['ref']*15))
sys.path[:0]=[str(HOME),str(SW),str(SW/'old'/'i13'),str(HOME/'ref'/'ref'/'ref')]
from schalter import schalte,GRENZEN
from intervalle import I,iv
from auswahl import TAU,EXTRA,W7,H,S,K,quellen,ELTERN

from start18 import abzweig,erzeuge

# Feste Zeugenarchitektur, durch Suche gefunden. Zahlen sind Stammrollen.
# 4 und 5 bezeichnen die beiden P, 6 die Einzelrolle E.
GRUPPEN=((15,), (3,15,20), (4,5,17,20), (4,5,15), (4,5,6),
         (4,5,6,20), (4,5,16), (2,22), (6,11), (11,13,17),
         (11,13,17,19), (4,5,18), (11,13,18,19), (11,13,18,19,22),
         (12,17), (12,13,15), (14,15,17))
ZEILEN=(0,1,2,3,4,6,11,12,13,14,15,16,17,18,19,20,22)
ANZAHL=len(GRUPPEN)+1
h=H/ANZAHL

def gerundet(v):
    return iv(v).raster(10**48)

def invers(C):
    n=len(C)
    A=[[Q(x) for x in row]+[Q(i==j) for j in range(n)] for i,row in enumerate(C)]
    det=Q(1)
    for k in range(n):
        r=next(i for i in range(k,n) if A[i][k])
        if k!=r:A[k],A[r]=A[r],A[k];det=-det
        q=A[k][k]
        det*=q
        A[k]=[x/q for x in A[k]]
        for i in range(n):
            if i!=k and A[i][k]:
                A[i]=[a-A[i][k]*b for a,b in zip(A[i],A[k])]
    B=[row[n:] for row in A]
    assert all(sum(C[i][k]*B[k][j] for k in range(n))==(i==j) for i in range(n) for j in range(n))
    return B,det

@lru_cache(None)
def struktur(s):
    assert s in (-1,1)
    kinder=tuple(range(23,23+(3+s)//2))
    e=max(kinder)+1
    eltern={**ELTERN,**{j:(4,5,6,21) for j in kinder},e:kinder}
    eltern.update({j:g for j,g in enumerate(GRUPPEN,e+1)})
    @lru_cache(None)
    def vor(j):return frozenset(eltern[j]).union(*(vor(i) for i in eltern[j]))
    P={j:vor(j) for j in eltern}
    assert set(P)==set(range(e+ANZAHL))
    for j,u in P.items():
        assert j not in u and u-set().union(*(P[i] for i in u))==set(eltern[j]),j
        if j>=e:
            assert 2 in u and u.isdisjoint([7,8,9,10]) and max(u)<e
            if j>e:assert 21 not in u and u.isdisjoint(kinder)
    C={(i,j):Q((1,-9,16,-8,0)[min(4,sum(i in P[k] for k in u))])+EXTRA.get((i,j),0)
       for j,u in P.items() for i in u}
    assert all(C.get((4,j),0)==C.get((5,j),0) for j in P)
    assert all(C.get((i,4),0)==C.get((i,5),0)==C.get((i,6),0) for i in P)
    assert all(C[j,e]==1 for j in kinder) and C[21,e]==(-9 if s<0 else 16)
    assert {j for i,j in C if i==7}=={8,9,10}
    T=tuple(range(e+1,e+ANZAHL))
    L=[[C.get((i,j),0) for j in T] for i in ZEILEN]
    B,det=invers(L)
    return P,C,kinder,e,T,B,det

def ablauf(s,D,a,W,j,diff=None):
    z,M,r,x,y=abzweig(j[2],j[3])
    if diff is not None: # Getrennter Belastungstest. Keine Anpassung während des Laufs.
        r=diff
        x,y=(M+r)/3,(M-2*r)/3
    P,C,kinder,e,T,B,det=struktur(s)
    p=quellen(a,D/10**6)
    t={0:I(0),1:I(1),2:I(2+Q(32,S)),3:I(z),**{i:I(i) for i in (7,8,9,10)},
       **{i:TAU[i]+iv(p[i])/K for i in TAU}}
    w={i:I(Q(1,8)) for i in range(4)}
    w.update({4:x,5:x,6:y,**{i:I(0) for i in TAU}})
    w.update({i:I(W7) for i in (7,8,10,11,12,13,14,16,18,19,21)})
    def G(k):return sum(C[i,k]*(t[k]-t[i]) for i in P[k])
    F=(4,5,6,11,12,13,14,16,18,19,21,*kinder)
    for k in F:
        A=sum(C[i,k] for i in P[k])
        L=sum(C[i,k]*t[i] for i in P[k])
        R=19+sum(C[i,k]*t[i]*t[i] for i in P[k])
        sign=s if k==21 else 1 if k==11 or k in kinder else -1
        if not A:
            t[k]=gerundet(R/(2*L))
        else:
            root=sign*(L*L-A*R).sqrt()
            t[k]=gerundet(R/(L-root) if (sign*L).h<0 else (L+root)/A)
        assert (sign*G(k)).l>0
    assert all(P[k]==P[23] and all(C[i,k]==C[i,23] for i in P[k]) for k in kinder)
    # J7. Die offene Ausgangskette hat Uhren 8, 9, 10.
    w[9]=gerundet(W7*(49-G(7))/18)
    u=t[23]; v=t[21]; g=G(23); b=C[21,e]
    wc=gerundet((G(21)*W7-b*h*(u-v))/(len(kinder)*(u-v)+b*g))
    w.update({k:wc for k in kinder})
    t[e]=gerundet(u+g*wc/h)
    w.update({k:I(h) for k in (e,*T)})
    soll={0:j[0],1:j[1],2:j[2],3:2048-W,7:I(0),**p}
    # Im ersten Durchgang die drei Beiträge an den vier Vorgängern als
    # Summe auswerten, damit das Intervall für Delta nicht dreimal eingeht.
    # Im zweiten Durchgang die Originalreaktionen einzeln neu berechnen.
    def reaktion(i,ende):
        return sum(c*(M/3 if k in (4,5,6) and ende==e else w[k])*(t[k]-t[i]) for (v,k),c in C.items() if v==i and k<=ende)-w[i]*G(i)
    ziel=[soll.get(i,0)-reaktion(i,e)+h*t[i]*sum(C.get((i,k),0) for k in T) for i in ZEILEN]
    for k,row in zip(T,B,strict=True):
        t[k]=gerundet(sum(c*val for c,val in zip(row,ziel,strict=True))/h)
    # Ab hier nur Kontrollen. Keine Neuberechnung eines Eingabewertes.
    assert set(t)==set(w)==set(P)
    assert all(w[i].l==w[i].h==0 if i in p else 0<w[i].l<=w[i].h<1 for i in w if diff is None or i not in (4,5,6))
    assert sum(w[i].l for i in (e,*T))==H
    assert all(t[k].l>t[i].h for i,k in C),[(i,k,t[i],t[k]) for i,k in C if t[k].l<=t[i].h][:4]
    assert len(ZEILEN)+3+len(kinder)==e-3
    res=[reaktion(i,max(T))-soll.get(i,0) for i in range(e) if i not in (8,9,10)]
    res.extend(19+sum(C[i,k]*(t[k]-t[i])*(t[k]-t[i]) for i in P[k]) for k in F)
    assert len(res)==2*(e+1)-17 and all(a.l<=0<=a.h for a in res)
    return t,w,res

def punkt(s,modus='L',D=1941,a=0,W=2049):
    D=Q(D)
    j=schalte(modus,D,s,0)
    auftrag=erzeuge(modus,D,s)
    t,w,res=ablauf(s,I(D),I(a),I(W),tuple(map(I,j)))
    for v,q in [(t[3],auftrag.z),(w[4],auftrag.paar),(w[5],auftrag.paar),(w[6],auftrag.einzeln)]:
        assert v.l==v.h==q
    return t,w,res

def pruefe():
    for s in (-1,1):
        P,C,kinder,e,T,B,det=struktur(s)
        assert B==struktur(-s)[5]
        for modus,(l,u) in GRENZEN.items():
            j=[I(min(a,b),max(a,b)) for a,b in zip(schalte(modus,l,s,0),schalte(modus,u,s,0))]
            # r=s*delta ist affin. J2 und P15 sind korreliert.
            r=[abzweig(*schalte(modus,d,s,0)[2:4])[2] for d in (l,u)]
            assert Q('0.02978')<min(map(abs,r))<=max(map(abs,r))<Q('0.03027') and all(s*x>0 for x in r)
            t,w,res=ablauf(s,I(l,u),I('-1.5e-9','1.5e-9'),I('2048.99','2049.01'),j,I('-0.125','0.0625'))
            assert det==-7478289408
            assert min(t[k].l for k in T)>149800 and max(t[k].h for k in T)<104563000
            assert 23<t[e].l<=t[e].h<38
            assert sum(t[k].l for k in (e,*T))/ANZAHL>39000
            print(modus,e+1,'| Alle Delta | Enduhren',min(t[k].l for k in T)//1,-(-max(t[k].h for k in T)//1),
                  '| Hauptende',t[e].ints(1000),'x 1e-3 | det',det)
            for D in (l,(l+u)/2,u,Q(1941)):
                t,w,res=punkt(s,modus,D)
                assert max(max(abs(x.l),abs(x.h)) for x in res)<Q('1e-33')
        t,w,res=punkt(s)
        print('L',e+1,'| wP wE tHaupt tMax x 1e-12',*[i.ints(10**12) for i in (w[4],w[6],t[e],max((t[k] for k in T),key=lambda x:x.l))])
    print('PASS | Frühe Wahl, 6 Bereiche, 24 Punktkontrollen, 18 Enden.')
if __name__=='__main__':pruefe()
