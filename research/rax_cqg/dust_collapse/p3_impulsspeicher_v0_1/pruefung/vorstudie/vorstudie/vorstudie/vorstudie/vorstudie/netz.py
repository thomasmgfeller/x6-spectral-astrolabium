# SPDX-License-Identifier: Apache-2.0
"""CST-DUST. Exakte Wegbasis und Kantenbilanzen des Weltlinienstroms."""
import sys,json,hashlib
from pathlib import Path
from fractions import Fraction as Q
from itertools import combinations
from io import BytesIO
from zipfile import ZipFile
from functools import lru_cache
ROOT=Path(__file__).resolve().parent
V=ROOT/'vorstudie'
sys.path[:0]=[str(ROOT),str(V)]
from identitaet import modern
from pfade import topology,hasse
from modellversuch import Versuch,norm,basic,op,inv,dec,defect,controls,K,Z
from modell import solve,mv,graph
pair=modern.PICK
def source():
    raw=(ROOT/'Wirkung.json').read_bytes()
    def extract(f):
        with ZipFile(f)as a:
            for t in a.namelist():
                if t=='N25_Referenzlauf/quellen/Wirkung.json':yield a.read(t)
                if t.endswith('.zip'):yield from extract(BytesIO(a.read(t)))
    assert list(extract(V/'quellen/Strombilanz.zip'))==[raw]
    assert json.loads(raw)['commit']=='96e5a03e835e97d59dc170e9f040919b13cdba19'
def paths(n,positive=False):
    E,P=topology(n)
    assert E==set(graph(n)[0])
    starts=[a for a in range(n)if not any(b==a for _,b in E)]
    ends=[a for a in range(n)if not any(b==a for b,_ in E)]
    assert starts==[0] and 10 in ends
    past=lambda a:sum(b==a for _,b in E)
    assert all(past(t)<past(10) for t in ends if t!=10)
    H=hasse(E,P if positive else set(range(n)))
    if not positive:
        assert {a for a,j in H if j==18 and a in Z}=={17,20}
        assert not any(a in Z for a,j in H if j==19)
    def dfs(p):
        if p[-1]==10:yield tuple(zip(p,p[1:]))
        for a,j in sorted(H):
            if a==p[-1]:yield from dfs(p+[j])
    return list(dfs([0]))
P=paths(25)
E=sorted(set().union(*P))
G=[[Q(len(set(a)&set(b)))for a in P]for b in P]
D=list(map(len,P))
def active(sub,m):
    a=list(sub);s=len(a)
    M=[[G[i][j]for j in a]+[Q(1)]for i in a]+[[Q(1)]*s+[Q(0)]]
    v=solve(M,[[Q(D[i])]for i in a]+[[m]])
    y=[Q(0)]*13
    for i,row in zip(a,v[:-1],strict=True):y[i]=row[0]
    margins=[sum(u*w for u,w in zip(r,y))-h+v[-1][0] for r,h in zip(G,D)]
    assert sum(y)==m and all(margins[i]==0 for i in a)
    return y,[y[i]if i in a else margins[i]for i in range(13)]
def phases():
    assert P==paths(26) and len(P)==13 and len(E)==33
    assert len(solve(G,[[Q(0)]for _ in G]))==13
    assert [i for i,p in enumerate(P)if (15,16)in p]==[6,7]
    assert (16,18)in P[6] and (16,19)in P[7]
    assert D[:8]==[11,10,11,10,10,10,9,9]
    sets=[[0,2],[0,2,5],[0,2,5,6,7],[0,1,2,3,5,6,7],[0,1,2,3,5,6,7,10,12],
          [0,1,2,3,5,6,7,9,10,11,12],[0,1,2,3,4,5,6,7,9,10,11,12],list(range(13)),[0,1,2,3,4,5,7,8,9,10,11,12]]
    pieces=[];prev=Q(0)
    for I in sets:
        a,b=active(I,Q(0));c,d=active(I,Q(1))
        slope=[j-i for i,j in zip(a,c)]
        lo=Q(0);hi=None
        for v,w in zip(b,d):
            if w>v:lo=max(lo,-v/(w-v))
            elif w<v:hi=min(hi,v/(v-w))if hi is not None else v/(v-w)
            else:assert v>=0
        assert lo==prev and (hi is None or lo<hi)
        if pieces:assert [x+y*lo for x,y in zip(a,slope)]==[x+y*lo for x,y in zip(pieces[-1]['offset'],pieces[-1]['slope'])]
        pieces.append(dict(lo=lo,hi=hi,aktiv=I,offset=a,slope=slope))
        prev=hi
    assert prev is None and pieces[2]['lo']==Q(3,7)
    for j,s in enumerate(pieces):
        value=lambda t:sum(s['offset'][i]+t*s['slope'][i]for i in (6,7))
        assert (value(s['lo'])==0)==(j<=2)
        if s['hi'] is not None:assert (value(s['hi'])>0)==(j>=2)
        else:assert value(1)>=value(0)
    return pieces
def gap(H):
    U=[p for p in H if any(i==16 for i,j in p)]
    R=[p for p in H if len(p)==max(map(len,H))]
    assert len(R)==len(U)==2 and not set(R)&set(U)
    lengths={(len(set(a)-set(b)),len(set(b)-set(a))) for a in R for b in U}
    assert len(lengths)==1
    m,n=lengths.pop()
    delta=Q(m-n,m+n)
    for a in U:
        score=lambda p:sum(1+(delta if e in a else -delta) for e in p)
        assert score(a)==max(map(score,H))==score(R[0])
    return delta
def native():
    source()
    red=paths(25,True)
    assert red==paths(26,True)and len(red)==8
    assert gap(P)==Q(1,5)and gap(red)==Q(1,3)
    limits=[]
    for _,(n,X,_,rad,_,_)in modern.inputs().items():
        C={(a,b):v for a,b,v in graph(n)[1]}
        assert C[2,16]==-9 and C[16,18]==1-Q(1,10**11)and C[16,19]==1
        for h,center in enumerate(X):
            x=list(map(Q,center));r=max(Q('1e-5') if h in (1,2)else 0,rad)
            def f(a,j,u):return abs(C[a,j])*(x[n+j]+u)*(x[j]-x[a]+2*u)
            a=f(2,16,-r);b=f(16,18,r)+f(16,19,r)
            assert x[n+16]>r and min(x[16]-x[2],x[18]-x[16],x[19]-x[16])>2*r
            limits.append((a-b,a/b,x[n+16]-x[n+18]-x[n+19]-3*r))
    bounds=list(map(min,zip(*limits)))
    assert len(limits)==252 and all(x>v for x,v in zip(bounds,[Q('.89972'),Q('44.78'),Q('.03084')]))
    return dict(Pfade=P,reduziert=red,Schwellen=[gap(P),gap(red)],Rohstrom_unten=bounds,Phasen=phases())
