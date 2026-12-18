# SPDX-License-Identifier: Apache-2.0
"""Vollständige Existenzbeispiele bei gegebenem w16 und zwei offenen Ausgangszeiten.
Dezimalrechnung liefert ausschliesslich Kandidaten. Alle Tests verwenden rationale Zahlen.
"""
from pathlib import Path
import json,sys
if not __debug__:raise RuntimeError('Prüfbedingungen benötigt.')
HERE=Path(__file__).resolve().parent
if __name__=='__main__':sys.path.insert(0,str(Path(sys.argv[1]).resolve()))
from anker import matrix,dot
from modell import Q,graph,EPS,Z,S,w7,target
S72=10**72
rad=Q(1,10**28)
def inputs(r):
    n=r['n'];T=n-1;d=Q(r['d']);K=r['K']
    p={15:Q(0),17:-d*EPS/2,20:d*EPS/2,22:Q(0)}
    assert K>=S and sum(p.values())==0 and max(map(abs,p.values()))<=Q('1e-7')
    given={0:Q(0),1:Q(1),2:2+Q(r['k'],S),n+T:Q(1,2**20),n+7:w7}
    given.update({n+i:Q(1,8)for i in range(4)})
    for j,t in zip(Z,target[r['g']][str(r['k'])],strict=True):
        given[n+j]=Q(0);given[j]=Q(t)+p[j]/K
    given[n+16]=Q(r['x'])
    for j in (9,10):given[j]=Q(r['center'][j],S72)
    return given,p
def eq(r):
    n=r['n'];T=n-1;src,c,out=graph(n)
    d=Q(r['d']);K=r['K'];W=r['W']
    given,p=inputs(r)
    free=[i for i in range(2*n)if i not in given]
    ff=[4,5,6,11,12,13,14,16,18,19,21,*range(23,T)]
    jj=[i for i in range(3,n)if i not in (8,9,10,T)]
    assert len(free)==len(ff)+len(jj)==2*n-20
    def fun(x):
        F=[Q(19)]*n;J=[Q(0)]*n
        for j in range(n):
            for i,h in c[j].items():
                t=x[j]-x[i];a=h*t*x[n+j]
                F[j]+=h*t*t
                J[i]+=a;J[j]-=a
        J[3]-=S*(x[3]-Q(19,6))-(W-2048)
        J[7]-=S*(x[7]-7)
        for j in Z:J[j]-=p[j]
        z=x[n+18]*(x[18]-x[17])-d/K*sum(h*x[n+j]for j,h in out[20].items())-d
        assert (J[20]-J[17])/EPS==z
        J[20]=z
        return [F[i]for i in ff]+[J[i]for i in jj]
    H=[8*sum(map(abs,c[i].values()))for i in ff]
    H+=[4 if i==20 else 4*(sum(map(abs,c[i].values()))+sum(map(abs,out[i].values())))for i in jj]
    return given,free,fun,H
def check(r,improve=False):
    n=r['n'];src,_,_=graph(n)
    assert len(r['center'])==2*n and all(type(v)is int for v in r['center'])
    given,free,fun,H=eq(r)
    x={i:Q(xi,S72) for i,xi in enumerate(r['center'])}|given
    for step in range(12 if improve else 1):
        f=fun(x);cols=[]
        for i in free:
            a=fun(x|{i:x[i]+1});b=fun(x|{i:x[i]-1})
            cols.append([(v-u)/2 for v,u in zip(a,b,strict=True)])
        B=matrix(list(zip(*cols,strict=True)))
        delta=[dot(v,f)for v in B]
        e=max(map(abs,delta))
        if not improve or e<Q('1e-60'):break
        x.update({i:x[i]-Q(round(a*S72),S72) for i,a in zip(free,delta,strict=True)})
    else:raise ValueError('Newton')
    if improve:r['center']=[round(x[i]*S72) for i in range(2*n)]
    assert r['center']==[round(x[i]*S72) for i in range(2*n)]
    lam=max(sum(abs((i==j)-dot(v,h))for j,h in enumerate(cols))+rad*dot(list(map(abs,v)),H)for i,v in enumerate(B))
    dt=min(x[j]-x[i]-2*rad for j in range(n) for i in src[j])
    slack=min(min(x[n+j],1-x[n+j])-rad for j in range(n) if j not in Z)
    assert lam<Q('1e-8') and e<Q('1e-60') and e+lam*rad<rad and dt>Q('.001') and slack>Q('1e-9'),(n,r['d'],float(lam),float(e),float(dt),float(slack))
    return x,lam,e,dt,slack
if __name__=='__main__':
    rr=json.loads((HERE/'Zeugen.json').read_bytes())
    stats=[check(r)[1:]for r in rr]
    print('PASS |',len(stats),'Einschliessungen. Max. Kontraktion und Defekt, min. Zeit- und Gewichtsabstand')
    print(*[float(f(t))for t,f in zip(zip(*stats),[max,max,min,min],strict=True)])
