# SPDX-License-Identifier: Apache-2.0
"""N829–832. Integer profile counts and exact signs, no iteration over roots."""
from collections import Counter
from itertools import combinations, permutations, product
from math import comb
from fractions import Fraction as F
import kern as k


def one_site():
    # Recheck N823, using the enclosing intervals of the original preparation.
    T = (k.r - 9*k.q + 32*k.ell - 16*k.v)*F(1,8)
    u1 = -9*(T-k.r)+16*(k.ell-k.q)
    u2 = 16*(T-k.r)-8*(T-k.q)
    uq = T-k.q-18*(T-k.ell)+32*(T-k.v)
    left = []
    total = 0
    for s in range(3):
        for i in range(3+s):
            for j in range(3+s-i):
                total += 1
                a = -34+26*s+15*i+8*j
                b = (4-2*s)*u1+s*u2+i*uq
                if not ((a <= 0 and b.b < 0) or (a >= 2 and b.a > 0)):
                    left.append([s,i,j])
    assert total == 31 and left == [[0,2,0],[1,0,2],[1,0,3]]
    assert len({(i,j) for s,i,j in left}) == len(left)
    return left


def matrices():
    rows = [z for z in product(range(4), repeat=3) if sum(z)==3]
    for a,b in product(rows,repeat=2):
        c = tuple(3-i-j for i,j in zip(a,b))
        if min(c)>=0:
            yield tuple((i,j+3) for i,row in enumerate((a,b,c))
                        for j,n in enumerate(row) for _ in range(n))


def overlap(a,b):
    return len(set(a)&set(b))


def population():
    ms=set(matrices())
    assert len(ms)==55
    counts=Counter()
    examples={}
    labels=Counter()
    for m in sorted(ms):
        assert Counter(i for pair in m for i in pair)==Counter({i:3 for i in range(6)})
        d=sum(comb(v,2) for v in Counter(m).values())
        c=Counter()
        for i,j in combinations(range(9),2):
            a,b=m[i],m[j]
            s=overlap(a,b)
            c[s]+=1
            examples.setdefault(s,(m,i,j))
            labels[a,b]+=1
            labels[b,a]+=1
        assert [c[t] for t in range(3)] == [18+d,18-2*d,d]
        counts.update(c)
    assert [counts[s] for s in range(3)] == [1206,558,216]
    # Branch permutations and stem exchange transport the ordered inputs.
    # A copy permutation acts within a fibre with equal parent pairs.
    o=k.Order()
    o.stem(6)
    o.stem(6)
    pins=[i for group in o.pins for i in group[1:]]
    perms = list(permutations(range(3)))
    for p,q,swap in product(perms,perms,(False,True)):
        def tr(pair):
            i,j=pair
            return (q[j-3],p[i]+3) if swap else (p[i],q[j-3]+3)
        lift=list(range(198))
        for side,perm in enumerate((p,q)):
            for start,width in ((59,6),(77,7)):
                for i,j in enumerate(perm):
                    for h in range(width):
                        lift[99*side+start+i*width+h]=99*side+start+j*width+h
        if swap:
            lift=[(i+99)%198 for i in lift]
        assert sorted(lift)==list(range(198))
        for i,j in enumerate(lift):
            assert {lift[t] for t in o.past[i]}==o.past[j]
            assert (o.t[i]-o.t[j]).zero() and (o.w[i]-o.w[j]).zero()
        for a,b in labels:
            for pair in (a,b):
                assert {lift[pins[t]] for t in pair}=={pins[t] for t in tr(pair)}
        assert {tuple(sorted(map(tr,m))) for m in ms}==ms
        assert {(tr(a),tr(b)):n for (a,b),n in labels.items()}==dict(labels)
        assert all(overlap(tr(a),tr(b))==overlap(a,b) for a,b in labels)
    assert sum(labels.values())==3960 and len(labels)==81
    return counts,examples


