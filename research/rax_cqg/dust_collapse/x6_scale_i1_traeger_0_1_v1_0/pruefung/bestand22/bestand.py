# SPDX-License-Identifier: Apache-2.0
"""I1.22 · Variation der Staub- und Quellterme und frühe Kopplungen."""
from fractions import Fraction as Q
from math import prod
from pathlib import Path
import sys

if not __debug__:
    raise SystemExit('Ohne Optimierung starten.')
root = Path(__file__).resolve().parent.parent
R = root/'ref'
if not R.is_dir():
    R = root/'X6_SCALE_I1_21'
sys.path.insert(0, str(R/'ref'/'ref'/'lokal19'))
from lokal import S, TAU, Z, Poly, sym, schalte, system, quelle

K = 2*S
B = 2+Q(32,S)
AUS = (8,9,10)
assert K == 2**22 and set(Z) == set(TAU) == {15,17,20,22}


class P(dict):
    """Beliebiger Grad für die Wirkung vor der Variation. Koeffizienten in Q."""
    def __init__(self, x=0):
        super().__init__(x if isinstance(x,dict) else ({(): Q(x)} if x else {}))

    def __add__(self, other):
        d = P(self)
        for k,v in P(other).items():
            d[k] = d.get(k,0)+v
            if not d[k]:
                del d[k]
        return d

    __radd__ = __add__

    def __neg__(self):
        return P({k:-v for k,v in self.items()})

    def __sub__(self, x):
        return self + (-x)

    def __rsub__(self, x):
        return -self + x

    def __mul__(self, other):
        d = P()
        for k,a in self.items():
            for l,b in P(other).items():
                m = tuple(sorted(k+l))
                d[m] = d.get(m,0) + a*b
        return P({k:v for k,v in d.items() if v})

    __rmul__ = __mul__

    def d(self, i):
        return P({k[:k.index(i)]+k[k.index(i)+1:]:k.count(i)*v
                  for k,v in self.items() if i in k})

    def setze(self, x):
        return sum((prod((x.get(i,var(i)) for i in k), start=P(v))
                    for k,v in self.items()), P())


def var(i):
    return P({(i,):Q(1)})


def quadrat(x):
    return x*x


def quellterm(t, pi):
    return (-sum(pi[j]*(t[j]-TAU[j]) for j in Z)
            +Q(1,2*K)*(sum(quadrat(pi[j]) for j in Z)+quadrat(sum(pi.values()))))


def quellen():
    t = {i:var(i) for i in Z}
    pi = {i:var(200+i) for i in Z}
    q = quellterm(t,pi)
    u = {i:t[i]-TAU[i] for i in Z}
    h = sum(u.values())
    for i in Z:
        assert q.d(i) == -pi[i]
        assert q.d(200+i) == -u[i]+Q(1,K)*(pi[i]+sum(pi.values()))
    ersatz = {200+i: K*(u[i]-Q(1,5)*h) for i in Z}
    assert all(not q.d(200+i).setze(ersatz) for i in Z)
    assert q.setze(ersatz) == -Q(K,2)*(sum(quadrat(v) for v in u.values())-Q(1,5)*h*h)
    a,d = var(300),var(301)
    p = {15:P(),17:Q(1,2)*(a-d),20:Q(1,2)*(a+d),22:-a}
    assert not sum(p.values())
    tq = {i:TAU[i]+Q(1,K)*p[i] for i in Z}
    assert quellterm(tq,p) == -Q(1,4*K)*(3*a*a+d*d)
    print('PASS Quellen | 4 Hilfsimpulse, Eliminierung, Wert auf der Präparation')


