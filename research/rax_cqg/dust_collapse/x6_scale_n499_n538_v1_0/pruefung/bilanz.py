# SPDX-License-Identifier: Apache-2.0
"""N519–528. Full order, interval bisection on the actual X reaction."""
import sys, json
from functools import lru_cache
from copy import copy
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from kern import Q,D,L,Order,iv,ell,v,q,root
r=Q(5,2)
s=(r-9*q+32*ell-16*v)*Q(1,8)

class Pair(Order):
    def __init__(self, sender, delta):
        super().__init__()
        self.mark=sender*99+83
        self.e=Q(delta,1000)
        self.stem(6)
        self.stem(6)
        assert self.pins[sender][1]==self.mark
        self.check()
    def add(self,name,t,*args,**kwargs):
        if name=='r':
            t=r+(self.e if len(self.t)==self.mark else 0)
        return super().add(name,t,*args,**kwargs)

@lru_cache(None)
def base(sender,delta):
    return Pair(sender,delta)

def build(sender,on,delta,x,y):
    b=base(sender,delta)
    g=copy(b)
    for k,u in vars(b).items():
        if isinstance(u,list):
            setattr(g,k,u.copy())
    old=g.R.copy()
    parents=[a for _,a,b,c in g.pins if on or a!=g.mark]
    X=g.add('X',x,parents)
    Y=g.add('Y',y,[X]+[i for pins in g.pins for i in pins[2:]])
    g.check()
    assert (X,Y)==(198,199) and len(g.targets)==36
    assert (g.mark in g.past[Y])==bool(on)
    assert g.peak()[1].mag()<25000*D
    return g,old

def solve(sender,on,delta):
    n=1+on
    def times(d):
        return s+d,s+(n*(9*(s-r)+16*(q-ell))+d-9*on*Q(delta,1000))*Q(1,33-9*n)
    def f(d):
        g,_=build(sender,on,delta,*times(d))
        assert g.R[-1].zero()
        return -g.R[-2]
    return times(root(f,'0.003','0.006',15))

def out(z):
    return z.dec(8)
def run():
    rows=[]
    for sender in (0,1):
        for on in (0,1):
            xy=solve(sender,on,0)
            ref=build(sender,on,0,*xy)[0].w[-1]*L
            for delta in (0,-1,1):
                for mode in ('fixed','adjusted'):
                    x,y=xy if mode=='fixed' or not delta else solve(sender,on,delta)
                    g,old=build(sender,on,delta,x,y)
                    if mode=='adjusted' or not on or not delta:
                        assert all(z.zero() and z.mag()<D//10**9 for z in g.R[-2:])
                    dm=g.w[-1]*L-ref
                    if not delta or not on:
                        assert dm.zero()
                    else:
                        assert not dm.zero()
                    changes=[]
                    for i,b in enumerate(old):
                        z=g.R[i]-b
                        if not z.zero():
                            changes.append([i,g.names[i],out(z)])
                        else:
                            assert z.mag()<D//10**10
                    assert len(changes)==6*(5+on)
                    assert all(g.R[i] is old[i] for i in g.held+g.targets)
                    assert sum(g.R).zero()
                    for pins in g.pins:
                        p=pins[0]
                        active=[i for i in g.past[p] if sum(i in g.past[k] for k in g.past[p])<4]
                        assert len(active)==6 and all(g.names[i]=='e' for i in active)
                        assert g.R[p].b<0 and (g.R[p]+L*g.w[p]*6*g.t[p]).zero()
                    net=sum(g.R[:198])-sum(old)
                    assert (net+sum(g.R[-2:])).zero()
                    rows.append(dict(sender=sender,on=on,delta=delta,mode=mode,
                        x=out(x),y=out(y),mx=out(g.w[-2]*L),my=out(g.w[-1]*L),
                        dm=out(dm),rx=out(g.R[-2]),ry=out(g.R[-1]),p=out(g.R[98]),
                        peak=out(g.peak()[1]),changes=changes,net=out(net),
                        reactions=list(map(out,g.R)),weights=list(map(out,g.w))))
    return rows

if __name__=='__main__':
    print(json.dumps(run(),separators=(',',':')))
