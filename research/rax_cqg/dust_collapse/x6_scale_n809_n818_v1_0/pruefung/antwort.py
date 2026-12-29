# SPDX-License-Identifier: Apache-2.0
"""N809–812. Full columns with outward rounding, independent of kontrolle.py."""
import sys
import json
from pathlib import Path
from copy import copy
from collections import Counter
from itertools import product, permutations, combinations
from math import comb
sys.path.insert(0, str(Path(__file__).resolve().parent))
from kern import Order, iv, D, A, L, B, r, q, ell, v, Q

DEL = Q(1,10000)
T = (r-9*q+32*ell-16*v)*Q(1,8)
U = T-r
M0 = A+2*B(T)
P = tuple(permutations(range(3)))
X = range(198,207)
probes = (0,63)+tuple(1<<i for i in range(6))+tuple((1<<i)|(8<<j) for i,j in product(range(3),repeat=2))


def close(x,y=0):
    a = iv(x)-y
    assert a.zero() and a.mag()<D//10**12, a


def matrices():
    rows = [t for t in product(range(4), repeat=3) if sum(t)==3]
    return [a+b+c for a,b,c in product(rows,repeat=3)
            if all(u+v+w==3 for u,v,w in zip(a,b,c))]


def cells(m):
    return [(n//3,n%3+3) for n,k in enumerate(m) for _ in range(k)]


class Base(Order):
    def __init__(self,mask):
        super().__init__()
        self.shift = [DEL*((mask>>i)&1) for i in range(6)]
        self.ds = iter(self.shift)
        self.stem(6)
        self.stem(6)
        self.check()
        self.ends = self.pins[0][1:]+self.pins[1][1:]
        assert len(self.t)==198 and next(self.ds,None) is None
        for i,t in zip(self.ends,self.shift):
            close(self.t[i],r+t)

    def add(self,name,time,*args,**kw):
        if name=='r':
            time += next(self.ds)
        return super().add(name,time,*args,**kw)


def column(a,b,h):
    t = T+Q(h,16)*(a+b)
    mass = M0-2*U*(a+b)+a*a+b*b-Q(h,16)*(a+b)**2
    return t,mass


def build(base,pairs,h):
    # Stems have been fully recomputed for each input. Interval objects are immutable here.
    o = copy(base)
    for key in ('t','past','R','names','w','warn'):
        setattr(o,key,getattr(base,key).copy())
    predicted = [iv(0) for i in range(6)]
    energy = base.S
    hits = []
    for i,j in pairs:
        a,b = base.shift[i],base.shift[j]
        n = int((a+b)/DEL)
        hits.append(n)
        t,mass = column(a,b,h)
        z = o.add('X',t,[o.ends[i],o.ends[j]],late=True,bridge=True)
        close(o.w[z]*L,mass)
        close(o.R[z],mass*(1-h)*(a+b))
        assert o.R[z].zero()==(h==1 or n==0)
        energy += 16-1024*o.w[z]**2
        for pos,dt in ((i,a),(j,b)):
            predicted[pos] += mass*(t-r-dt)
    o.check()
    close(o.S,energy)
    for p,y in zip(o.ends,predicted):
        close(o.R[p]-base.R[p],y)
    assert len(o.t)==207 and o.peak()[1].mag()<25000*D
    return o,tuple(hits)


def geometry(o,pairs,d):
    past = o.past
    H = Counter()
    for y,anc in enumerate(past):
        layers = Counter(sum(x in past[k] for k in anc) for x in anc)
        if y in X:
            assert len(anc)==64 and [layers[i] for i in range(4)]==[2,2,4,4]
        H.update(layers)
    assert sum(H.values())==4282 and 207-H[0]+9*H[1]-16*H[2]+8*H[3]==-377
    assert Counter(len(past[i]&past[j]) for i,j in combinations(X,2))==Counter({38:18+d,51:18-2*d,64:d})
    assert not any(a.intersection(X) for a in past)
    assert Counter(len((a|{i}).intersection(X)) for i,a in enumerate(past))=={0:198,1:9}
    # Reconstruct the two input columns from immediate predecessors.
    for y,ends in zip(X,pairs):
        assert past[y].intersection(o.ends)=={o.ends[i] for i in ends}
    return tuple(H[i] for i in range(max(H)+1))


def maps(base):
    for a,b,flip in product(P,P,(0,1)):
        f = list(range(198))
        for side,p in enumerate((a,b)):
            for start,width in ((59,6),(77,7)):
                for i,j in enumerate(p):
                    for n in range(width):
                        f[99*side+start+i*width+n]=99*side+start+j*width+n
        if flip:
            f = [(j+99)%198 for j in f]
        assert sorted(f)==list(range(198))
        for z,y in enumerate(f):
            assert {f[x] for x in base.past[z]}==base.past[y]
            close(base.t[z],base.t[y])
            close(base.w[z],base.w[y])
        g = tuple(base.ends.index(f[e]) for e in base.ends)
        masks = tuple(sum(1<<g[i] for i in range(6) if k>>i & 1) for k in probes)
        assert set(masks)==set(probes)
        yield g,masks


def main():
    space = matrices()
    assert len(set(space))==len(space)==55
    bases = {p:Base(p) for p in probes}
    renames = list(maps(bases[0]))
    outputs = {}
    hist = set()
    norms = 0
    dual = Counter()
    controls = Counter()
    clamp = Counter()
    common = {}
    for m in space:
        pairs = cells(m)
        d = sum(comb(n,2) for n in m)
        norms += sum(n*n for n in m)
        # The two local Jacobians are scalar multiples of this 9 x 6 incidence matrix.
        incidence = [[int(i in edge) for i in range(6)] for edge in pairs]
        assert all(sum(row)==2 for row in incidence)
        assert all(sum(row)==3 for row in zip(*incidence))
        gram = [sum(row[i]*row[j] for row in incidence) for i in range(3) for j in range(3,6)]
        assert tuple(gram)==m
        for h in (0,1):
            gamma = Q(h,16)*M0-2*U**2
            G = [gamma*n for n in gram]
            close(sum(x**2 for x in G),gamma**2*(9+2*d))
            for mask,base in bases.items():
                o,hits = build(base,pairs,h)
                if mask==0 and h:
                    hist.add(geometry(o,pairs,d))
                if mask in (0,63):
                    # Reactions at all old sites, action, time and weight are class-independent.
                    data = o.R+o.t+o.w+[o.S]
                    for x,y in zip(data,common.setdefault((h,mask),data)):
                        close(x,y)
                elif mask.bit_count()==1:
                    assert hits.count(1)==3 and hits.count(0)==6
                else:
                    i,j = [t for t in range(6) if mask>>t & 1]
                    n = hits.count(2)
                    assert n==m[i*3+j-3] and hits.count(1)==6-2*n
                    if h:
                        dual[n]+=1
                    # Polarize the finite weight change by subtracting both single inputs.
                    w = lambda s: sum(outputs[m,h,s][1])
                    close((sum(o.w[198:])-w(1<<i)-w(1<<j)+w(0))*L,-Q(h,8)*n*DEL**2)
                clamp[h]+=sum(not z.zero() for z in o.R[198:])
                outputs[m,h,mask] = (hits,o.w[198:])
    assert len(hist)==1
    for m in space:
        orbit = set()
        for g,masks in renames:
            image = [tuple(sorted([g[i],g[j]])) for i,j in cells(m)]
            other = tuple(image.count((i,j)) for i in range(3) for j in range(3,6))
            orbit.add(other)
            order = sorted(range(9),key=image.__getitem__)
            for h,p in product((0,1),range(len(probes))):
                a,b = outputs[m,h,probes[p]]
                aa,bb = outputs[other,h,masks[p]]
                assert tuple(a[k] for k in order)==aa
                for i,k in enumerate(order):
                    close(b[k],bb[i])
        controls[''.join(map(str,min(orbit)))]+=1
    assert len(controls)==5
    assert (M0*Q(1,16)-2*U**2).inside('1.18297402','1.18297403')
    result = dict(matrices=len(space),kernels=len(outputs),probes=len(probes),maps=len(renames),
                  transports=len(renames)*len(outputs),orbits=controls,histogram=hist.pop(),
                  sum_norm2=norms,double_hits=dual,nonzero_X_residuals=dict(clamp),
                  delta=str(DEL),inclusive_X=[198,9,0],driven_readout='UNDEFINED')
    for h,name in enumerate(('held','stationary')):
        t,mass = column(DEL,DEL,h)
        result[name] = dict(gamma=(Q(h,16)*M0-2*U**2).dec(12),
                            time=T.dec(12),weight=(M0*(1/L)).dec(12),
                            change_time=(t-T).dec(12),change_weight=((mass-M0)*(1/L)).dec(15),
                            dweight=(-2*U*(1/L)).dec(12),
                            change_reaction=(3*(mass*(t-r-DEL)-M0*U)).dec(12))
    return result


if __name__=='__main__':
    print(json.dumps(main(),sort_keys=True,indent=2))
