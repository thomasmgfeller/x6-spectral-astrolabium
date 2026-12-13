"""Ordnungsbasierte Längen-, Radius- und Richtungsgrenzen mit rationalen Intervallen."""
from fractions import Fraction as F
from itertools import combinations
from math import isqrt


def weggrenzen(t, rel):
    """Kanten- und kürzeste Wegobergrenzen, unabhängig von den Ortskoordinaten."""
    n=len(t)
    D=[[F(0) if i==j else None for j in range(n)] for i in range(n)]
    for i,j in rel:
        assert t[i].h<t[j].l
        D[i][j]=D[j][i]=t[j].h-t[i].l
    for k in range(n):
        for i in range(n):
            for j in range(n):
                if D[i][k] is None or D[k][j] is None:
                    continue
                d=D[i][k]+D[k][j]
                if D[i][j] is None or d<D[i][j]:
                    D[i][j]=d
    assert all(d is not None for row in D for d in row)
    assert all(D[i][j]<=D[i][k]+D[k][j] for i in range(n) for j in range(n) for k in range(n))
    return D


def untergrenze(t, c, rel, positiv):
    a,b=21,10
    assert {a,b}<=set(positiv) and not {(a,b),(b,a)}&rel and t[b].l>t[a].h
    return (t[b].l-t[a].h+c[a].l+c[b].l)/2


def ereignisschwerpunkt(D,w,c,ids,b=15):
    return sum(w[i].h*D[b][i] for i in ids)/sum(w[i].l for i in ids)+c[b].h


def winkel(D, c, L, nullmarken):
    values={}
    for a,b in combinations(nullmarken,2):
        ra=L-c[a].h
        rb=L-c[b].h
        assert min(ra,rb)>0
        # d²=(ra-rb)² + 4 ra rb sin²(theta/2) für die tatsächlichen Abstände.
        upper=D[a][b]**2/(4*ra*rb)
        assert upper<F(3,20)
        if (a,b)==(17,20):
            assert upper<F(1,7000)
        values[f'{a}-{b}']={'Weg_oben':str(D[a][b]),'sin2_Halbwinkel_oben':str(upper)}
    return values


def round_up_sqrt(frac):
    scale=10**12
    return F(isqrt(int(frac*scale**2))+1,scale)
