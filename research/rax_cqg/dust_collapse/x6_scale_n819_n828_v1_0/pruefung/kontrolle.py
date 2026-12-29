# SPDX-License-Identifier: Apache-2.0
"""Independent exact interval and parent-graph control for N819–822."""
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


def graph(edges,mask):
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
    add(T,198,199,*(tips[i][n] for i,n in enumerate(mask) if n))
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


def evaluate(graph,h,z,mz,support):
    parents,cones,old,cols = graph
    times = old.copy()
    times[198]=times[199]=T+h
    times[207]=T+z
    force = [I(0) for _ in times]
    before = None
    for j,col in enumerate(cols):
        if j==198: before=force.copy()
        if j>=198:
            assert all(i>=198 or 77<=i%99<98 for i,c in col)
        assert all(times[i].u<times[j].l for i in parents[j])
        m = A+sum(c*(times[j]-times[i])**2 for i,c in col)
        if j%99<4 and j<198: m=I(L/8)
        assert 0<m.l and m.u<L
        if j==207: (m-mz).near0()
        for i,c in col:
            f = m*c*(times[j]-times[i])
            force[i]+=f
            force[j]-=f
    for j,u in enumerate(force):
        if j<198 and (j%99<77 or j%99==98):
            (u-before[j]).near0()
        if (j<198 and 59<=j%99<77) or j>=200 or (not support and j>=198):
            u.near0()
        if support and j in (198,199): assert u.l>0
    sum(force).near0()
    lo=max(max(u.l,-u.u) for u in force)
    hi=max(max(u.u,-u.l) for u in force)
    assert lo>25000 or hi<25000
    return dict(h=h.out(),tZ=(T+z).out(),wZ=(mz*(1/L)).out(),peak=I(lo,hi).out(6),load_ok=hi<25000)


def solve(s,edges,mask):
    graph0 = graph(edges,mask)
    parents,cones,times,cols = graph0
    assert len(cones[198]&cones[199])==(38,51,64)[s]
    M = A+sum(c*(T-times[i])**2 for i,c in cols[198])
    assert M.l>43 and M.u<44
    a = sum(c for _,c in cols[207])
    b = sum(c*(T-times[i]) for i,c in cols[207] if i<198)
    c = A+sum(d*(T-times[i])**2 for i,d in cols[207] if i<198)
    if a==0:
        assert b.u<0
        return None
    # g = Z minus X, affine. h is displacement of both X.
    g0,g1 = -b*Q(1,a), Q(2,a)-1
    if g0.u<0:
        assert g1<=0
        return None
    assert g0.l>0
    m0,m1,m2 = c-b*b*Q(1,a),4*b*Q(1,a),2-Q(4,a)
    f0 = -m0*g0
    f1 = 16*M-m0*g1-m1*g0
    f2 = -m1*g1-m2*g0
    f3 = 256-m2*g1
    assert f3>0 and (f1-f2*f2*(1/(3*f3))).l>0
    h = isolate(lambda y:((f3*y+f2)*y+f1)*y+f0,0,6,62)
    assert (g0+g1*h).l>0
    return dict(held=evaluate(graph0,I(0),g0,m0,True),
                free=evaluate(graph0,h,g0+(1+g1)*h,m0+h*(m1+h*m2),False))


def main():
    if not __debug__: raise SystemExit('No -O')
    cells = list(product(range(3),range(3,6)))
    mats = {tuple(sum(p[i]+3==j for p in rounds) for i,j in cells)
            for rounds in product(permutations(range(3)),repeat=3)}
    assert len(mats)==55
    assignments = list(product(range(3),repeat=6))
    totals = Counter()
    classes = Counter()
    solutions = {}
    by_mask = {m:set() for m in assignments}
    for mat in sorted(mats):
        edges = [p for p,n in zip(cells,mat) for _ in range(n)]
        for u,v in combinations(range(9),2):
            active = set(edges[u]+edges[v])
            s = 4-len(active)
            for mask in assignments:
                if any(mask[p] for p in active): continue
                typ=(s,mask.count(1),mask.count(2))
                totals[typ]+=1
                classes[mat,edges[u],edges[v],mask]+=1
                if typ not in solutions:
                    reordered=[edges[u],edges[v]]+[e for k,e in enumerate(edges) if k not in (u,v)]
                    solutions[typ] = solve(s,reordered,mask)
                x=solutions[typ]
                if x and x['free']['load_ok']: by_mask[mask].add(s)
    assert sum(n for (s,i,j),n in totals.items() if i+j==0)==1980
    # Two adjacent transpositions on the left and the exchange of sides
    # generate all 72 relabellings. Preserve the multiplicity of each fibre.
    for p in ((1,0,2,3,4,5),(0,2,1,3,4,5),(3,4,5,0,1,2)):
        def move(e):
            return tuple(sorted(p[k] for k in e))
        mats2 = {m:tuple(m[cells.index(move(e))] for e in cells) for m in mats}
        masks2 = {m:tuple(m[k] for k in p) for m in assignments}
        for (m,e,f,mask),count in classes.items():
            a,b = sorted([move(e),move(f)])
            assert classes[mats2[m],a,b,masks2[mask]]==count
            assert by_mask[mask]==by_mask[masks2[mask]]
    print(json.dumps(dict(
        types=len(solutions),total=sum(totals.values()),
        counts={''.join(map(str,k)):n for k,n in totals.items()},
        candidates={''.join(map(str,k)):x for k,x in solutions.items() if x},
        shared_masks=sum(len(v)>1 for v in by_mask.values()),
        good_masks=sum(bool(v) for v in by_mask.values()),
        accepted=sum(n for k,n in totals.items() if solutions[k] and solutions[k]['free']['load_ok'])
    ),sort_keys=True,indent=2))


if __name__=='__main__':
    main()
