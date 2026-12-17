# SPDX-License-Identifier: Apache-2.0
"""Getrennte lineare Gegenrechnung. Keine Materialdaten und kein Endgewicht als Eingang."""
import sys,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rand import *
ROWS=(3,4,11,12,13,14,15,16,17,18,19,22)
def linear(d):
    assert set(d)=={'zeit','gewicht','stroeme','W','n'}
    assert set(d['zeit'])==set(d['gewicht'])==set(map(str,P))
    t={i:unpack(d['zeit'][str(i)])for i in P}
    w={i:unpack(d['gewicht'][str(i)])for i in P}
    a={(i,j):unpack(x)for i,j,x in d['stroeme']}
    assert all(i in P and j in P and (i,j)in C for i,j in a)
    n=d['n'];assert n in [25,26]
    geom=json.loads((Path(__file__).parent/'seiten.json').read_text())
    side={(i,j):num(c)for i,j,c in geom[str(n)]}
    z={i:t[i]-num(x)for i,x in zip([15,17,20,22],geom['tau'])}
    def row(i):
        f=sum(((i==b)-(i==j))*(c+G*a.get((b,j),ZERO))*w[j]*(t[j]-t[b])for (b,j),c in C.items()if b in P and j in P)
        if i==3:f+=d['W']-2048-K*(t[3]-num(Q(19,6)))
        if i in z:f-=K*(z[i]-sum(z.values())/5)
        if i==7:f-=K*(t[7]-7)
        return f
    A=[];b=[]
    for i in ROWS:
        A.append([v for j in [8,9,10,21,23,n-1]for v in (side.get((i,j),ZERO),-t[i]*side.get((i,j),ZERO))])
        b.append(-row(i))
    R=approx_inv(A)
    v=[prod(r,b).mid()for r in R]
    delta=max(sum((num(int(i==j))-prod(r,y)).norm() for j,y in enumerate(zip(*A)))for i,r in enumerate(R))
    require(delta<B,'Rang')
    h=[f-prod(v,r)for f,r in zip(b,A)]
    beta=absmax(prod(r,h)for r in R)
    rad=-(-beta*B//(B-delta))+2
    assert delta*rad+beta*B<rad*B
    x=[around(u,rad)for u in v]
    assert all((u-sum(a*c for a,c in zip(r,x))).zero()for r,u in zip(A,b))
    assert all(x[2*i+1].a>0 for i in range(6))
    times=[x[2*i]/x[2*i+1]for i in range(3)]
    return dict(zeiten=list(map(pack,times)),gewichte=list(map(pack,x[1::2])),
                impuls=pack(-row(7)),radius=rad,defekt=delta,korrektur=beta)
if __name__=='__main__':
    print(json.dumps(linear(json.load(sys.stdin))))