def zweig(s):
    D,a,zz = sym(-1),sym(-2),-3+sym(35+s)
    M = list(schalte('L',Q(1941),s,0)[:3])
    assert M[:2] == [Q('-.187'),Q('3.465')] and M[1]+Q(1,8) == Q('3.590')
    M[2] += (Q('.00635995')+s*Q('.00004045'))*(D-1941)
    e,c,f,t,w,eq,_,_ = system(s,M,D,a,Q(2049),zz)
    assert e == (24 if s<0 else 25)
    J = [i for i in range(e) if i not in AUS]
    assert tuple(f) == (4,5,6,11,12,13,14,16,18,19,21,*range(23,e))
    assert [t[i] for i in range(4)] == [Poly(),Poly(1),Poly(B),Q(19,6)+zz/S]
    assert all(w[i] == Poly(Q(1,8)) for i in range(4))
    assert all(w[i] == Poly() for i in Z)
    assert {(i,j):v for (i,j),v in c.items() if j<=3} == {
        (0,1):1,(0,2):-9,(0,3):16,(1,2):1,(1,3):-9,(2,3):1}
    # Zunächst alle Uhren, Gewichte und Hilfsimpulse unabhängig halten.
    T = {i:var(i) for i in t}
    W = {i:var(100+i) for i in t}
    pi = {i:var(200+i) for i in Z}
    spalten = {j:-Q(1,2)*W[j]*(19+sum(v*quadrat(T[j]-T[i])
                for (i,k),v in c.items() if k==j)) for j in t}
    staub = sum(spalten.values())
    I = (staub+quellterm(T,pi)-Q(S,2)*(quadrat(T[3]-Q(19,6))+quadrat(T[7]-7))
         +(var(300)-2048)*T[3])
    assert I.d(300) == T[3]
    for i in t:
        assert staub.d(i) == (sum(v*W[j]*(T[j]-T[k]) for (k,j),v in c.items() if k==i)
                               -sum(v*W[j]*(T[j]-T[k]) for (k,j),v in c.items() if j==i))
        assert -2*I.d(100+i) == 19+sum(v*quadrat(T[i]-T[k])
                                         for (k,j),v in c.items() if j==i) + P()
    p = {i:quelle(i,D,a) for i in Z}
    x = {**t, **{100+i:v for i,v in w.items()}, **{200+i:v for i,v in p.items()}, 300:Q(2049)}

    def ein(p):
        # Erst jetzt X_j = w_j t_j bei den drei offenen Ausgängen einsetzen.
        out = Poly()
        for key,v in p.items():
            k = list(key)
            for i in AUS:
                if i in k:
                    k.remove(100+i)
            out += prod((x[i] for i in k), start=Poly(v))
        return out

    assert all(not ein(I.d(200+i)) for i in Z)
    reihen = [-2*ein(I.d(100+i)) for i in f]
    reihen += [ein(I.d(i))-(M[i] if i<3 else 0) for i in J]
    assert reihen == eq[:-1] and eq[-1] == t[e+1]+t[e+2]-16
    v = {0:0,1:1,2:B,100:Q(1,8),101:Q(1,8),102:Q(1,8)}
    u = spalten[1]
    assert u.setze(v) == P(-Q(5,4))
    assert [u.d(i).setze(v) for i in (0,1,100,101)] == [P(Q(1,8)),P(-Q(1,8)),P(),P(-10)]
    assert u.d(0).d(1).setze(v) == P(Q(1,8))
    assert u.d(0).d(1).d(101) == P(1)
    assert spalten[0].setze(v) == P(-Q(19,16))
    assert (spalten[0]+u).d(1).setze(v) == P(-Q(1,8))
    assert sum(spalten[j] for j in range(3)) == -Q(1,2)*(
        19*W[0]+W[1]*(19+quadrat(T[1]-T[0]))
        +W[2]*(19-9*quadrat(T[2]-T[0])+quadrat(T[2]-T[1])))
    print('PASS', 'N25' if s<0 else 'N26', '| Ableitungen an allen',e+3,'Orten |',
          len(f),'F-Zeilen,',len(J),'J-Zeilen | Eingang 01')


def det(M):
    if not M:
        return P(1)
    return sum(((-1)**k*v*det([r[:k]+r[k+1:] for r in M[1:]])
                for k,v in enumerate(M[0]) if v), P())


def frueh():
    # Unbekannte c-Änderungen geteilt durch 8. Je Stellung sind die drei
    # ersten Knotenzeilen unabhängig, die vierte folgt durch Summation.
    l,r = var(30),var(31)
    rows = [[],[],[]]
    for i,z in enumerate((l,r)):
        t = (0,1,B,z)
        paare = [(0,1),(0,2),(0,3),(1,2),(1,3),(2,3) if not i else None,
                 (2,3) if i else None]
        for k in range(3):
            rows[k].append([((k==ij[0])-(k==ij[1]))*(t[ij[1]]-t[ij[0]])
                            if ij else 0 for ij in paare])
    M = sum(rows,[])
    x = (1,-1/B,0,1/(B-1),0,0,0)
    assert all(not sum(a*b for a,b in zip(row,x,strict=True)) for row in M)
    assert det([r[1:] for r in M]) == B*(B-1)*quadrat(l-r)*(l-B)*(r-B)
    # Strikte Grenzen aus I1.20 Feste_Uhren.md.
    assert Q(19,6)-Q('2.917')/S > B
    assert (Q('.2069')-Q('.1414'))/(S+1) > Q('3.12e-8')
    T = [var(k) for k in range(3)]
    W = [var(100+k) for k in range(3)]
    h = -4*sum(x[k]*W[j]*quadrat(T[j]-T[i])
               for k,(i,j) in enumerate(((0,1),(0,2),(0,3),(1,2))) if x[k])
    g = h.setze({100+i:Q(1,8) for i in range(3)})
    assert g == -1/(2*B*(B-1))*quadrat(B*(T[1]-T[0])-(T[2]-T[0]))
    punkt = {0:0,1:1,2:B}
    assert not g.setze(punkt) and all(not g.d(i).setze(punkt) for i in range(3))
    assert [h.d(100+i).setze(punkt) for i in range(3)] == [P(),P(-4),P(4)]
    assert g.d(1).d(1) == P(-B/(B-1)) and g.d(0).d(1) == P(1)
    print('PASS frühe Kopplungen | Rang 6 von 7 | eine Dreiecksrichtung | Zusatztest Rang 7')


if __name__ == '__main__':
    quellen()
    for s in (-1,1):
        zweig(s)
    frueh()
