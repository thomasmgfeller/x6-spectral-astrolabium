# SPDX-License-Identifier: Apache-2.0
"""N56. Exact local brackets and direct whole-order balances on each pure branch."""
from collections import Counter
from decimal import Decimal as D, getcontext
from fractions import Fraction as Q
from functools import cache
from itertools import combinations
from pathlib import Path

getcontext().prec = 80
C = (1, -9, 16, -8)
H = Q(19, 3528)
T = (17, 32, 48, 56)
tol = D("1e-54")
zero = D("1e-30")


def dec(x):
    return D(x.numerator)/x.denominator


@cache
def local(z):
    m = sum(z)/5
    varsum = sum((t-m)**2 for t in z)
    # Identical arm profiles. Compute the start from all nonzero couplings.
    def terms(k, d):
        yield from ((C[k-1], t) for t in z)
        for j in range(1, k):
            yield C[k-j-1], m+j*d
        for n in (1, 1, 2, 2, 2, 2):
            for i, t in enumerate(reversed(T), n+k-1):
                if i < len(C):
                    yield C[i], t
    a = list(terms(1, 0))
    assert sum(c for c, t in a) == 35
    d = sum(c*t for c, t in a)/35-m
    assert m+d > max(z)
    def w(k, x):
        return (531+H*sum(c*(m+x*d-t)**2 for c,t in terms(k,d)))/4096
    u,v,s = [w(k,k) for k in range(1,4)]
    assert all(0 < t < 1 for t in (u,v,s))
    def W(x):
        return (531-H*(d*d*(32*x*x+2*x+11)+8*varsum))/4096
    for x in (0,1,2):
        assert W(x) == w(4,x)
    p = (u-18*v+48*s)/8
    b = u-9*v+16*s
    assert p > 0
    # Strict concavity on x>3 and rational endpoint tests isolate both roots.
    result = []
    for lo,hi in ((5,6),(9,11)):
        assert (lo*W(lo)-p)*(hi*W(hi)-p) < 0
        assert 0 < W(hi) < W(lo) < 1
        assert b-8*W(lo) > 0
        l,r = D(lo),D(hi)
        c0,c1,c2 = dec((531-H*(11*d*d+8*varsum))/4096),dec(-2*H*d*d/4096),dec(-32*H*d*d/4096)
        def weight(x):
            return c0+x*(c1+x*c2)
        P = dec(p)
        pos = lo*W(lo)>p
        for _ in range(230):
            x = (l+r)/2
            if (x*weight(x)>P)==pos:
                l = x
            else:
                r = x
        x = (l+r)/2
        A = dec(b)-8*weight(x)
        result.append((x,A,tuple(dec(m)+k*dec(d) for k in (1,2,3,x))))
    return result


def graph(row):
    # Construct the transitive past, then count open intervals from scratch.
    past = []
    def add(parents):
        past.append(set(parents).union(*(past[i] for i in parents)))
    add([])
    for a in range(6):
        for i in range(4):
            add([4*a+i if i else 0])
    for pair in row:
        add([4*(int(a)+1) for a in pair])
    groups = []
    for g in combinations(range(25,34),5):
        if sorted(Counter(a for i in g for a in row[i-25]).values()) == [1,1,2,2,2,2]:
            groups.append(g)
            add(g)
            for _ in range(3):
                add([len(past)-1])
    cols = []
    for S in past:
        n = Counter(i for j in S for i in past[j])
        cols.append([(i,C[n[i]]) for i in sorted(S) if n[i]<4])
    assert set().union(*groups)==set(range(25,34))
    return groups,past,cols


def check(data, kids, branch):
    groups,past,cols = data
    t = [D(0)]+list(map(D,T))*6+list(map(dec,kids))
    predicted = [D(0)]*9
    variance = D(0)
    mixed = 0
    slopes = []
    for g in groups:
        z = tuple(sorted(kids[i-25] for i in g))
        x,A,times = local(z)[branch]
        slopes.append(A)
        t.extend(times)
        m = dec(sum(z)/5)
        mixed += z[0]!=z[-1]
        for i in g:
            predicted[i-25] += A*(m-t[i])
            variance += A*(m-t[i])**2
    assert len(t)==len(past)
    assert all(t[i]<t[j] for j,S in enumerate(past) for i in S)
    h = dec(H)
    moment = D(0)
    q = [D(0)]*len(t)
    for j,line in enumerate(cols):
        F = 19+h*sum(c*(t[j]-t[i])**2 for i,c in line)
        w = D(1)/8 + (F/4096 if j>=25 else 0)
        assert 0<w<1
        if j>=25:
            assert abs(-F/2+2048*(w-D(1)/8)) < tol
        if 25<=j<34:
            assert abs(w-D(493)/4096)<tol
        for i,c in line:
            delta = w*c*(t[j]-t[i])
            q[i] += delta
            q[j] -= delta
        if 25<=j<34 or j>=34 and (j-34)%4==0:
            assert abs(q[j]) < tol
        moment += w*(19-F)
    assert abs(sum(q)) < tol
    assert abs(h*sum(a*b for a,b in zip(t,q))-moment) < tol
    R = q[25:34]
    assert max(abs(a-b) for a,b in zip(R,predicted))<tol
    assert abs(sum(R)) < tol
    assert abs(sum(a*b for a,b in zip(R,t[25:34]))+variance)<tol
    M = max(map(abs,R))
    assert (M<zero) == (mixed==0)
    return mixed,M,min(slopes),max(slopes),sum(q[:25]),sum(q[34:]),R


def cases():
    yield "sync",[Q(64)]*9
    for name,v in (("one",[1]+[0]*8),("ramp",range(-4,5)),("alt",[1,-1]*4+[0])):
        for k in (100,10000):
            yield name+str(k),[64+Q(i,k) for i in v]


def fmt(v):
    return "0" if abs(v)<zero else f"{v:.10e}"


if __name__=="__main__":
    assert __debug__
    rows = Path(__file__).resolve().parents[1].joinpath("Arme.txt").read_text().splitlines()
    graphs = [graph(row.split()) for row in rows]
    assert [len(g) for g,_,_ in graphs]==[81,63,45,45,51,54,42,39,45]
    print("case class branch groups mixed max|R| minA maxA input open R[1..9]")
    for name,kids in cases():
        for branch in (0,1):
            res = []
            for k,graphdata in enumerate(graphs,1):
                mixed,M,l,r,U,V,R = check(graphdata,kids,branch)
                print(name,k,branch+1,len(graphdata[0]),mixed,*map(fmt,[M,l,r,U,V]+R))
                res.append((mixed,M,l,r))
            a,b,c,d = zip(*res)
            print("summary",name,branch+1,"mixed",sum(a),"closed",sum(x<zero for x in b),
                  "minMax",fmt(min(b)),"maxMax",fmt(max(b)),"A",fmt(min(c)),fmt(max(d)))
    print("PASS N56 | 63 preparations x two pure branches | all balances checked")
