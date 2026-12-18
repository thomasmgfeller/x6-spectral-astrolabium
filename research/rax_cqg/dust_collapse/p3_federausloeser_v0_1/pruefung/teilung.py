# SPDX-License-Identifier: Apache-2.0
"""Drei unabhängige Lasten im geschlossenen Würfel. Alle Grenzen in 10^-72."""
import sys
from itertools import combinations_with_replacement
from pathlib import Path
# Aus #554 band.py. Die Aufrufumgebung wird durch feder.py bereitgestellt.
import feder
import aufbau as a

kf=a.kf
I,B,pt,prod=kf.I,kf.B,kf.pt,kf.prod
EPS=pt(B//10**6)
ZERO=kf.ZERO

def sym(r):
    return I(-r,r)

def rowsum(row):
    return sum(x.norm() for x in row)

def einschluss(m,mode):
    """Einschluss des lokalen, an den unbelasteten Zustand anschliessenden Zweigs."""
    assert mode in ('Quelle','Bilanz')
    imp=mode=='Bilanz'
    c=kf.Chain(dict(**m['start'],B=m['endkraft']))
    f,J=c.action(c.X)
    # Auch die Unsicherheit des separat rekonstruierten Eingangs an 7 einschliessen.
    gap=f[0]-a.ref.start(m['start'])['R'] if imp else ZERO
    out=[]
    cert=dict(null=c.cert,schritte=[])
    # Die gleichen drei Lastparameter bleiben in allen Präfixen erhalten.
    # W p + W2 (p_l p_h) + e bei |p_l| <= 1 und komponentenweise |e| <= rad.
    W=[];W2=[];rad=[]
    for i in range(3):
        j=8+i
        s=3*i
        n=9-s
        lo=s+1
        prev=lo-3 if i else 0
        rows=list(range(lo,10))+([prev] if imp else [])
        A=c.matrix(j,c.X,mode)
        D=[J[r][1:lo] for r in rows]
        R=kf.approx_inv(A)
        RD=[[prod(r,col) for col in zip(*D)] for r in R]
        E=[[kf.num(int(h==l))-prod(r,col) for l,col in enumerate(zip(*A))]
           for h,r in enumerate(R)]
        # Punktwerte für die lineare Abhängigkeit genügen. Den vollständigen
        # Defekt einschliesslich aller Rundungen unten als Intervall testen.
        def column(rhs):
            y=[pt(-prod(r,rhs).mid()) for r in R]
            resid=[v+kf.dot(row,y) for v,row in zip(rhs,A,strict=True)]
            return y,[prod(r,resid) for r in R]
        cols=[]
        dirs=[]
        for p in range(3):
            d=[row[p] for row in W]
            rhs=[kf.dot(row,d) for row in D]
            if p==i:rhs[0]+=EPS
            if imp and i and p==i-1:rhs[-1]+=EPS
            cols.append(column(rhs))
            dirs.append(d+cols[-1][0][:n])
        Y=list(zip(*(v for v,h in cols)))
        # Die Matrix J ist affin. N(z)=M(z) z/2, M(z)=J(X+z)-J(X).
        # Die Symmetrie der zweiten Ableitung jeder Zeile gibt M(x)y=M(y)x.
        def M(z):
            _,J1=c.action([u+v for u,v in zip(c.X,z,strict=True)])
            return [kf.minus(J1[r][1:],J[r][1:]) for r in rows]
        matrices=[M(z) for z in dirs]
        for k,(p,l) in enumerate(combinations_with_replacement(range(3),2)):
            d=[row[k] for row in W2]
            N=[kf.dot(row,dirs[l])/(2 if p==l else 1) for row in matrices[p]]
            cols.append(column([kf.dot(row,d)+v for row,v in zip(D,N,strict=True)]))
        Y2=list(zip(*(v for v,h in cols[3:])))
        const=[rowsum(v)+rowsum([g*pt(x) for g,x in zip(rd,rad,strict=True)])
               for v,rd in zip(zip(*(h for v,h in cols)),RD,strict=True)]
        if imp and not i:
            const=[x+(pt(r[-1])*gap).norm() for x,r in zip(const,R,strict=True)]
        lin=[rowsum(row) for row in W+Y]
        quad=[rowsum(row) for row in W2+Y2]
        # Die Endkraft hat eine eigene Skala und geht in N nicht ein.
        scale=[1]*n+([256] if imp else [])
        def box(q):
            z=[sym(l+w+e) for l,w,e in zip(lin[:9],quad[:9],rad+q[:n],strict=True)]
            return z,[u+v for u,v in zip(c.X,z,strict=True)]
        def image(q):
            # Rest nach Abzug des quadratischen Lastpolynoms für h1 linear
            # in p. N(h) - N(h1) = M(h+h1) (h-h1)/2.
            rest=[sym(w+e) for w,e in zip(quad[:9],rad+q[:n],strict=True)]
            mat=M([x+sym(2*l) for x,l in zip(rest,lin[:9],strict=True)])
            N=[kf.dot(row,rest)/2 for row in mat]
            return [e+prod(r,N).norm()+rowsum([w*pt(v) for w,v in zip(row,q,strict=True)])
                    for e,r,row in zip(const,R,E,strict=True)]
        q=[x+t for x,t in zip(const,scale,strict=True)]
        for _ in range(12):
            g=image(q)
            if all(x<y for x,y in zip(g,q,strict=True)):break
            q=[x+x//1000+t for x,t in zip(g,scale,strict=True)]
        else:raise ArithmeticError('Kein strikter Einschluss')
        z,X=box(q)
        c.domain(X)
        # Kontraktion in einer skalierten Maximumsnorm auf einem gemeinsamen
        # Würfel um X0, der auch alle parameterabhängigen kleineren Boxen enthält.
        big=max(-(-(l+w+x)//t) for l,w,x,t in zip(lin[s:],quad[s:],q,scale,strict=True))+1
        U=X[:s]+[x+sym(big) for x in c.X[s:]]
        A1=c.matrix(j,U,mode)
        delta=max(-(-sum((kf.num(int(h==l))-prod(r,col)).norm()*scale[l]
                         for l,col in enumerate(zip(*A1)))//scale[h])
                  for h,r in enumerate(R))
        assert delta<B
        cert['schritte'].append(dict(linear=lin[s:],quadratisch=quad[s:],radius=q,bild=g,skala=scale,
                                     wuerfel=big,defekt=delta))
        W.extend(Y[:3]);W2.extend(Y2[:3]);rad.extend(q[:3]);out.append(X[s:s+3])
    return out,cert,c.X,W,W2,rad

def enger(m,p):
    """Lineare und quadratische Spalten beibehalten. Rest über dem ganzen Würfel."""
    out,cert,X,W,W2,rad=p
    def at(loads):
        prod2=[a*b for a,b in combinations_with_replacement(loads,2)]
        xs=[x+kf.dot(a,loads)+kf.dot(b,prod2)+sym(r) for x,a,b,r in zip(X,W,W2,rad,strict=True)]
        return [[v.meet(w) for v,w in zip(xs[i*3:i*3+3],row,strict=True)] for i,row in enumerate(out)]
    return at
