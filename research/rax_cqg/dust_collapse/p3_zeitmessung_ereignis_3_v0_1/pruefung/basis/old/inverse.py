# SPDX-License-Identifier: Apache-2.0
"""Nur Stellerwerte aus zwei Anregungen. Keine Daten von 8, 9, 10."""
from modell import *
WPAIR=(2042,2054)
ABS=[0,1,3,5,7]
DEL=[0,1,3,4,7]
@lru_cache(None)
def begin(n):
    q=Model(n)
    x,p=q.solve([105,4],cal=True)
    return q,p,[q.solve(p,w,x)[0] for w in WPAIR]
def identify(n,data,trace=False):
    assert len(data)==8
    q,p,X=begin(n)
    # Gemeinsamer Newton-Schritt mit zwei vollen Zuständen, ohne Kalibrierbedingungen.
    for it in range(24):
        u=[];T=[];R=[];E=[]
        for w,x in zip(WPAIR,X,strict=True):
            g,A,B=q.eq(x,p,w)
            h=q.padded(solve(A,[[a]+b for a,b in zip(g,B)]))
            H=trans(h)
            u.append(H[0]);T.append([row[1:] for row in h])
            R+=trans(list(map(force_der,H[1:])))
            E.extend(a-b for a,b in zip(controls(x),force_der(H[0])))
        dp=[v[0] for v in solve([R[i] for i in ABS],[[E[i]-data[i]] for i in ABS])]
        dx=[[a+b for a,b in zip(z,mv(L,dp))] for L,z in zip(T,u)]
        if trace:print(it,list(map(float,p[:2])),float(norm(dp)))
        if max(norm(dp),norm(dx[0]),norm(dx[1]))<D('1e-65'):break
        p=[a+b for a,b in zip(p,dp)]
        X=[[a-b for a,b in zip(x,v)] for x,v in zip(X,dx)]
    else:raise ValueError("kein lokaler Fit")
    y,_=q.solve(p,2051,X[1])
    rem=[a-b for a,b in zip(controls(X[0])+controls(X[1]),data)]
    return p, y[n+9]-y[n+8],rem,it,X,y
