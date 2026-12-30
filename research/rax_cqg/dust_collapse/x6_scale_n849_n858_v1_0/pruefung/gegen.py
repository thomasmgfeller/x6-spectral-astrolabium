# SPDX-License-Identifier: Apache-2.0
"""N852. Rational enclosure of ten free clocks via the graph columns.
Adapted from N839–848 kontrolle.py (stem, graph, counts, rational arithmetic).
No imports from the primary calculation.
"""
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product, combinations, permutations
import json


class I:
    def __init__(self, a, b=None):
        self.l, self.u = Q(a), Q(a if b is None else b)
        assert self.l <= self.u

    def __add__(self, other):
        o = iv(other)
        return I(self.l+o.l, self.u+o.u)

    __radd__ = __add__

    def __neg__(self):
        return I(-self.u,-self.l)

    def __sub__(self, o):
        return self+(-o)

    def __rsub__(self, o):
        return o+(-self)

    def __mul__(self, other):
        o = iv(other)
        b = [x*y for x in (self.l,self.u) for y in (o.l,o.u)]
        return I(min(b),max(b))

    __rmul__ = __mul__

    def __pow__(self, n):
        assert n==2
        return self*self

    def near0(self):
        assert -Q('1e-7') < self.l <= 0 <= self.u < Q('1e-7')

    def out(self, digits=8):
        a,b = (round(x*10**digits) for x in (self.l,self.u))
        assert a==b
        return ('-' if a<0 else '')+str(abs(a)//10**digits)+'.'+str(abs(a)%10**digits).zfill(digits)


def iv(x):
    return x if isinstance(x,I) else I(x)


def isolate(f,l,u,n):
    l,u = Q(l),Q(u)
    assert f(l).u<0<f(u).l
    for _ in range(n):
        t = (l+u)/2
        v = f(t)
        if v.u<0: l=t
        elif v.l>0: u=t
        else: break
    assert u-l<Q('1e-15') and f(l).u<0<f(u).l
    return I(l,u)


def band(c,w):
    return I(Q(c)-Q(w),Q(c)+Q(w))


A,L,R,Qtime = Q('68.5'),Q(280576,531),Q('1.8'),Q('1.7')
V = band('1.13025358156932349256429537023698','1e-23')
E = band('1.65467793842674027029298210556638','4e-23')
C = (1,-9,16,-8)
T = (R-9*Qtime+32*E-16*V)*Q(1,8)
x = Q(1,64)


@lru_cache(None)
def arm(i,j):
    p = Q('69/2') - 2*(i+j)
    u = Q('73/2') - (x+i)**2 - (x+j)**2 + x*x
    def equation(y):
        return I(9*y*(Q('73/2')+(y-x)**2-9*y*y+8*((y+i-1)**2+(y+j-1)**2))-2*p-u*x)
    return isolate(equation,x,Q(1,4),82)


def graph(edges):
    parents,cones,times = [],[],[]
    def add(t,*p):
        i = len(times)
        times.append(iv(t))
        parents.append(p)
        cones.append({i}.union(*(cones[j] for j in p)))
        return i
    tips = []
    for side in range(2):
        v = add(Q(-57,4))
        for y in (-13,-12,-11,-10):
            v = add(y,v)
        arms = [[v],[v]]
        for chain in arms:
            for y in range(-9,0):
                chain.append(add(y,chain[-1]))
        def triple(i,j):
            e = add(0,arms[0][10-i],arms[1][10-j])
            return e, add(arm(i,j),add(x,e))
        for i,j in [(5,2),(4,4),(4,1),(2,5),(2,2),(1,4)]*2:
            triple(i,j)
        roots,g = zip(*(triple(3,3) for _ in range(6)))
        for k in (0,2,4):
            h = add(Q(1,4),g[k],g[k+1])
            q = add(Qtime,add(E,add(V,h)),add(E,add(V,h)))
            tips.append([None,q,add(R,q)])
        add(0,*roots)
    for i,j in edges:
        add(T,tips[i][2],tips[j][2])
    add(T,198,199,200,tips[2][2],tips[5][2])
    assert len(parents)==208
    future = [set() for _ in parents]
    for j,c in enumerate(cones):
        for i in c: future[i].add(j)
    columns = []
    for j,c in enumerate(cones):
        layers = {i:len(future[i]&c)-2 for i in c if i!=j}
        assert set(parents[j])=={i for i,l in layers.items() if l==0}
        columns.append([(i,C[n]) for i,n in layers.items() if n<4])
    # Determine p directly from the stem columns before adding X and Z.
    def mass(j):
        return A+sum(c*(times[j]-times[i])**2 for i,c in columns[j])
    for shift in (0,99):
        e = 59+shift
        k = shift+78
        u = shift+77
        z = shift+98
        req = 16*((times[k]-times[e])*mass(k)-(times[u]-times[e])*mass(u))
        times[z] = isolate(lambda v:(A+6*v*v)*v-req,1,6,68)
    return parents,cones,times,columns


def out_bounds(v):
    # Endpoints are outward rounded to units of 1e-10.
    return [v.l*10**10//1,-((-v.u)*10**10//1)]


def solve(edges):
    parents,cones,t0,cols=graph(edges)
    assert sum(len(c)-1 for c in cones[:207])==4282
    assert sorted(i for i,c in cols[207] if i>=198)==[198,199,200]
    assert set(i for i,c in cols[207] if c==1)==set(parents[207])
    t0[207]=T+Q(1,2)
    # Independent displacements for the nine X and the one Z.
    sizes=[Q(0)]*198+[Q(1,500)]*9+[Q(3,200)]
    shift=[I(-r,r) for r in sizes]
    times=[t+v for t,v in zip(t0,shift)]
    incoming=[I(0) for _ in times]
    outgoing=[I(0) for _ in times]
    for j,col in enumerate(cols):
        assert all(times[i].u<times[j].l for i in parents[j])
        if j>=198:
            assert all(i>=198 or 77<=i%99<98 for i,_ in col)
        start=A+sum(c*(t0[j]-t0[i])**2 for i,c in col)
        slope=sum((c*(t0[j]-t0[i]) for i,c in col),I(0))
        m=start
        if j<198 and j%99<4:
            m=I(L/8)
        if j>=198:
            # Exact expansion of one column in its own displacement.
            a=sum(c for _,c in col)
            m+=2*slope*shift[j]+a*shift[j]**2
            slope+=a*shift[j]
            for i,c in col:
                if i>=198:
                    # Corrections for moving parents.
                    m+=c*(shift[i]**2-2*(times[j]-t0[i])*shift[i])
                    slope-=c*shift[i]
        assert 0<m.l and m.u<L
        incoming[j]=-m*slope
        for i,c in col:
            outgoing[i]+=m*c*(times[j]-times[i])
        if j==197:
            held=outgoing.copy()
    force=[x+y for x,y in zip(incoming,outgoing)]
    for j in range(198):
        if j%99<77 or j%99==98:
            assert outgoing[j] is held[j]
        if 59<=j%99<77:
            force[j].near0()
    assert sum(force).l<=0<=sum(force).u
    peak=max(max(abs(v.l),abs(v.u)) for v in force)
    assert peak<25000
    # Integral comparison on the whole box including its boundary.
    horizon=Q(1,100)
    acceleration=max(max(-v.l,v.u) for v in force[198:207])
    for j in range(198,208):
        assert max(-force[j].l,force[j].u)*horizon**2/2 < sizes[j]
    d=force[207]*I(Q(1,200)**2/2,horizon**2/2)
    return dict(tZ0=t0[-1].out(10),wZ0=(start*(1/L)).out(10),
                mZ=out_bounds(m),RZ=out_bounds(force[207]),
                abs_RX_upper=out_bounds(I(acceleration))[1],
                peak_upper=out_bounds(I(peak))[1],d=out_bounds(d))


def run():
    if not __debug__:
        raise SystemExit('Run without -O')
    cells=list(product(range(3),range(3,6)))
    mats={tuple(sum(p[i]+3==j for p in rounds) for i,j in cells)
          for rounds in product(permutations(range(3)), repeat=3)}
    assert len(mats)==55
    classes,counts,by_matrix=Counter(),Counter(),Counter()
    signatures,profiles,positions={},{},{}
    probe=(2,1,0,1,2,0,0,0,3)
    for m in sorted(mats):
        edges=[p for p,n in zip(cells,m) for _ in range(n)]
        types=set()
        for idx in combinations(range(9),3):
            triple=tuple(edges[i] for i in idx)
            classes[m,triple]+=1
            degree=Counter(u for pair in triple for u in pair)
            if degree[2] or degree[5]:
                continue
            shared=len(set.intersection(*map(set,triple)))
            counts[str(shared)]+=1
            if m!=probe:
                positions.setdefault(idx,{}).setdefault(shared,m)
            types.add(shared)
            key=tuple(degree[i] for i in range(6))
            if key not in signatures:
                ordered=list(triple)+[e for j,e in enumerate(edges) if j not in idx]
                signatures[key]=solve(ordered)
            result=signatures[key]
            if shared:
                assert result['d'][0]>10**10//2000
            else:
                assert result['d'][1]<-10**10//2000
            assert profiles.setdefault(str(shared),result)==result
        by_matrix[''.join(map(str,sorted(types)))]+=1
    assert sum(classes.values())==4620
    # Move triples and both fixed auxiliary inputs together. Include duplicates.
    transported=0
    for p,q,swap in product(permutations(range(3)),permutations(range(3)),(0,1)):
        perm=tuple(j+3*swap for j in p)+tuple(j+3*(1-swap) for j in q)
        Cset={perm[2],perm[5]}
        def move(e):
            return tuple(sorted(perm[i] for i in e))
        lookup={tuple(m[cells.index(move(e))] for e in cells):m for m in mats}
        moved_counts=Counter()
        for (m,triple),n in classes.items():
            moved=tuple(sorted(map(move,triple)))
            assert classes[lookup[m],moved]==n
            if Cset.isdisjoint(set().union(*moved)):
                overlap=len(set.intersection(*map(set,moved)))
                moved_counts[str(overlap)]+=n
            transported+=n
        assert moved_counts==counts
    # Same X positions for both input classes outside the pilot matrix.
    idx,example=next((i,e) for i,e in sorted(positions.items()) if 0 in e and 1 in e)
    assert counts=={'0':232,'1':48,'2':16} and len(signatures)==16
    assert transported==332640
    assert len({p['wZ0'] for p in profiles.values()})==3
    assert len({p['tZ0'] for p in profiles.values()})==1
    return dict(bound_unit="1e-10",cases=dict(counts),profiles=profiles,signature_count=len(signatures),
                matrices=len(mats),matrix_types=dict(by_matrix),transported=transported,
                total=sum(classes.values()),inapplicable=sum(classes.values())-sum(counts.values()),
                witness=dict(indices=list(idx),zero=list(example[0]),one=list(example[1])))


if __name__=='__main__':
    print(json.dumps(run(),sort_keys=True,indent=2))
