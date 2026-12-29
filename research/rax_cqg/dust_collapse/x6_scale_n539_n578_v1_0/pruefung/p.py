# SPDX-License-Identifier: Apache-2.0
"""N539–548. Extend all 45 fixed preparations by a single antichain."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, product
import sys, json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from kern import I, A, C, D, L, Order, Q, iv, ell, v, q, root, side

r = Q(5,2)
P = side(6)
s = (r-9*q+32*ell-16*v)*Q(1,8)

class Pair(Order):
    def add(self,name,time,*args,**kwargs):
        return super().add(name,r if name=='r' else time,*args,**kwargs)

def times(j):
    # N511–514 at zero perturbation. Recompute for both numbers of extra parents.
    def xy(d):
        return s+d, s+(2*(9*(s-r)+16*(q-ell))+d)*Q(1,8*j-17)
    def f(d):
        x,y=xy(d)
        def B(t):
            return (t-r)**2-9*(t-q)**2+32*(t-ell)**2-16*(t-v)**2
        mx=A+2*B(x)
        my=A+(y-x)**2+2*(-9*(y-r)**2+16*(y-q)**2-16*(y-ell)**2)+j*B(y)
        return 16*d*mx-(y-x)*my
    return xy(root(f,0,'0.05',16))

def subsets(items):
    for n in range(len(items)+1):
        yield from combinations(items,n)

@lru_cache(None)
def coefficients(data):
    c,b,a=iv(A),iv(0),0
    for z,lo,hi in data:
        t=I(lo,hi)
        c+=z*(P-t)**2
        b+=z*(P-t)
        a+=z
    return c,b,a

def column(g,parents):
    ancestors=set(parents).union(*(g.past[k] for k in parents))
    mask=sum(1<<i for i in ancestors)
    active={i:C[m] for i in ancestors if (m:=(mask & future[i]).bit_count())<4}
    if set(g.targets).intersection(active) and not maximal.issuperset(parents):
        return active,None,None,None
    data=tuple(sorted((z,g.t[i].a,g.t[i].b) for i,z in active.items()))
    return active,*coefficients(data)

times_j={j:times(j) for j in (3,4)}
max_cases=Counter()
classes=Counter()
max_coeff=[-10**9*D]*3
witnesses={}
for ia,ib,j in product(range(3),range(3),(3,4)):
    for extra in combinations([i for i in range(6) if i not in (ia,3+ib)],j):
        g=Pair()
        for _ in range(2):
            g.stem(6)
        ps=[pins[0] for pins in g.pins]
        rs=[i for pins in g.pins for i in pins[1:]]
        x,y=times_j[j]
        X=g.add('X',x,[rs[ia],rs[3+ib]])
        Y=g.add('Y',y,[X]+[rs[k] for k in extra])
        g.check()
        assert (X,Y)==(198,199) and g.peak()[1].mag()<25000*D
        assert all(g.R[i].zero() and g.R[i].mag()<D//10**10 for i in (X,Y))
        assert all((g.t[p]-P).zero() and g.R[p].inside(-5658,-5657) for p in ps)
        maximal=set(range(200)).difference(*g.past)
        held=set(g.held)
        assert len(held & maximal)==24 and all(g.names[i]=='g0' for i in held & maximal)
        future=[sum(1<<k for k,S in enumerate(g.past) if i in S) for i in range(200)]
        pool=ps+rs+[X,Y]
        assert maximal-held==set(pool)&maximal and len(maximal-held)==7-j
        for parents in subsets(pool):
            if not parents: continue
            if any(g.past[i].intersection(parents) for i in parents): continue
            if not set(parents).intersection(ps):
                anc=set(parents).union(*(g.past[k] for k in parents))
                mask=sum(1<<i for i in anc)
                assert all((future[i]&mask).bit_count()>=4 for i in anc.intersection(g.targets))
                continue
            active,c,b,a=column(g,parents)
            if maximal.issuperset(parents):
                max_cases[j]+=1
                assert c.b< -79*D and b.b< -39*D and a<=-9
                max_coeff=[max(i,k) for i,k in zip(max_coeff,(c.b,b.b,a*D))]
            assert not held.intersection(active)
            hit=set(g.targets).intersection(active)
            assert all(g.names[i]=='e' and active[i]==-9 for i in hit)
            if hit:
                name='target'
            elif Y in parents:
                assert c.b<0 and b.b<0 and a<0
                name='Y'
            elif X in parents:
                if len(set(rs).intersection(parents))==2:
                    assert a==0 and b.b<0 and c.a>0
                    name='X_down'
                else:
                    assert b.a>0 and a>0 and c.a>0
                    name='X_up'
            else:
                assert b.a>0 and a>0 and c.a>0
                name='r'
            classes[name]+=1
            if name not in witnesses and c is not None:
                witnesses[name]=dict(X=[rs[ia],rs[3+ib]],extra=[rs[k] for k in extra],
                                     parents=parents,c=c.dec(8),b=b.dec(8),a=a)
assert max_cases=={3:432,4:54}
assert classes==dict(target=9702,Y=171,X_down=90,X_up=315,r=765)
# Direct check on the last j=4 graph. Restore access to the old r.
before=g.R.copy()
z=g.add("z",P+Q(1,10),g.pins[0])
g.check()
assert g.peak()[1].mag()<25000*D
assert g.R[z].b<0 and (g.R[98]-before[98]).a>0 and g.R[98].b<0
assert all(g.R[i] is before[i] for i in [X,Y,*g.targets,*g.held])
probe=dict(m=(L*g.w[z]).dec(8),Rp=g.R[98].dec(8),Rz=g.R[z].dec(8))
print(json.dumps(dict(probe=probe,max_cases=max_cases,upper=[str(Q(i,D)) for i in max_coeff],classes=classes,
                      witnesses=witnesses),sort_keys=True))
