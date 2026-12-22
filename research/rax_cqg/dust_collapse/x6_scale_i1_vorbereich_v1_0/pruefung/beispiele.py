# SPDX-License-Identifier: Apache-2.0
"""Direkte unabhängige Einsetzung mittels der untransformierten Kantensummen."""
from pathlib import Path
import json,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from feld import *
from modell import graph
def probe(mode,s,D,a,var,k):
    j0,j1,j2,P,R,W=schalte(mode,D,s,var)
    W-=k*a
    l,h=GRENZEN[mode]
    T,r,_,q,_,base,free,E=familie(mode,s)
    n=len(base)//2
    par={-1:(2*D-l-h)/(h-l),-2:a/A,-3:(W-2049)/DW}
    assert all(abs(x)<=1 for x in par.values())
    u,e=iteration(T,r,q,par)
    z=base[:]
    d=D/10**6
    pp={15:Q(0),17:(a-d/C)/2,20:(a+d/C)/2,22:-a}
    for i in Z:z[i]+=pp[i]/K
    for i,v in zip(free,u,strict=True):z[i]+=v
    t,w=z[:n],z[n:]
    for j in (8,9,10): t[j]/=w[j]
    _,c,_=graph(n)
    F=[Q(19)]*n
    J=[Q(0)]*n
    for j in range(n):
        for i,cij in c[j].items():
            dt=t[j]-t[i]
            F[j]+=cij*dt**2
            J[i]+=cij*w[j]*dt
            J[j]-=cij*w[j]*dt
    assert sum(J)==0
    for i,b in {0:j0,1:j1,2:j2,3:S*(t[3]-Q(19,6))-(W-2048),7:S*(t[7]-7),**pp}.items():J[i]-=b
    rows=[F[i] for i in range(n) if i not in (0,1,2,3,7,8,9,10,*Z,n-1)]
    rows+=[J[i] for i in range(n) if i not in (8,9,10,n-1)]
    assert len(rows)==len(free) and max(map(abs,rows))<Q('1e-34')
    assert all(t[j]-t[i]>Q('.032') for i,j in E)
    assert all(w[i]==0 if i in Z else 0<w[i]<1 for i in range(n))
    for i in (16,19):assert e[free.index(n+i)]<Q('1e-42')
    return {'Modus':mode,'N':n,'D':str(D),'Variante':var,'a':str(a),'kappa':k,
        'P15':decimal(P,18),'W':decimal(W,18),'x':decimal(w[16],24),'y':decimal(w[19],24)}
def messung():
    table=[]
    for mode in 'LBU':
        for s in (-1,1):
            for var in (0,1):
                for k in (0,3650000):
                    for a in (-A,Q(0),A):
                        if k and not a:continue
                        table.append(probe(mode,s,Q(1941),a,var,k))
            for D in GRENZEN[mode]:
                for factor in (-1,1):table.append(probe(mode,s,D,factor*A,0,0))
    assert len(table)==84
    return table
if __name__=='__main__':
    print(json.dumps(messung(),indent=2,ensure_ascii=False))
