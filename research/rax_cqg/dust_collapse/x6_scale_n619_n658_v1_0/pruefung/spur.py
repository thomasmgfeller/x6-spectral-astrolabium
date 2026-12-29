# SPDX-License-Identifier: Apache-2.0
"""N649–658. Full and incomplete causal records."""
import json
import sys
from pathlib import Path
from itertools import combinations
sys.path.insert(0, str(Path(__file__).resolve().parent))
from kern import A, L, C, D, Q, Order, iv, root, r, q, ell, v, B

x = (r-9*q+32*ell-16*v)*Q(1, 8)
m = A+2*B(x)
def polynomial(degrees, j):
    # Count intermediate events on each arm, independent of Order.
    a, b, c = sum(degrees)//2, iv(0), iv(A)
    for n in [i for i in degrees if i] + [0]*j:
        for u,t in zip((0,1,2,2,3,3), (r,q,ell,ell,v,v)):
            if n+u < 4:
                f = C[n+u]
                a += f
                if n:
                    b += f*(x-t)
                c += f*(x-t)**2
    return a,b,c

def census():
    rows = []
    for k in range(1,112):
        ns = [(k+2-i)//3 for i in range(3)]*2
        for j in range(ns.count(0)+1):
            a,b,c = polynomial(ns,j)
            if k >= 12:
                assert a == k and b.mag() == 0 and (c-A).zero()
                reason = 'shielded'
            elif a*b.a>0 and a*b.b>0:
                reason = 'same_sign'
            else:
                assert a and (b*a).b<0
                minimum = c-b**2*Q(1,a)
                assert minimum.b<0
                reason = 'negative_mass'
            rows.append([k,j,ns,a,b.dec(),c.dec(),reason])
    return rows

def sample(n, move, read=True):
    # AA BB CC AA [BB]. The reader receives only AA BB AA and both C arms.
    a,b,c = polynomial([2,1,0]*2,2)
    assert a==17
    def lag(h):
        return (3*h-b)*Q(1,a)
    def mass(h):
        return c+3*h**2-(b-3*h)**2*Q(1,a)
    def balance(h):
        return 16*(m+16*h**2)*h-mass(h)*(lag(h)-h)
    assert mass(iv(0)).b < L*D and mass(iv("0.05")).a>0 and lag(iv("0.05")).a> D//20
    assert (m+16*iv("0.05")**2).b<L*D
    h = root(balance,0,'0.05',18) if move else iv(0)
    d = lag(h)
    assert d.a>h.b and mass(h).inside(0,L)
    g = Order()
    g.stem(6)
    g.stem(6)
    g.check()
    old = g.R.copy()
    xs = []
    seen = (0,1,3)
    path = []
    for i in range(n):
        xs.append(g.add('X',x+(h if i in seen else 0),[p[i%3+1] for p in g.pins],bridge=True))
        g.check()
        assert all(g.R[z] is old[z] for z in g.held+g.targets+[98,197])
        assert g.peak()[1].mag()<25000*D
        path.append([g.R[z].dec() for z in xs])
    prior = g.R.copy()
    if read:
        z = g.add('Z',x+d,[xs[i] for i in seen]+[p[3] for p in g.pins],bridge=True)
        g.check()
        assert all(g.R[i] is old[i] for i in g.held+g.targets+[98,197])
        assert (g.w[z]*L-mass(h)).zero() and g.R[z].zero()
        assert g.peak()[1].mag()<25000*D
        assert [i for i,u in enumerate(xs) if u in g.past[z]] == list(seen)
        for i,u in enumerate(xs):
            if i in seen:
                assert (g.R[u]+balance(h)).zero()
                assert g.R[u].zero() if move else g.R[u].a>0
            else:
                assert g.R[u].zero()
        # Compare past as a labelled induced order with times and weights.
        obs = [[i,sorted(g.past[i]),g.t[i].dec(),g.w[i].dec()] for i in sorted(g.past[z])]
    else:
        obs = []
    return dict(n=n,retimed=move,history=path,h=h.dec(),d=d.dec(),y=(x+d).dec(),
                massZ=mass(h).dec() if read else None,
                peak=g.peak()[1].dec(), past=obs,
                changes=[[i,g.names[i],prior[i].dec(),g.R[i].dec()] for i in range(len(prior))
                         if prior[i] is not g.R[i]],final=[z.dec() for z in g.R[198:]])

def main():
    rows = census()
    samples = []
    for move in (False,True):
        pair = [sample(n,move) for n in (4,5)]
        assert pair[0]['past']==pair[1]['past']
        samples.extend(pair)
    # Same next proposal BB, different votes. Both input sequences obey N616.
    for n in (4,5):
        uses=[0,0,0]
        for step in range(n):
            assert uses[step%3]==min(uses)
            uses[step%3]+=1
        assert (uses[1]==min(uses)) == (n==4)
    # Independent check of the disjoint versus repeated actuator penalty.
    increments = [m*(x-r),-9*m*(x-q),16*m*(x-ell),-8*m*(x-v)]
    beta = sum(z**2*n for z,n in zip(increments,(1,1,2,2)))*Q(1,10**6)
    assert beta.inside('1.69612','1.69613')
    assert sum(len(list(combinations(range(3),i)))**2 for i in (1,2,3))*37+1==704
    print(json.dumps(dict(census=rows,examples=samples,control=sample(4,False,False),
                          beta=beta.dec()),sort_keys=True,indent=1))

if __name__ == '__main__':
    main()
