# SPDX-License-Identifier: Apache-2.0
"""N884. Local phase-space comparison with the active null curve."""
import json
from functools import lru_cache
from itertools import product
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import motor as m

DEPTH = 18
EX = m.I('1.1e-7').b
EP = m.I('1.001e-5').b
NS = [(1,1,2,2,0,0),(1,2,3,0,0),(3,3,0,0)]


def tree(rows, port):
    @lru_cache(None)
    def box(step,n,j):
        v=m.dt/(2**n)
        t=m.k.I(m.I(j*v).a,m.I((j+1)*v).b)
        return m.ev(rows[step][port],t)-m.starts[port],m.ev(rows[step][port+8],t)
    return box


def prove(sig,ref,sgn):
    """All independent pairs of observation and reference times."""
    nboxes=[0]*(DEPTH+1)
    min_gap=None
    def visit(i,j,n,a,b):
        nonlocal min_gap
        nboxes[n]+=1
        x,p=sig(i,n,a)
        y,q=ref(j,n,b)
        d=max(x.a-y.b,y.a-x.b)-2*EX
        gap=(p.a-q.b if sgn>0 else q.a-p.b)-2*EP
        if d>0 or gap>0:
            if d<=0:
                min_gap=gap if min_gap is None else min(min_gap,gap)
            return
        assert n<DEPTH,(i,j,n,a,b,x,p,y,q)
        for u,v in product(range(2),repeat=2):
            visit(i,j,n+1,2*a+u,2*b+v)
    steps=range(m.N//2,m.N)
    for i,j in product(steps,repeat=2):
        visit(i,j,0,0,0)
    for i in steps:
        x,_=sig(i,0,0)
        if sgn>0:
            assert x.a>ref(m.N//2,DEPTH,0)[0].b
        else:
            assert x.b<ref(m.N-1,DEPTH,2**DEPTH-1)[0].a
    return dict(direction=sgn,visited=sum(nboxes),depth=max(i for i,v in enumerate(nboxes) if v),
                momentum_slack_1e12=min_gap*10**12//m.k.D if min_gap else None)


def read(ref,x,p):
    """Input pair on the 10^-52 grid. No profile or observation time."""
    def visit(i,n,j):
        y,q=ref(i,n,j)
        if x<y.a-EX or x>y.b+EX:
            return set()
        sign=1 if p>q.b+EP else -1 if p<q.a-EP else 0
        # If every y in this box fits x, at least one child must fit.
        if n==DEPTH or (x-EX<=y.a<=y.b<=x+EX and (sign or p-EP<=q.a<=q.b<=p+EP)):
            return {sign}
        return visit(i,n+1,2*j) | visit(i,n+1,2*j+1)

    options=set()
    for i in range(m.N//2,m.N):
        options.update(visit(i,0,0))
    if not options:
        return 1 if x>ref(m.N//2,DEPTH,0)[0].b+EX else -1
    if 0 in options:
        return 0
    return next(iter(options)) if len(options)==1 else None


def examples(ref,rows,index,want):
    count=0
    for t in range(m.N//2,m.N+1):
        i=min(t,m.N-1)
        dt=m.I((t-i)*m.dt)
        x=m.ev(rows[i][index],dt)-m.starts[index]
        p=m.ev(rows[i][index+8],dt)
        for a,b in product((-1,0,1),repeat=2):
            assert read(ref,(x.a+x.b)//2+a*EX,(p.a+p.b)//2+b*EP)==want
            count+=1
    return count


def run():
    if not __debug__: raise SystemExit('Run without -O')
    zero=m.solve(NS[0],0)[0]
    refs={port:tree(zero,port) for port in [4,7]}
    out={}
    samples=sum(examples(r,zero,i,0) for i,r in refs.items())
    for name,ns,drive,direction in [('C'+str(i),ns,None,-1 if i==0 else 1) for i,ns in enumerate(NS)]+[
            (str(d),NS[0],d,1 if d>0 else -1) for d in (-50,50,100)]:
        rows=m.solve(ns,drive)[0]
        out[name]={port:prove(tree(rows,index),refs[index],sgn)
                   for port,index,sgn in [('W',4,-direction),('Y',7,direction)]}
        for port,index in [('W',4),('Y',7)]:
            samples+=examples(refs[index],rows,index,out[name][port]['direction'])
    return dict(window=['0.005','0.010'],zero_direction=0,reader_samples=samples,
                error=['1.1e-7','1.001e-5'],max_depth=DEPTH,proof=out)


if __name__=='__main__':
    print(json.dumps(run(),sort_keys=True,indent=2))
