# SPDX-License-Identifier: Apache-2.0
"""N168. Polynomial audit of N160 by exact differentiation and interpolation."""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product

if not __debug__:
    raise SystemExit("Ohne -O ausführen.")

Z = Q(1062,137)
X = Q(1,64)
H = Q(1,1024)
T = [Q(-5,4), 0, 1, 2, 3] + list(range(4,13))*2 + [13, 13+X]
T = list(map(Q,T))
# F=4, A1..A9=5..13, B1..B9=14..22, e/f/g=23/24/25.
cells = tuple(product(range(5,10),repeat=2))
words = ('00101/00220/12021/02200/10100',
         '00020/02002/00600/20020/02000',
         '00101/01030/10401/03010/10100')


def graph(a,b):
    # Reachability by boolean closure from direct edges.
    edges = [(i,i+1) for i in range(4)]
    for start in (5,14):
        edges += [(4,start)] + [(i,i+1) for i in range(start,start+8)]
    edges += [(4+a,23),(13+b,23),(23,24),(24,25)]
    reach = [[False]*26 for _ in range(26)]
    for i,j in edges:
        reach[i][j] = True
    for k in range(26):
        for i in range(26):
            if reach[i][k]:
                for j in range(26):
                    reach[i][j] |= reach[k][j]
    return {j: [(i,(1,-9,16,-8)[n])
                for i in range(j) if reach[i][j]
                if (n:=sum(reach[i][k] and reach[k][j] for k in range(26)))<4]
            for j in range(26)}


def term(layers,t,j):
    d = sum(v*(t[j]-t[i])**2 for i,v in layers[j])
    # Evaluate original functional at its weight extremum.
    w = Q(1,8) if j<4 else Q(1,8)+(19+Z*d)/4096
    return 1024*(w-Q(1,8))**2 - w*(19+Z*d)/2, w


def slope(layers,t,u,columns):
    def value(d):
        p = t.copy()
        p[u] += d*H
        return sum(term(layers,p,j)[0] for j in columns)
    return (value(-2)-8*value(-1)+8*value(1)-value(2))/(12*H)


# Cubic in q = t_g - t_f, interpolation at four distinct positive distances.
knots = [Q(i,32) for i in range(1,5)]


def poly(samples):
    c = [Q(0)]*4
    for qi,f in zip(knots,samples):
        row = [f]
        for qj in knots:
            if qj!=qi:
                row = [(a-qj*b)/(qi-qj) for a,b in zip([0]+row,row+[0])]
        c = [a+b for a,b in zip(c,row)]
    return c


def enclosure(c,l,r):
    a = b = Q(0)
    for v in reversed(c):
        p = [x*y for x in (a,b) for y in (l,r)]
        a,b = v+min(p),v+max(p)
    return a,b


@lru_cache(None)
def check(i,j):
    graph_ij = graph(i,j)
    series = []
    for q in knots:
        t = T+[13+X+q]
        series.append([slope(graph_ij,t,u,range(23,26)) for u in (23,4,5,14,24,25)]
                      + [slope(graph_ij,t,12,(24,25))]
                      + [term(graph_ij,t,k)[1] for k in (23,24,25)])
    e,F,A1,B1,f,g,change,we,wf,wg = map(poly,zip(*series))
    assert not any(F+A1+B1)
    assert e[0]>0 and all(z<0 for z in e[1:])
    def val(q):
        return sum(z*q**k for k,z in enumerate(e))
    lo,hi = Q(0), Q(15,64)
    assert val(lo)>0>val(hi)
    for _ in range(70):
        m = (lo+hi)/2
        if val(m)>0:
            lo = m
        else:
            hi = m
    assert val(lo)>0>=val(hi) and 0<lo<hi<Q(15,64)
    assert 0<hi-lo<Q(1,2**72)
    for w in (we,wf,wg):
        assert 0<enclosure(w,lo,hi)[0]<=enclosure(w,lo,hi)[1]<1
    assert enclosure(f,lo,hi)[0]>0 and enclosure(g,lo,hi)[1]<0
    # Direct check away from the interpolation knots.
    t = T+[13+X+lo]
    assert slope(graph_ij,t,23,(23,))==2*Z*we[0]
    assert slope(graph_ij,t,23,(23,24,25))==val(lo)
    return enclosure(change,lo,hi),lo,hi


base = graph(5,5)
assert all(slope(base,T,u,range(23))==0 for u in (4,5,14))
intervals = []
for label,word,target in zip(('I','II','III'),words,(131,167,138)):
    tips = [cell for cell,n in zip(cells,word.replace('/','')) for _ in range(int(n))]
    assert len(tips)==18
    controls = [check(i,j) for i,j in tips]
    lower,upper = (sum(v[0][k] for v in controls) for k in (0,1))
    assert target<lower<=upper<target+1 and upper-lower<Q(1,10**16)
    intervals.append((lower,upper))
    d = 10**12
    print(label, "18 Spitzen | A8 Unter- und Obergrenze in 10^-12",
          lower*d//1,-((-upper*d)//1))
gap = min(right[0]-left[1] for left,right in zip(sorted(intervals),sorted(intervals)[1:]))
assert gap>Q(78205,10000)
print("Mindestabstand strikt über 78205 /10000")
print("PASS N168 | 54 Spitzen |",check.cache_info().currsize,"verschiedene Typen")
