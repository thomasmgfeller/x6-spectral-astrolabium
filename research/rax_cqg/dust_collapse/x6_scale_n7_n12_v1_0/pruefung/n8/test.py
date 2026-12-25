# SPDX-License-Identifier: Apache-2.0
"""N8 · Radiale Information und zusätzliche optische Auslese."""
from fractions import Fraction as Q
from hashlib import sha256
from pathlib import Path
from itertools import product
import json
import runpy

here = Path(__file__).resolve().parent
if not __debug__:
    raise SystemExit('Bitte ohne Optimierung starten.')
assert sha256((here/'Plan.md').read_bytes()).hexdigest()=='3cbe04f20eba08d0539903cd79c759596999ff9552da359db2acf27edaf9ef6a'


def pi_interval():
    def bounds(n):
        s = sum(Q((-1)**k,n**(2*k+1)*(2*k+1)) for k in range(20))
        return s,s+Q(1,n**41*41)
    a,b = bounds(5)
    c,d = bounds(239)
    return 16*a-4*d,16*b-4*c


pi0,pi1 = pi_interval()
assert 3<pi0<pi1<4 and pi1-pi0<Q(1,10**26)


def n6(n):
    path = here.parent/'ref/n6'
    f = runpy.run_path(str(path/'praeparieren.py'))['history']
    d=json.loads((path/'Oeffnung.json').read_text())
    h = f(n,Q(1),Q(0))
    g = f(n,3+Q(d['U'],65536),Q(1,4)+Q(d['V'],262144))
    def channel(h):
        ticks = [(e['id'],e['tick']) for e in h['events']]
        positive = [c['events'] for c in h['material_cells'] if min(c['charge_ticks'])>0]
        assert len(positive)==n
        return h['causal_edges'],ticks,h['proper_tick'],positive,h['outer_material_boundary']
    assert channel(h)==channel(g)
    def late(h):
        e, = (e for e in h['events'] if e['id']==h['outer_material_boundary'][-1])
        assert e['tick']*Q(h['proper_tick'])==1
        return tuple(4*((e['radius_tick']+k)*Q(h['radius_tick']))**2 for k in (0,1))
    x,y = late(h)[0],late(g)[1]
    assert x>y
    err=(x-y)/(x+y)
    print(n,'Zellen | Schranke Fläche in ppm ≥',err*10**6//1)


def circumference(t,a):
    return 12/(1+a*t)


def radial(n,a):
    # Alle Stichproben liegen auf demselben Winkelstrahl im Produktgebiet.
    points = [(Q(i,n),Q(j,8)) for i in range(n+1) for j in range(9)]
    assert all(circumference(t,a)>0 for r,t in points)
    return {(i,j) for i,(r,t) in enumerate(points) for j,(s,u) in enumerate(points)
            if u>t and u-t>=abs(s-r)}


def instrument(t,a,m,q):
    def reached(k):
        dt=k*q
        return ((1+a*t)*dt+a*dt**2/2)*m>=12
    lo,hi = 0,1
    while not reached(hi):
        hi *= 2
    while hi-lo>1:
        mid=(hi+lo)//2
        if reached(mid):
            hi=mid
        else:
            lo=mid
    assert not reached(lo) and reached(hi) and t+q*hi<=Q(11,10)
    return lo*q,hi*q


def reader(m,lo,hi):
    vmax=Q(6,5)
    b0,b1=m*lo-vmax*hi,m*hi+vmax*hi
    assert 0<b0<b1
    return (b0/(2*pi1),b1/(2*pi0)),(b0*b0/pi1,b1*b1/pi0)


def width(pair):
    lo,hi=pair
    return (hi-lo)/lo


def control():
    rates=(Q(0),Q(1,10))
    for n in (16,32):
        n6(n)
        E = radial(n,rates[0])
        assert E==radial(n,rates[1])
        print(n,'Teilungen | identische radiale Paare',len(E))
    x,y = [circumference(1,a) for a in rates]
    print('Schranke Radius',(x-y)/(x+y),'Fläche',(x*x-y*y)/(x*x+y*y))
    for k,m in product((30,18),(256,1024,4096,16384)):
        widths=[]
        separate=[]
        for t in (Q(0),Q(1,8),Q(1)):
            observations=[]
            for a in rates:
                l,h = instrument(t,a,m,Q(1,2**k))
                R,A=reader(m,l,h)
                assert reader(m,2*l,2*h)==(tuple(2*x for x in R),tuple(4*x for x in A))
                B=circumference(t,a)
                assert R[0]<=B/(2*pi1)<=B/(2*pi0)<=R[1]
                assert A[0]<=B*B/pi1<=B*B/pi0<=A[1]
                widths.append(width(A))
                observations.append(A)
            separate.append(int(observations[0][0]>observations[1][1]))
        print('2^−%d m=%5d | max. Flächenbreite ≤ %d ppm | getrennt'%(k,m,-((-max(widths)*10**6)//1)),*separate)


if __name__=='__main__':
    control()
    print('PASS N8 | 48 geometrische Kontrollen | P3 HOLD')
