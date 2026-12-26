# SPDX-License-Identifier: Apache-2.0
"""N36. Reduced, unmarked sector. Coordinates u=t/h, G=F/h², j=J/h."""
from fractions import Fraction as Q
from collections import Counter
from math import comb

K = (1, -9, 16, -8)
def setup(a, b, offsets=None):
    if offsets is None:
        offsets = [8]*(a+b)
    u = [0,17,32,48,56,8,17,32,48,56] + [56+x for x in offsets]
    w = [Q(1,8)]*10 + [Q(1,4*a)]*a + [Q(1,4*b)]*b
    past = [set()] + [set(range(i)) for i in range(1,5)]
    past += [{0} | set(range(5,i)) for i in range(5,10)]
    past += [past[4] | {4} for _ in range(a)]
    past += [past[9] | {9} for _ in range(b)]
    return u, w, past

def extend(prefix, parents, end):
    u,w,past = prefix
    return u+[end], w+[Q(1,8)], past+[set(parents).union(*(past[p] for p in parents))]

def calc(u,w,past):
    j = [Q(0)]*len(u)
    g = [3528]*len(u)
    D = len(u)
    for y,py in enumerate(past):
        for x in py:
            assert u[y]>u[x]
            n = sum(x in past[z] for z in py)
            if n>=len(K):
                continue
            d = u[y]-u[x]
            D -= K[n]
            g[y] += K[n]*d*d
            f = K[n]*d*w[y]
            j[x] += f
            j[y] -= f
    return j,g,D,sum(x*y for x,y in zip(w,g))

def compare(state,n):
    u,w,_ = state
    j,g,D,S = calc(*state)
    old,_,d,s = calc(*(x[:n] for x in state))
    r = [x-y for x,y in zip(j,old)]
    assert sum(r) + sum(j[n:]) == 0
    assert sum(x*y for x,y in zip(r+j[n:],u)) == sum(w[i]*(3528-g[i]) for i in range(n,len(u)))
    if not any(g[n:]+j[n:]):
        L = max(u[:n])-min(u[:n])
        assert sum(map(abs,r))*L >= 2*3528*sum(w[n:])
    return r,j[n:],g[n:],D-d,S-s

R = [0,-94,128,-36,2,0,-94,128,-36,2]
def check(state):
    r,j,g,d,s = compare(state,10)
    assert r==R and not any(j+g) and d==len(j) and s==0
    return sum(len(p)==5 for p in state[2][10:])

def controls():
    total = 0
    ok = 0
    for m in range(2,9):
        signatures = set()
        for a in range(1,m):
            b = m-a
            state = setup(a,b)
            signatures.add(check(state))
            for k in range(a+1):
                for l in range(b+1):
                    if k+l==0:
                        continue
                    parents = list(range(10,10+k))+list(range(10+a,10+a+l))
                    c = Counter()
                    for i in parents:
                        c[64]+=1
                    for n,arm in [(k,[56,48,32,17]), (l,[56,48,32,17,8])]:
                        if n:
                            for t,q in zip(arm,K[n:]):
                                c[t]+=q
                    A = sum(c.values())
                    B = sum(t*z for t,z in c.items())
                    C = 3528+sum(t*t*z for t,z in c.items())
                    r,j,g,_,_ = compare(extend(state,parents,72),10+m)
                    assert all(r[i]==1 for i in parents)
                    assert g==[A*72**2-2*B*72+C] and j==[Q(B-72*A,8)]
                    count = comb(a,k)*comb(b,l)
                    total += count
                    valid = (A*C==B*B and Q(B,A)>64) if A else (B==C==0)
                    ok += count*valid
        assert signatures==set(range(1,m))
    assert (total,ok)==(3048,0)
    print("N32 splits 28 | N35 labelled choices",total,"free",ok)
    assert Q(3528*5+512*3,3528-512)==Q(2397,377)
    print("synchronous mixed case k =",Q(2397,377),"noninteger")
    x = [Q(z) for z in (8,8,8,2,2,2,2,2,38)]
    assert sum(x)==72 and sum(z*z for z in x)==1656
    state = setup(3,6,x)
    check(state)
    check(setup(3,6))
    def second(t):
        return compare(extend(state,range(10,19),t),19)
    r,j,g,_,_ = second(128)
    assert r[:10]==[0,0,0,0,-72,0,0,0,0,0] and min(r[10:])>0
    assert sum(r[10:])==72 and j==g==[0]
    print("asynchronous 3+6 | u=128 | G=j=0 | old j shifts",*r)
    assert second(129)[1:3]==([Q(-1,8)],[1])
    state[0][10]+=1
    r,j,g,_,_ = compare(state,10)
    assert r!=R and not any(j+g)
    assert second(128)[1]!=[0]
    print("time controls ok | P3 HOLD")

if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    controls()
