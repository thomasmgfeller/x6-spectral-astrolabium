# SPDX-License-Identifier: Apache-2.0
"""N83. Exact fork and relay test. No imported model code."""
from itertools import product
from fractions import Fraction as Q
from collections import Counter

# T = 4 t. Entry 13 for Z uses T_Z = 12 + u.
T = [-5,0,4,8,12,16,16,20,20,24,24,28,28,12]
F, Z = 4, 13
A, B = (5,7,9,11), (6,8,10,12)
edges = [(i,j) for a,b in ((A,B),(B,A)) for i in a for j in b if T[i]<T[j]]
assert len(edges)==12

def chains():
    p = [set(range(min(i,5))) for i in range(13)]
    for arm in (A,B):
        for k,j in enumerate(arm):
            p[j].update(arm[:k])
    return p

def transitive(p):
    return all(p[i]<=ps for ps in p for i in ps)

def orders():
    for m in range(4096):
        p = chains()
        for k,(i,j) in enumerate(edges):
            if m>>k&1:
                p[j].add(i)
        if transitive(p):
            yield p

def inserts(p):
    for a,b in product(range(4),repeat=2):
        g = max(a,b)
        for c,d in product(range(g,5),repeat=2):
            q = [s.copy() for s in p]+[set(range(5)) | set(A[:a]+B[:b])]
            for j in A[c:]+B[d:]:
                q[j].add(Z)
            if transitive(q):
                yield q,g

def polys(q):
    # Ascending coefficients for rescaled reactions and weights
    result = {F:[0]*4, Z:[0]*4}
    ws = []
    for j in range(F,len(q)):
        ps = q[j]
        w = [137*8,0,0]
        row = []
        for i in ps:
            f = (1,-9,16,-8,0)[min(4,sum(i in q[l] for l in ps))]
            x,y = T[j]-T[i],int(j==Z)-int(i==Z)
            w[0] += f*x*x
            w[1] += 2*f*x*y
            w[2] += f*y*y
            row.append((i,f*x,f*y))
        for k,r in result.items():
            a = sum(((i==k)-(j==k))*x for i,x,y in row)
            b = sum(((i==k)-(j==k))*y for i,x,y in row)
            for l,v in enumerate(w):
                r[l] += a*v
                r[l+1] += b*v
        ws.append(w)
    return result[F],result[Z],ws

def crosscheck(q,r,h):
    # Independent evaluations via the mixed action difference at frozen weights.
    # Use future sets for the intervals, doubled negative quadratic action.
    future=[{j for j in range(14) if i in q[j]} for i in range(14)]
    links=[(i,j,(1,-9,16,-8)[m]) for i in range(14) for j in future[i]
           if j>=F and (m:=len(future[i]&q[j]))<4]
    for u in (0,1,2,3):
        s=T[:]
        s[Z]+=u
        w=[1096]*14
        for i,j,c in links:
            w[j]+=c*(s[j]-s[i])**2
        for k,poly in ((F,r),(Z,h)):
            plus=minus=0
            for i,j,c in links:
                if k!=i and k!=j:
                    continue
                d=s[j]-s[i]
                e=(j==k)-(i==k)
                plus-=c*w[j]*(d+e)**2
                minus-=c*w[j]*(d-e)**2
            assert plus-minus==4*val(poly,u)

def gcd(a,b):
    a,b = a[:],b[:]
    while a and not a[-1]:
        a.pop()
    while b and not b[-1]:
        b.pop()
    while b:
        while len(a)>=len(b):
            c = [0]*(len(a)-len(b))+b
            a = [x*b[-1]-y*a[-1] for x,y in zip(a,c)]
            while a and not a[-1]:
                a.pop()
        a,b = b,a
    return a

def val(p,x):
    return sum(c*x**i for i,c in enumerate(p))

def histories(p,done):
    if len(done)==len(p):
        yield done
    for j,past in enumerate(p):
        if j not in done and past<=set(done):
            yield from histories(p,done+[j])

def replay(seq,parents):
    # Reconstruct from direct links only, with arbitrary topological labelling.
    old = {}
    for j in seq:
        old[j] = set(parents[j]).union(*(old[k] for k in parents[j]))
    return [old[j] for j in range(len(seq))]

def proposal(z,x,y):
    parents = [set()]+[{j-1} for j in range(1,5)]
    parents += [{Z if z else F} for _ in (A,B)]+[{j-2} for j in range(7,13)]
    if z:
        parents.append({F})
    if x:
        parents[B[-1]].add(A[0])
    if y:
        parents[A[-1]].add(B[0])
    return parents

def probabilities():
    cases = {}
    for z,x,y in product(range(2),repeat=3):
        links = proposal(z,x,y)
        seq = list(range(5))+([Z] if z else [])+list(range(5,13))
        p = replay(seq,links)
        assert transitive(p)
        r,h,ws = polys(p)
        assert all(0<531*val(w,2)<137*8*4096 for w in ws)
        n = 0
        for order in histories(p,list(range(5))):
            assert replay(order,links)==p
            n += 1
        cases[z,x,y] = (n,val(r,2),val(h,2))
        if z and x and y:
            example(r,h,ws)
    for k,(n,a,b) in cases.items():
        z,x,y = k
        assert (n,a,b)==cases[z,y,x]
        assert n==70-x-y
        assert (a==0)==(not any(k))
        print('relay, cross AB, BA',k,'extensions, F, Z (scaled)',(n,a,b))
    assert sum(v[0] for v in cases.values())==552
    assert sum(Q(1,8) for k in cases)==1
    print('mass both contacts',Q(2,8),'vs uniform on decorated extensions',Q(136,552))

def example(r,h,ws):
    assert r==[-273792,111992,-5456,0]
    assert h==[599456,-216640,22344,-676]
    lo,hi = Q(2836798,10**6),Q(2836799,10**6)
    assert val(r,lo)<0<val(r,hi)
    def bounds(p):
        terms = [sorted((v*lo**i,v*hi**i)) for i,v in enumerate(p)]
        return [sum(c) for c in zip(*terms)]
    for w in ws:
        a,b = bounds(w)
        assert 0<531*a<=531*b<137*8*4096
    a,b = bounds(h)
    assert Q(4414,1000)<a*Q(531,137*32*4096)<=b*Q(531,137*32*4096)<Q(4415,1000)
    print('F zero at u between',lo,hi,'model R_Z between 4.414 and 4.415')

assert __debug__
assert gcd([1,0,-1],[1,-1])==[1,-1]
probabilities()
n=m=0
counts=Counter()
for p in orders():
    n+=1
    if A[0] not in p[B[-1]] or B[0] not in p[A[-1]]:
        continue
    m+=1
    for q,g in inserts(p):
        r,h,_=polys(q)
        crosscheck(q,r,h)
        assert len(gcd(r,h))==1
        counts[g]+=1
assert (n,m)==(196,169)
assert counts=={0:3003,1:4971,2:3685,3:2016}
print('orders',n,'both contacts',m,'by max(a,b)',sorted(counts.items()))
print('PASS N83 | 552 histories |',sum(counts.values()),'coprime pairs | finite cut')
