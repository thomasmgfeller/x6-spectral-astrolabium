# SPDX-License-Identifier: Apache-2.0
"""Exakte lokale Rangprüfung im offenen Modell A von Autonomie 5.

    python3 -IBS kontrolle.py X6_Anfangsreaktionen

Liest nur Modell.json und Anker.json. Keine Programme der Studie werden
importiert oder ausgeführt. Die rationalen Schritte stehen in Beweis.md.
"""
from fractions import Fraction as Q
from hashlib import sha256
from math import lcm, gcd
from pathlib import Path
import argparse
import json

if not __debug__:
    raise RuntimeError("Ohne -O oder -OO ausführen.")

MODELL='785552f24efe425bea60fc159e3a3c70e9a8b6fb46916f0ce32041d465006ea3'
ANKER='bec2da9e0891626054a3523413a81bf237e58593c834186ef2f3ce7f51d492a6'
K = 2**21
Z = (15, 17, 20, 22)
P = dict(zip(Z, (Q(0), -Q(1, 10**14), Q(1, 10**14), Q(0)), strict=True))
W7 = Q(786361718748578919257229775609, 2*10**32)


def quelle(p):
    def dokument(name, hashwert):
        data=(Path(p)/name).read_bytes()
        assert sha256(data).hexdigest()==hashwert
        return json.loads(data)
    modell,tau=dokument('Modell.json',MODELL)
    alt=dokument('Anker.json',ANKER)
    assert [d['N'] for d in alt]==[25,26]
    ziel = dict(zip(Z, map(Q, tau['H']['32']), strict=True))
    assert list(ziel.values()) == [Q(196609,65536), Q(39,8), Q(39,8),
                                     Q(3103509814784168160466873, 604462909807314587353088)]
    return modell, ziel, alt


def ordnung(n, roh):
    E = set(map(tuple, roh))
    assert len(roh) == len(E) == {25: 190, 26: 205}[n]
    assert all(0 <= i < n and 0 <= j < n and i != j for i, j in E)
    assert all((i,k) in E for i,j in E for h,k in E if h == j)
    zusatz = {e: -Q(1,10**11) for e in [(15,16), (16,18), (17,18), (18,7)]}
    zusatz.update({(22,7): -Q(89,8), (22,21): Q(19969,256)})
    assert zusatz.keys() <= E
    c = {}
    for i,j in sorted(E):
        r = sum((i,k) in E and (k,j) in E for k in range(n))
        c[i,j] = Q((1,-9,16,-8,0)[min(4,r)]) + zusatz.get((i,j), 0)
    return c


# Polynome über Q. Konstante (), freie Koordinaten (j,), Produkte (j,k).
def add(*args):
    result = {}
    for poly in args:
        for key, value in poly.items():
            result[key] = result.get(key, 0) + value
    return {k:v for k,v in result.items() if v}


def skalar(a, poly):
    return {k:a*v for k,v in poly.items() if a*v}


def mal(a,b):
    def terme():
        for m,v in a.items():
            for k,w in b.items():
                assert len(m)+len(k) <= 2
                yield {tuple(sorted(m+k)): v*w}
    return add(*terme())


