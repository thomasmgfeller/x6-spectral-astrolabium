# SPDX-License-Identifier: Apache-2.0
"""Rationale Prüfung der universellen Ungleichungen."""
from pathlib import Path
from fractions import Fraction as Q
from collections import defaultdict
import sys,json
if not __debug__:raise RuntimeError('Ohne Optimierung starten.')
HERE=Path(__file__).resolve().parent
if __name__=='__main__':sys.path.insert(0,str(Path(sys.argv[1]).resolve()))
from modell import graph,boxes,w7,R,S,Z,Amax,SCALE as D
def test(r):
    n=r['n'];W=r['W']
    assert n in (25,26) and W in ([0,4096],[2048,2049])
    assert all(type(v)is int for v in [n,*W,*r['y'],r['a'],r['b'],r['m']])
    assert r['t']==boxes('H',32,n,W)
    v={j:(Q(l,D),Q(h,D))for j,(l,h) in enumerate(r['t'])}
    v.update({'W':tuple(map(Q,W)),'alpha':(0,Amax)})
    v.update({('p',i):(-R,R)for i in Z})
    y=[Q(h,D)for h in r['y']]
    a,b,m=(Q(r[k],D)for k in ['a','b','m'])
    B=(8,9,10,n-1)
    assert len(y)==n and all(y[i]==0 for i in (*B,0,1,2))
    src,c,out=graph(n)
    assert src[16]=={0,1,2,15} and src[19]==src[16]|{16}
    assert all(set(out[i]).issubset(B)for i in B)
    assert all(v[i][0]==v[i][1]for i in B)
    fixed={0:Q(1,8),1:Q(1,8),2:Q(1,8),3:Q(1,8),7:w7,n-1:Q(1,2**20)}
    const=y[3]*(S*Q(19,6)-2048)+y[7]*S*7
    coeff=defaultdict(Q)
    coeff[3]-=y[3]*S
    coeff['W']+=y[3]
    coeff[7]-=y[7]*S
    for i in Z:coeff['p',i]-=y[i]
    def minimum(E):return sum(min(h*l,h*u)for i,h in E.items()for l,u in [v[i]])
    slopes=[];free=[]
    for j in range(n):
        if j in Z:continue
        col=defaultdict(Q)
        for i,h in c[j].items():
            term=h*(y[i]-y[j])
            col[j]+=term;col[i]-=term
        if j==18:
            col[18]+=m;col[17]-=m
        col['alpha']-=m*c[j].get(20,0)
        if j in B:slopes.append(col[j])
        if j in fixed:
            for i,h in col.items():coeff[i]+=h*fixed[j]
        else:free.append(minimum(col)+{16:a,19:b}.get(j,0))
    assert len(slopes)==4 and len(free)==n-10
    assert min(slopes)>0 and min(free)>0,(n,min(slopes),min(free))
    return (const+minimum(coeff))*D//1,min(free),min(slopes)
def data():
    rows=json.loads((HERE/'Streifen.json').read_bytes())
    assert len(rows)==16
    res=[]
    for r in rows:
        l,f,s=test(r)
        assert type(r['L']) is int and r['L']==l
        res.append((f,s))
    print('PASS | 16 Ungleichungen, 248 freie Spalten, 64 Ausgangssteigungen. Minima in 10^-18:',*(min(t)*D//1 for t in zip(*res)))
    return rows
if __name__=='__main__':data()
