#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""N459–478. Vollrechnung mit dem Intervallkern von N458."""
import json
import sys
from copy import copy
from functools import lru_cache
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from kern import A, B, D, L, Order, Q, band, ell, iv, q, r, root, side, v

z = (r-9*q+32*ell-16*v)*Q(1,8)
short = z+Q('.01')
front = side(6)
masks = [i for i in range(1,256)
         if i&14 and i&224 and not i&17 and i!=238]
assert len(masks)==48 and z.inside(r,front.a*Q(1,D))

class Prep(Order):
    def add(self, name, time, *a, **kw):
        if len(self.t)==self.mark:
            assert name=='r'
            time=r+self.e
        return super().add(name,time,*a,**kw)

@lru_cache(None)
def base(mark,e):
    g=Prep()
    g.mark,g.e=mark,e
    g.stem(6)
    g.stem(6)
    g.check()
    return g

def fork(g):
    h=copy(g)
    for key,value in vars(g).items():
        if isinstance(value,list):
            setattr(h,key,value.copy())
    return h

def mx(x,n,e):
    return A+n*B(x)+e*(e-2*(x-r))

def my(x,y,n,e):
    return A+(y-x)**2+n*(-9*(y-r)**2+16*(y-q)**2-16*(y-ell)**2)+9*e*(2*(y-r)-e)

@lru_cache(None)
def adjust(n,e):
    def f(x):
        return mx(x,n,e)*(8*n*(x-z)-e)-my(x,short,n,e)*(short-x)
    lo,hi=z-Q('.005'),z+Q('.005')
    box=band(z.a*Q(1,D),Q('.005001'))
    assert mx(box,n,e).inside(0,L) and my(box,short,n,e).inside(0,L)
    return root(f,Q(lo.a,D),Q(hi.b,D),16)

def fmt(x):
    return x.dec(9)

def run():
    raw={}
    index=[]
    pins=sum(base(-1,0).pins,[])
    for mask in masks:
        for sender in (0,1):
            send=mask & (14 if sender==0 else 224)
            mark=pins[(send & -send).bit_length()-1]
            for on in (0,1):
                chosen=mask if on else mask^send
                parents=[pin for i,pin in enumerate(pins) if chosen>>i & 1]
                n=len(parents)
                index.append([mask,sender,mark,on,chosen,n])
                for mode in ('short','late','freeX'):
                    for delta in (0,1,-1):
                        eps=Q(delta,1000)
                        e=on*eps
                        old=base(mark,eps)
                        g=fork(old)
                        x=adjust(n,e) if mode=='freeX' else z
                        y=iv('4.81') if mode=='late' else short
                        X=g.add('X',x,parents)
                        assert not g.warn and g.peak()[1].mag()<25000*D
                        if mode!='freeX' and e==0:
                            assert g.R[X].zero()
                        Y=g.add('Y',y,[X])
                        a,b=g.w[X]*L,g.w[Y]*L
                        assert (a-mx(x,n,e)).zero() and (b-my(x,y,n,e)).zero()
                        assert my(z,front,n,e).b<0
                        res=[fmt(x),fmt(a),fmt(b)]
                        if mode=='late':
                            assert b.b<0 and [j for j,_,_ in g.warn]==[Y]
                        else:
                            g.check()
                            assert g.peak()[1].mag()<25000*D
                            assert g.R[Y].a>0
                            if mode=='freeX':
                                assert g.R[X].zero() and g.R[X].mag()<D//10**11
                            elif not e:
                                assert g.R[X].a>0
                            changes=[]
                            for i in range(X):
                                d=g.R[i]-old.R[i]
                                if not d.zero():
                                    changes.append([g.names[i],fmt(old.R[i]),fmt(d),fmt(g.R[i])])
                            assert len(changes)==6*n
                            res += [fmt(g.R[X]),fmt(g.R[Y]),fmt(g.peak()[1]),sorted(changes)]
                            if not delta:
                                ref=b
                            diff=b-ref
                            if not e:
                                assert diff.zero()
                            else:
                                assert (diff*delta).a>0
                            if mode=='short':
                                assert (diff-9*e*(2*(y-r)-e)).zero()
                            res.append(fmt(diff))
                        key=f'{mode}/{n}/{delta*on}'
                        assert raw.setdefault(key,res)==res
    return dict(z=fmt(z),short=fmt(short),front=fmt(front),masks=masks,
                index=index,rows=raw)

if __name__=='__main__':
    print(json.dumps(run(),sort_keys=True,ensure_ascii=False,separators=(',',':')))
