# SPDX-License-Identifier: Apache-2.0
"""Nachträgliche Kontrollen gegen das Originalmodell, unabhängig von der Inversion."""
from pathlib import Path
import sys,json
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))
from versuch import Q,references,ref,raw,early,TIMES,WEIGHTS
from path import Model,S,Z,K,controls
from eichung import lesen as L

def check(q,x,p,W,stationary):
    n=q.n
    F,_,_=q.eq(x,p,W)
    if stationary:assert max(map(abs,F))<Q('2e-67')
    g=dict(zip(q.idx,F))
    # Vollständige Gleichung, auch an absichtlich verschobenen, nichtstationären Punkten.
    cut=set(L.PRE)
    tau=dict(zip(Z,controls(x)))
    for i in L.ROWS:
        low=sum(((a==i)-(j==i))*c*x[n+j]*(x[j]-x[a])for a,j,c in q.r if j in cut)
        high=sum(c*x[n+j]*(x[j]-x[i])for a,j,c in q.r if a==i and j not in cut)
        assert g[i]==low+high-tau.get(i,0)
    for i in (8,9,10):
        d=x[n+i]/S-x[i]+x[i-1]
        residual=p[0]*d+S*g[n+i]+S*(19+sum(c*(x[i]-x[a])**2 for a,j,c in q.r if j==i))/2
        boundary=sum(c*x[n+j]*(x[j]-x[a])for a,j,c in q.r if i<=j<=10 and not i<=a<j)
        assert sum(g[j]for j in range(i,11))==residual-boundary
    return max(map(abs,F))
def run():
    graphs={n:Model(n)for n in (25,26)}
    earlygraphs=[]
    for n,q in graphs.items():
        P={i for i,j in q.E if j==8}
        assert set(L.PRE)==P and P==set(TIMES)|{0,1,2}
        assert P.isdisjoint((8,9,10,n-1)) and set(WEIGHTS)|set(Z)<=P
        earlygraphs.append([(a,j,c) for a,j,c in q.r if j in P])
        assert all(a in P for a,j,c in earlygraphs[-1])
        assert all(j in (8,9,10)for a,j,c in q.r if a in (8,9,10))
        assert all(a in P or 8<=a<j for a,j,c in q.r if j in (8,9,10))
        assert (22,n-1) in q.E
        assert q.seed()[2*n-1]==L.FIX
    assert earlygraphs[0]==earlygraphs[1] and len(earlygraphs[0])==71
    params={k:v[0]['params'] for k,v in ref().items()}
    for f in [ROOT/'zusatz.json',ROOT/'vorstudie/gegenprobe/contrast.json']:
        params.update({k:u['p']for k,u in json.loads(f.read_text()).items()})
    residuals=[];den=[];count=0
    for key,n,X,kap,r,kr in references():
        q=graphs[n];p=list(map(Q,params[key]));assert kap==p[0]
        for ix,W in ((1,2042),(2,2054)):
            x=list(map(Q,X[ix]));assert min(x[j]-x[i] for i,j in q.E)>2*r
            assert all(r<x[n+i]<1-r for i in range(n) if i not in Z)
            assert all(x[i]==Q(t)for i,t in enumerate(q.seed())if i not in q.idx)
            residuals.append(check(q,x,p,W,True))
            dx=[v+(Q(i+1,10**6)if i in q.idx else 0)for i,v in enumerate(x)]
            assert check(q,dx,p,W,False)>Q(1,10)
            den.append(abs(x[n+10]/S-x[10]+x[9])-(2+1/S)*r)
            for tag in ('A30','B26'):
                cells=L.parse(early(n,X[ix],r,tag[0],int(tag[1:])))
                sol=L.system(n,*cells)
                assert isinstance(sol,list)and len(sol)==11
                groups=[[8],[9],[10],[21],list(range(23,n-1)),[n-1]]
                z=[sum(x[n+i]*x[i]for i in g)for g in groups]
                u=[sum(x[n+i]for i in g)for g in groups[:-1]]
                for h,y in zip(sol,z+u,strict=True):assert h.a<=y<=h.b
                count+=1
    assert min(den)>Q('0.004') and count==252
    return dict(edges=len(earlygraphs[0]),centres=len(den),tests=count,
                min_abs_d10_lower_1e_minus12=int(min(den)*10**12),
                residual_upper='2e-67',past=list(L.PRE))
if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions erforderlich')
    f=ROOT/'Schnitt.json';s=raw(run())
    if '--generate'in sys.argv:f.write_text(s)
    assert s.encode()==f.read_bytes()
    print(s,'PASS Schnitt, Momente, Originalgleichungen und Gegenstörungen')
