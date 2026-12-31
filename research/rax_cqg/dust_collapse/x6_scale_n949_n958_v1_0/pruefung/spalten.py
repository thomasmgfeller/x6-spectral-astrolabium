# SPDX-License-Identifier: Apache-2.0
"""N912. Independent reconstruction from predecessor cones.
Rational graph constructor adapted from N882 kontrolle.py.
"""
from pathlib import Path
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
        assert 2<=n<=8
        return self*self if n==2 else self*(self**(n-1))

    def near0(self):
        assert -Q('1e-7') < self.l <= 0 <= self.u < Q('1e-7')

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
    return isolate(equation,x,Q(1,4),140)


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
    z = add(T+Q('0.50'),198,199,200,tips[2][2],tips[5][2])
    add(T+Q('0.55'),*(add(T+Q('0.53'),z) for _ in range(3)))
    assert len(parents)==212
    for j in (211,215):
        b=Q('.58') if j==211 else Q('.63')
        add(T+b+Q('.02'),*(add(T+b,j) for _ in range(3)))
    assert len(parents)==220 and sum(len(s)-1 for s in cones[:207])==4282
    future = [set() for _ in parents]
    for j,c in enumerate(cones):
        for i in c: future[i].add(j)
    columns = []
    for j,c in enumerate(cones):
        layers = {i:len(future[i]&c)-2 for i in c if i!=j}
        assert set(parents[j])=={i for i,l in layers.items() if l==0}
        columns.append([(i,C[n]) for i,n in layers.items() if n<4])
    # Determine p directly from the stem columns.
    def mass(j):
        return A+sum(c*(times[j]-times[i])**2 for i,c in columns[j])
    for shift in (0,99):
        e = 59+shift
        k = shift+78
        u = shift+77
        z = shift+98
        req = 16*((times[k]-times[e])*mass(k)-(times[u]-times[e])*mass(u))
        times[z] = isolate(lambda v:(A+6*v*v)*v-req,1,6,140)
    return parents,cones,times,columns



def mag(v):
    return max(abs(v.l),abs(v.u))


def fmt(v):
    def decimal(n):
        return ('-' if n<0 else '')+f'{abs(n)//10**15}.{abs(n)%10**15:015d}'
    return [decimal(v.l*10**15//1),decimal(-(-v.u*10**15//1))]


def whole(edges,tube):
    parents,cones,start,cols=graph(edges)
    for j in (211,215,219):
        assert sorted(cols[j])==[(j-4,-8)]+[(i,1) for i in range(j-3,j)]
    for j in (211,215):
        for i in (j+1,j+2,j+3):
            assert sorted(cols[i])==[(k,-9) for k in range(j-3,j)]+[(j,1)]
    for j in (209,210):
        assert sorted(cols[j])==sorted(cols[208])
    r=Q('2e-6')
    dx=[I(0)]*198+[tube[0]]*3+[band(0,r)]*6
    for i,m in [(1,1),(3,3),(4,1),(6,3),(7,1),(9,3),(10,1)]:
        dx.extend([T+tube[i]-start[len(dx)]]*m)
    assert len(dx)==220
    sliders={j:T+tube[i]-start[j] for k,i in [(208,2),(212,5),(216,8)] for j in range(k,k+3)}
    t=[a+b for a,b in zip(start,dx,strict=True)]
    loads=[I(0) for _ in t]
    slides=[]
    weights=[]
    for j,col in enumerate(cols):
        assert all(t[i].u<t[j].l for i in parents[j])
        if j>=198:
            assert all(i>=198 or 77<=i%99<98 for i,_ in col)
        def column(d):
            b=start[j]+d
            raw=sum((c*(start[j]-start[i]) for i,c in col),I(0))
            m=A+sum(c*(start[j]-start[i])**2 for i,c in col)
            a=sum(c for i,c in col)
            m+=2*raw*d+a*d**2
            slope=raw+a*d
            for i,c in col:
                if i>=198:
                    m+=c*(dx[i]**2-2*(b-start[i])*dx[i])
                    slope-=c*dx[i]
            if j<198 and j%99<4:
                m=I(L/8)
            assert 0<m.l and m.u<L,(j,m.l,m.u)
            weights.append(m*(1/L))
            return b,m,slope
        b,m,s=column(dx[j])
        if j in sliders:
            shadow,old,previous=b,m,s
            b,m,s=column(sliders[j])
            assert all(t[i].u<b.l for i in parents[j])
            assert b.u<t[211+4*((j-208)//4)].l
            slides.append(-m*s)
            assert mag(old*previous-m*s)<25000
            for i,c in col:
                delta=m*c*(b-t[i])-old*c*(shadow-t[i])
                assert 3*mag(delta)<25000
        else:
            loads[j]+=-m*s
        if 201<=j<=206:
            assert Q('1.1e-6')+mag(loads[j])/20000<r
        for i,c in col:
            loads[i]+=m*c*(b-t[i])
        if j==197:
            held=loads.copy()
    for i in range(198):
        if i%99<77 or i%99==98:
            assert loads[i] is held[i]
        if 59<=i%99<77:
            assert loads[i].l<=0<=loads[i].u and mag(loads[i])<Q('1e-13')
    assert len(slides)==9 and len(weights)==229
    assert all(mag(loads[i])<1 for i in range(201,207))
    assert all(mag(slides[k]+loads[i])<25000 for k,i in enumerate(sliders))
    net=sum(loads+slides)
    assert net.l<=0<=net.u
    sums=[loads[207]+tube[29],loads[211]+tube[30],loads[215]+tube[31]+tube[34],loads[219]+tube[35]]
    peak=max(map(mag,loads+slides+sums+tube[28:]))
    assert peak<25000
    return dict(peak=fmt(I(peak))[1],weights=fmt(I(min(v.l for v in weights),max(v.u for v in weights))))


def run():
    if not __debug__:
        raise SystemExit('Run without -O')
    data=json.loads(Path(__file__).with_name('integral.json').read_bytes())
    tubes={tuple(p['ns']):[I(a,b) for a,b in p['tube']] for p in data['profiles']}
    cells=list(product(range(3),range(3,6)))
    mats={tuple(sum(p[i]+3==j for p in rounds) for i,j in cells)
          for rounds in product(permutations(range(3)),repeat=3)}
    assert len(mats)==55
    counts=Counter()
    keys={}
    for m in sorted(mats):
        edges=[p for p,n in zip(cells,m) for _ in range(n)]
        for idx in combinations(range(9),3):
            triple=tuple(edges[i] for i in idx)
            degree=Counter(u for pair in triple for u in pair)
            if degree[2] or degree[5]:
                continue
            key=''.join(str(degree[i]) for i in range(6))
            ns=tuple(sorted(degree.values()))+(0,0)
            if key not in keys:
                ordered=list(triple)+[e for j,e in enumerate(edges) if j not in idx]
                keys[key]=whole(ordered,tubes[ns])
            counts[len(set.intersection(*map(set,triple)))]+=1
    assert counts=={0:232,1:48,2:16} and len(keys)==16
    return dict(counts=dict(counts),signatures=keys,matrices=55,orders=220,shifts=9)


if __name__=='__main__':
    print(json.dumps(run(),indent=2,sort_keys=True))
