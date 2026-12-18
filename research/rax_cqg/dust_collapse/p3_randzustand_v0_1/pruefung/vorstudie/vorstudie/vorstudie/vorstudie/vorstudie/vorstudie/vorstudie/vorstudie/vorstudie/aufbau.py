# SPDX-License-Identifier: Apache-2.0
"""Vorbereitung aus der unbelasteten Wirkung. Keine beobachteten Störantworten."""
import sys,json
from pathlib import Path
from itertools import combinations_with_replacement
ROOT=Path(__file__).resolve().parent
V=ROOT/'vorstudie'
OLD=V/'vorstudie'
sys.path[:0]=[str(ROOT/'zelle'),str(V/'kern'),str(OLD/'kern'),str(OLD/'vorstudie')]
from aufnahme import *
import kraft as kf
import rand as ref
from kausal import graph0,past
def init(n,m):
    K=m['start']
    a=K['zeit']
    _,H,E,_=graph0(n)
    q=past(E,7)
    assert q==set(map(int,a))
    buf=[[str(p),a[str(p)],sum((p,h)in E for h in q)]for p in sorted(q)]
    buf=[row for row in buf if row[-1]<=3]
    walk=buf
    for j in range(8,11):
        assert past(E,j)==q|{j} and {p for p,i in H if i==j}=={j-1}
        actual={int(p):degree(d) for p,t,d in walk}
        target={p:Q(z) for p,i,z in json.loads((OLD/'kern/vertrag.json').read_bytes()) if i==j}
        assert actual==target
        walk=[[p,t,d+1]for p,t,d in walk if d<3]+[[str(j),None,0]]
        q.add(j)
    return dict(k=K['k'],H=K['H'],u=pack(un(K['A'])/un(K['H'])),active=buf,loads=[])
def study(m,mode):
    # Einmalige Last-Entwicklung bis Grad zwei. Hauptteil aus #552.
    c=kf.Chain(dict(**m['start'],B=m['endkraft']))
    f,J=c.action(c.X)
    imp=(mode=='Bilanz')
    def direction(l):
        x=[];y=[]
        for i in range(3):
            j=8+i;lo=1+3*i;N=10-lo
            rows=list(range(lo,10))
            if imp:rows.append(lo-3 if i else 0)
            A=c.matrix(j,c.X,mode)
            def solve(prefix,h):
                b=[-kf.dot(J[r][1:lo],prefix)-h[r] for r in rows]
                z,d=kf.interval_inverse(A,b)
                assert d<B
                return z[:N]
            loads=[ZERO]*10;loads[lo]=num(l[i])
            if imp and i:loads[lo-3]=num(l[i-1])
            X=solve(x,loads)
            # Quadratischer Rest des Gradienten exakt aus der affinen Hesse-Matrix
            h=x+X
            _,J1=c.action([u+v for u,v in zip(c.X,h,strict=True)])
            term=[kf.dot(kf.minus(a[1:],b[1:]),h)/2 for a,b in zip(J1,J,strict=True)]
            Y=solve(y,term)
            x+=X[:3];y+=Y[:3]
        return x,y
    e=[[int(j==i)for j in range(3)]for i in range(3)]
    xy=[direction(u)for u in e]
    cross={}
    for a,b in combinations_with_replacement(range(3),2):
        if a==b:cross[a,b]=xy[a][1]
        else:
            _,y=direction([v+w for v,w in zip(e[a],e[b])])
            cross[a,b]=kf.minus(kf.minus(y,xy[a][1]),xy[b][1])
    out=[]
    for i in range(3):
        def two(z):return [pack(z[3*i]),pack(z[3*i+2])]
        for j in range(i+1,3):
            assert all(un(h).zero()for h in two(xy[j][0]))
        out.append(dict(null=two(c.X),linear=[two(xy[a][0])for a in range(i+1)],
                        paar=[two(cross[a,b])for a,b in combinations_with_replacement(range(i+1),2)]))
    return out
def evaluate(m,mode,prev,last):
    # Zwei getrennte mögliche Feldlieferanten. Keine Reaktion als Eingabe der Aufnahme.
    base=ref.start(m['start'])
    cmd={'last':last}
    if mode=='Quelle':cmd['endkraft']=m['endkraft']
    return ref.step(base,prev,cmd)