def system(d, modell, ziel, anker=False):
    n = d['N']
    T = n-1
    c = ordnung(n, modell[str(n)]['E'])
    inputs = tuple(map(Q, d['J']))
    assert len(inputs) == 3
    fest = {0: Q(0), 1: Q(1), 2: 2+Q(32,K)}
    fest.update({j:ziel[j]+(P[j]+sum(P.values()))/K for j in Z})
    fest.update({n+i:Q(1,8) for i in range(4)})
    fest[n+7], fest[n+T] = W7, Q(1,2**20)
    fest.update({n+i:Q(0) for i in Z})
    assert all(Q(modell[str(n)]['fixed'][str(n+i)]) == fest[n+i]
               for i in (0,1,2,3,7,*Z))
    X = sorted(set(range(2*n)) - fest.keys())
    assert d['variables'] == X and all(type(v) is int for v in d['center72'])
    center = {i:Q(v,10**72) for i,v in zip(X,d['center72'],strict=True)}
    x = {**center, **fest}
    def coord(j):
        return {():x[j], (j,):Q(1)} if j in center else {():x[j]}
    t = [coord(i) for i in range(n)]
    w = [coord(n+i) for i in range(n)]
    F0 = [4,5,6,11,12,13,14,16,18,19,21,*range(23,T)]
    J0 = sorted(set(range(n)) - {8,9,10,T})
    # Unabhängige Aufstellung als ausgehende Summe minus w_i G_i.
    delta = {e:add(t[e[1]], skalar(-1, t[e[0]])) for e in c}
    G = [add(*(skalar(a,delta[h,j]) for (h,j),a in c.items() if j == i))
         for i in range(n)]
    F = {i:add({():Q(19)}, *(skalar(a,mal(delta[h,j],delta[h,j]))
             for (h,j),a in c.items() if j == i)) for i in F0}
    # Im offenen Ausgang kommt t8,t9,t10 nur als Ziel vor. Ersetze
    # dort w_j*(t_j-t_j^c) durch eine eigene Variable am Index j.
    aus = (8,9,10,T)
    assert all(j in aus for (i,j),a in c.items() if a and i in aus)
    def fluss(i,j):
        if j in (8,9,10):
            return add({(j,):Q(1)},mal(w[j],add({():x[j]},skalar(-1,t[i]))))
        return mal(w[j],delta[i,j])
    assert not set(F0 + J0).intersection(aus)
    assert all(i not in aus for (i,j),a in c.items() if a and j in F0)
    J = {i:add(skalar(-1,mal(w[i],G[i])), *(skalar(a,fluss(h,j))
             for (h,j),a in c.items() if h == i and a)) for i in J0}
    # Bei W=2048 verschwindet der Offset in Zeile 3.
    soll = {i:{():v} for i,v in P.items()}
    for i,v in ((3,Q(19,6)),(7,Q(7))):
        soll[i] = skalar(K,add(t[i],{():-v}))
    rows = [add(J[i],skalar(-1,soll.get(i,{}))) for i in J0 if i>=3]+list(F.values())
    assert len(rows) == len(X)-3 == 2*n-20
    vergangenheit={i for i,j in c if j==21}
    assert vergangenheit=={0,1,2,15,16,17,19,20,22}
    assert {j for j in vergangenheit if j in X}=={16,19}
    assert {j for j in vergangenheit if n+j in X}=={16,19}
    assert (19,16) not in c
    if anker:
        rows.extend(add(J[i],{():-inputs[i]}) for i in (0,1,2))
    else:
        rows.extend(({(n+16,):Q(1)},{(n+19,):Q(1)},add(J[0],{():-inputs[0]})))
    return X, x, c, G, rows, inputs


