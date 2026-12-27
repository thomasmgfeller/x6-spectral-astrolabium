# SPDX-License-Identifier: Apache-2.0
"""N90/91. Differentiate the reduced action. Exact arithmetic throughout."""
from fractions import Fraction as Q
from itertools import combinations_with_replacement
from math import comb

assert __debug__
z = Q(1062, 137)
k = z / 4096
C = (1, -9, 16, -8)
L = [Q(-5, 4), Q(0), Q(1), Q(2)]

def sites(arms, u, eps):
    """Each column sees just its own ancestral chain. F occurs once."""
    stem = L + [3+u]
    yield stem
    for n in arms:
        for j in range(1, n+1):
            line = stem + list(range(4, 4+j))
            if j==4:
                line[-1] += eps
            yield line

def reduced(arms, u, eps=Q()):
    energy, weights = Q(), []
    for line in sites(arms, u, eps):
        D = sum(c*(line[-1]-t)**2 for c,t in zip(C, reversed(line[:-1])))
        w = Q(1, 8) + (19+z*D)/4096
        assert 2048*(w-Q(1,8)) == (19+z*D)/2
        weights.append(w)
        energy += 1024*(w-Q(1,8))**2 - w*(19+z*D)/2
    return energy / (z*k), weights

def cubic(arms, eps=Q()):
    # Quartic interpolation of S/(zk) at 0, +-1, +-2. Off-domain
    # evaluations are purely polynomial, with no order change.
    a,b,c,d,e = (reduced(arms,Q(i),eps)[0] for i in range(-2,3))
    even1, even2 = (b+d)/2-c, (a+e)/2-c
    odd1, odd2 = (d-b)/2, (e-a)/4
    t4, t3 = (even2-4*even1)/12, (odd2-odd1)/3
    t2, t1 = even1-t4, odd1-t3
    return t1, 2*t2, 3*t3, 4*t4

def transformed(p):
    # Ascending coefficients of (1+x)^3 f((x-1)/(x+1)).
    out = [Q()]*4
    for i,coef in enumerate(p):
        for j in range(i+1):
            for h in range(4-i):
                out[j+h] += coef * comb(i,j) * (-1)**(i-j) * comb(3-i,h)
    return out

def bracket(arms, p, eps=Q()):
    r = transformed(p)
    if max(arms,default=0) <= 1:
        assert min(r)>0
        return None
    assert r[0]>0>r[3] and all(r)
    assert sum(a*b<0 for a,b in zip(r,r[1:])) == 1
    def f(t):
        return sum(v*t**i for i,v in enumerate(p))
    a,b = Q(-1),Q(1)
    for _ in range(58):
        h = (a+b)/2
        if f(h)>0:
            a=h
        else:
            b=h
    assert b-a < Q(1,10**16) and f(a)>0>=f(b)
    # Every weight is monotonic on (-1,1), verified from vertices.
    left, middle, right = [reduced(arms,t,eps)[1] for t in (-Q(1),Q(0),Q(1))]
    for l,m,r in zip(left,middle,right):
        assert abs(r-l) >= 2*abs(r+l-2*m)
    for t in [a,b]:
        assert all(0<w<1 for w in reduced(arms,t,eps)[1])
    return a,b

forms = [s for m in range(1,4) for s in combinations_with_replacement(range(1,5),m)]
roots = {}
print('arm lengths | lower and upper bounds of u times 10^12')
for s in forms:
    p = cubic(s)
    root = bracket(s,p)
    if not root:
        print(s,'no solution')
        continue
    roots[s] = root
    print(s,root[0]*10**12//1,root[1]*10**12//1+1)
    # Exercise fifth and sixth levels. Only F is a free time.
    for j,n in enumerate(s):
        if n==4:
            for count in (5,6):
                assert cubic(s[:j]+(count,)+s[j+1:])==p
assert len(forms)==34 and len(roots)==31
assert bracket((),cubic(())) is None
assert cubic((4,4))[0] == 0
edges=set()
for s,(a,b) in roots.items():
    for j,n in enumerate(s):
        if n<4:
            target = tuple(sorted(s[:j]+(n+1,)+s[j+1:]))
            lo,hi = roots[target]
            assert (lo>b if C[n]>0 else hi<a)
            edges.add((s,target))
print('one-event extensions between solvable shapes',len(edges))
gap = roots[3,3][0] - roots[2,4][1]
assert gap/2 > Q(2155,10000)
assert roots[4,][0]-roots[4,4,4][1] > Q(9035,10**6)

# Same full order, both final times move by eps.
target = tuple((l+r)/2 for l,r in zip(roots[4,],roots[4,4,4]))
assert Q(22634258,10**10)<target[0]<target[1]<Q(22634259,10**10)
for eps in [Q(-1,20), Q(-497,10000), Q(-493,10000), Q(0), Q(1,20)]:
    p = cubic((4,4),eps)
    assert p == (-664*eps+32*eps**2,
                 -14630-16*eps*(130+16*eps),
                 7122+384*eps, -804)
    a,b=bracket((4,4),p,eps)
    print('terminal shift',eps,'bounds times 10^12',a*10**12//1,b*10**12//1+1)
    if eps==Q(-497,10000): assert a>target[1]
    if eps==Q(-493,10000): assert b<target[0]
print('PASS N90/91 | 31 unique, 3 impossible | worst error > 0.2155 | terminal control')
