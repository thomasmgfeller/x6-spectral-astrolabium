# SPDX-License-Identifier: Apache-2.0
"""Exakte Punkttests am ursprünglichen Gleichungssystem. Keine differenzierte Zeile 20."""
from decimal import Decimal,localcontext
from fractions import Fraction as Q
from math import lcm

RADIUS=Q('1e-50')
RASTER=10**68

def inverse(G,L):
    # Näherung durch Gauss-Jordan. Sämtliche hier entstehenden
    # Rundungseffekte werden später durch ganzzahlige Prüfung eingeschlossen.
    with localcontext() as ctx:
        ctx.prec=90
        n=len(G)
        A=[[Decimal(v) for v in row]+[Decimal(L if i==j else 0) for j in range(n)]
           for i,row in enumerate(G)]
        for k in range(n):
            i=max(range(k,n),key=lambda i:abs(A[i][k]))
            A[k],A[i]=A[i],A[k]
            m=A[k][k]
            assert m
            A[k][k:]=[x/m for x in A[k][k:]]
            for j in range(n):
                if j==k or not A[j][k]:continue
                m=A[j][k]
                for p in range(k,2*n):
                    if A[k][p]:A[j][p]-=m*A[k][p]
        return [[int(x*RASTER) for x in row[n:]] for row in A]

def zertifiziere(t,w,soll,c,f,fest):
    """Originalvariablen, einschliesslich t8,t9,t10, und ein mittleres Ende."""
    e=max(t)
    assert set(t)==set(w)==set(range(e+1))
    assert all(t[j]-t[i]>2*RADIUS for i,j in c)
    assert all(RADIUS<w[j]<1-RADIUS for j in w if j not in fest)
    assert all(w[j]==q for j,q in fest.items())
    jorte=[i for i in range(e) if i not in (8,9,10)]
    # Positive Schlüssel für Uhren, negative Schlüssel für freie Gewichte.
    keys=[i for i in range(e+1) if i not in (0,1,2,15,17,20,22)]
    keys.extend(-i for i in range(e+1) if i not in fest)
    n=len(keys)
    assert len(f)+len(jorte)==n
    grad={i:dict.fromkeys(keys,Q()) for i in [*jorte,*(-j for j in f)]}
    rest={i:-soll.get(i,Q()) for i in jorte}
    rest.update({-j:Q(19) for j in f})
    h=dict.fromkeys(rest,Q())
    for i in (3,7):grad[i][i]-=2**21
    def add(i,k,v):
        if k in grad[i]:grad[i][k]+=v
    for (i,j),a in c.items():
        if not a:continue
        x=t[j]-t[i]
        if j in f:
            rest[-j]+=a*x*x
            add(-j,j,2*a*x)
            add(-j,i,-2*a*x)
            h[-j]+=8*abs(a)
        for l,coef in ((i,a),(j,-a)):
            if l not in jorte:continue
            rest[l]+=coef*w[j]*x
            add(l,j,coef*w[j])
            add(l,i,-coef*w[j])
            add(l,-j,coef*x)
            h[l]+=4*abs(coef)
    # Exakte Normen mit gemeinsamer ganzzahliger Skalierung.
    L=lcm(*(v.denominator for row in grad.values() for v in row.values()))
    G=[[v.numerator*(L//v.denominator) for v in row.values()] for row in grad.values()]
    M=inverse(G,L)
    mn=Q(max(sum(map(abs,row)) for row in M),RASTER)
    cols=[[(i,v) for i,v in enumerate(col) if v] for col in zip(*G)]
    z=L*RASTER
    err=Q(max(sum(abs((z if i==j else 0)-sum(row[k]*v for k,v in col))
                  for j,col in enumerate(cols)) for i,row in enumerate(M)),z)
    residual=max(map(abs,rest.values()))
    q=err+RADIUS*mn*max(h.values())
    beta=mn*residual
    assert q<1 and beta+RADIUS*q<RADIUS
    return residual,mn,err,q,beta