def diagonalisieren(rows,X):
    """M*[b' B' H'] = [b B H]. Nur Ganzzahlen und exakte Divisionen."""
    l=len(rows)
    assert len(X)==l
    quad=sorted({m for row in rows for m in row if len(m)==2})
    monome=[(v,) for v in X]+[()]+quad
    def norm(e):
        g=gcd(*e)
        assert g
        return [v//g for v in e] if g>1 else e
    A=[]
    for k,row in enumerate(rows):
        assert row.keys()<=set(monome)
        d=lcm(*(v.denominator for v in row.values()))
        # Die letzten Spalten geben den Einfluss der drei neuen Sollwerte an.
        links=[int(row.get(m,0)*d) for m in monome]
        rechts=[-d*int(k==l-3+i) for i in range(3)]
        A.append(norm(links+rechts))
    orig=A[:]
    # Auf Diagonalform bringen. Jeder Schritt steht für eine invertierbare
    # ganzzahlige Zeilenoperation über Q. Nullspalten würden zum Abbruch führen.
    for i in range(l):
        wahl=[j for j in range(i,l) if A[j][i]]
        assert wahl
        k=min(wahl,key=lambda j:abs(A[j][i]))
        A[i],A[k]=A[k],A[i]
        for j in range(l):
            if i==j or not A[j][i]:
                continue
            g=gcd(A[i][i],A[j][i])
            s,t=A[i][i]//g,A[j][i]//g
            A[j]=norm([s*u-t*v for u,v in zip(A[j],A[i],strict=True)])
    for i,row in enumerate(A):
        assert row[i] and all(u==0 for j,u in enumerate(row[:l]) if j!=i)
    d=lcm(*(row[i] for i,row in enumerate(A)))
    H=[[v*(d//row[i]) for v in row[l:]] for i,row in enumerate(A)]
    # Exakte Kontrolle der Rückmultiplikation an allen Koeffizienten.
    cols=list(zip(*H,strict=True))
    for row in orig:
        sparse=[(j,v) for j,v in enumerate(row[:l]) if v]
        assert all(sum(col[j]*v for j,v in sparse)==d*src
                   for col,src in zip(cols,row[l:],strict=True))
    return d,H,[(X.index(i),X.index(j)) for i,j in quad]


def bounds(n,X,x,c,R):
    """R sind Abweichungsradien der freien Koordinaten einschliesslich Produkte."""
    width=dict.fromkeys(x,Q(0))
    width.update(dict(zip(X,R,strict=True)))
    assert all(x[j+n]==0 and width[j+n]==0 for j in Z)
    margin=min(min(x[n+j],1-x[n+j])-width[n+j] for j in range(n) if j not in Z)
    assert margin>0
    for j in (8,9,10):
        width[j] /= x[n+j]-width[n+j]
    gap=min(x[j]-x[i]-width[j]-width[i] for i,j in c)
    assert gap>0
    return gap,margin,width


def pruefe(d,modell,ziel):
    n=d['N']
    # Zunächst vollständige Reaktionen aus Anker.json erzwingen.
    X,x,c,G,rows,inputs=system(d,modell,ziel,True)
    den,U,ij=diagonalisieren(rows,X)
    r=Q('1e-60')
    e=Q(max(abs(row[0]) for row in U),den)
    h=Q(max(sum(map(abs,row[1:-3])) for row in U),den)
    assert e<Q('5e-73') and h<Q('6e9')
    for radius in (r,Q('1e-28')):
        assert 2*h*radius<1 and e+h*radius*radius<radius
    gap,wt,width=bounds(n,X,x,c,[r]*len(X))
    assert gap>Q('.09') and wt>Q('9e-8') and max(width.values())<Q('1e-28')
    # Nun die lokalen Ausgabekoordinaten (w16,w19,J0) gleichzeitig variieren.
    V,v,edges,_,rows,inp=system(d,modell,ziel)
    assert (V,v,edges,inp)==(X,x,c,inputs)
    den,U,ij=diagonalisieren(rows,X)
    S=[Q('2e-11')+r,Q('2e-11')+r,Q('0.02')]
    # R_j ist eine obere rationale Näherung für 11/10 des über die letzten
    # drei Spalten abgeschätzten linearen Beitrags, einschliesslich Residuum.
    scale=10**54
    a=[(abs(row[0])+sum(abs(u)*s for u,s in zip(row[-3:],S,strict=True)))/den for row in U]
    R=[(11*v*scale//10)+3 for v in a]
    assert all(h>r*scale for h in R)
    # Skaliertes System in z_j/R_j. Die quadratischen Monome haben
    # Maximumsnorm <=1 und Lipschitzkonstante <=2 auf dem Einheitswürfel.
    prod=[R[i]*R[j] for i,j in ij]
    b=[Q(sum(abs(u)*w for u,w in zip(row[1:-3],prod,strict=True)),den*scale*scale)
       for row in U]
    q=max(2*v*scale/h for v,h in zip(b,R,strict=True))
    selbst=max((s+v)*scale/h for s,v,h in zip(a,b,R,strict=True))
    assert q<Q("0.05442") and selbst<Q("0.93631")
    radii=[Q(h,scale) for h in R]
    gap,wt,width=bounds(n,X,x,c,radii)
    assert gap>Q('.09') and wt>Q('9e-8')
    # G_i ist affin in den ursprünglichen Zeiten. Auf den gewählten
    # Zeilen sind keine transformierten Ausgangszeiten beteiligt.
    for i,sg in ((16,-1),(19,-1),(21,-1 if n==25 else 1)):
        g=G[i]
        assert all(len(k)<=1 and not set(k).intersection((8,9,10)) for k in g)
        assert sg*g[()]>sum(abs(a)*width[k[0]] for k,a in g.items() if k)
    return len(X),q,selbst,gap,wt


def aufrunden(v):
    return -(-v*10**9//1)


def abrunden(v):
    return v*10**9//1


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('ordner',type=Path)
    args=cli.parse_args()
    modell,ziel,data=quelle(args.ordner)
    for d in data:
        l,q,s,gap,wt=pruefe(d,modell,ziel)
        print('PASS | N',d['N'],'| Rang E',l-3,'| Rang (E,w16,w19,J0)',l)
        print('In 10^-9 | q und Bildradius nach oben, Zeit- und Gewichtsabstand nach unten')
        print(aufrunden(q),aufrunden(s),abrunden(gap),abrunden(wt))
    print('PASS | Je Anker gleichzeitig freie Radien w16 und w19 je 2*10^-11, J0 1/50.')