def graph(case, s, sample):
    # Unequal test clocks. These probe the implementation, not equilibria.
    m,i,j=sample
    o=k.Order()
    o.stem(6)
    o.stem(6)
    pins=[a for row in o.pins for a in row[1:]]
    p0=[o.R[98],o.R[197]]
    T=(k.r-9*k.q+32*k.ell-16*k.v)*F(1,8)
    x=[T+F(1,50),T-F(1,100)]
    u,v=T+F(1,10),T+F(1,5)
    for h,(a,b) in enumerate(m):
        t=x[0] if h==i else x[1] if h==j else T
        o.add('X',t,[pins[a],pins[b]],late=True,bridge=True)
    X=[198+i,198+j]
    A=case=='A'
    U=o.add('U',u,X if A else X[:1],late=True,bridge=True)
    V=o.add('V',v,[U] if A else [U,X[1]],late=True,bridge=True)
    assert (U,V)==(207,208) and len(o.held)==118 and len(o.targets)==36
    assert o.R[98] is p0[0] and o.R[197] is p0[1]
    assert all(o.R[t].zero() for t in set(range(198,207))-set(X))
    assert all(o.R[a] is b for a,b in zip(o.held,o.base,strict=True))
    assert all(o.R[q].zero() for q in o.targets)
    assert sum(o.R).zero()
    def column(t):
        raw=Counter()
        for a in o.past[t]:
            n=sum(a in o.past[b] for b in o.past[t])
            if n<4:
                raw[n,o.names[a]]+=1
        return sorted((n,name,c) for (n,name),c in raw.items())
    def power(z,p):
        return z if p==1 else z*z
    def H(n,t,p):
        return sum(c*l*power(t-a,p) for c,(a,l) in zip(k.C[n:],[(k.r,1),(k.q,1),(k.ell,2),(k.v,2)]))
    d,e=((1,1),(-9,-9)) if A else ((1,0),(-9,1))
    def terms(p):
        su=(4-2*s)*H(1,u,p)+s*H(2,u,p) if A else 2*H(1,u,p)
        sv=(4-2*s)*H(2,v,p)+s*H(3,v,p) if A else (2-s)*(H(1,v,p)+H(2,v,p))+s*H(3,v,p)
        return (su+sum(c*power(u-t,p) for c,t in zip(d,x)),
                sv+power(v-u,p)+sum(c*power(v-t,p) for c,t in zip(e,x)))
    fu,fv=terms(1)
    mu,mv=[z+k.A for z in terms(2)]
    def matches(a,b):
        assert (a-b).zero() and (a-b).mag()<k.D//10**14
    matches(mu,o.w[U]*k.L)
    matches(mv,o.w[V]*k.L)
    matches(-mu*fu+mv*(v-u),o.R[U])
    matches(-mv*fv,o.R[V])
    for a,t,c,g in zip(X,x,d,e):
        mx=k.A+2*H(0,t,2)
        matches(mx,k.L*o.w[a])
        matches(-16*mx*(t-T)+c*mu*(u-t)+g*mv*(v-t),o.R[a])
    # Analytic certificate, applicable to EVERY allowed clock, not just the probe.
    assert k.ell.b<k.q*k.D<k.r*k.D
    if A and s==2:
        where, bound='V',1-2*8
    else:
        where, bound='U',sum(d)-9*(4-2*s if A else 2)+8*(s if A else 0)
    assert bound<0
    return dict(U=column(U),V=column(V),site=where,upper=bound)


def run():
    counts,examples=population()
    cases,profiles={},{}
    for case,s in product('AB',range(3)):
        name=case+str(s)
        cases[name]=counts[s]*(1 if case=='A' else 2)
        profiles[name]=graph(case,s,examples[s])
    return dict(N829=one_site(),cases=cases,profiles=profiles,actions=72,
                total=sum(cases.values()),admissible=0,stationary_peak=None)


def check(a,b):
    assert a['cases']==b['cases'] and a['total']==5940
    for name, profile in a['profiles'].items():
        other=b['profiles'][name]
        assert all(tuple(profile[site])==tuple(other[site]) for site in 'UV')
        bounds=dict(other['negative'])
        assert bounds[profile['site']][0]==profile['upper']
