# SPDX-License-Identifier: Apache-2.0
"""N872. Rational full-graph enclosures and a two-component norm comparison.
Adapted from N859–868 gegen.py (stem, graph, counts, rational arithmetic).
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
    z = add(T+Q('0.50'),198,199,200,tips[2][2],tips[5][2])
    add(T+Q('0.55'),*(add(T+Q('0.53'),z) for _ in range(3)))
    assert len(parents)==212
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
    assert sorted(cols[211])==[(207,-8),(208,1),(209,1),(210,1)]
    assert cols[208]==cols[209]==cols[210]

    # Same radius for the output clock u and the separate internal slider v.
    # A single interval covers both; the forces are kept separate.
    sizes=[Q(0)]*198+[Q(1,40)]*9+[Q(3,200)]+[Q(1,10000)]*3+[Q(1,500)]
    shift=[I(-r,r) for r in sizes]
    times=[t+v for t,v in zip(t0,shift)]
    incoming=[I(0) for _ in times]
    outgoing=[I(0) for _ in times]
    weights=[]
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
        if j==207:
            wZ0=(start*(1/L)).out(10)
        assert 0<m.l and m.u<L
        weights.append(m*(1/L))
        incoming[j]=-m*slope
        for i,c in col:
            outgoing[i]+=m*c*(times[j]-times[i])
        if j==197:
            held=outgoing.copy()
    force=[x+y for x,y in zip(incoming,outgoing)]
    sliders=incoming[208:211]
    force[208:211]=outgoing[208:211]
    for j in range(198):
        if j%99<77 or j%99==98:
            assert outgoing[j] is held[j]
        if 59<=j%99<77:
            force[j].near0()
    assert sum(force+sliders).l<=0<=sum(force+sliders).u
    l,h=Q(1,200),Q(1,100)
    def mag(v): return max(-v.l,v.u)
    peak=max(map(mag,force+sliders))
    assert peak<25000
    for j in range(198,212):
        assert mag(force[j])*h**2/2 < sizes[j], (j,float(mag(force[j])))
    for j,rv in enumerate(sliders,208):
        assert mag(rv)*h**2/2000 < sizes[j]
        assert mag(rv)+mag(force[j])<25000
    us=max(map(mag,force[208:211]))
    ax=max(map(mag,force[198:207]))
    assert mag(force[-1])*h < Q(1,2)
    # Last column governs y and the three identical u. Bound both rows of
    # the derivative matrix in (y,u), and the two z derivatives separately.
    gap=times[-1]-times[207]
    r=times[-1]-times[208]
    P=5*m-2*slope**2
    N=8*m+16*gap*slope
    D=max(mag(P)+mag(3*m+6*r*slope),
          mag(m+2*slope*r)+mag(-m-6*r**2))
    B=max(mag(N),mag(16*gap*r))
    q=D*h*h/2
    assert N.l>0 and q<1 and D<548
    def compare(z_acc):
        assert z_acc.l>0 or z_acc.u<0
        # Supremum of both differences on [0,t] is at most F*t**4.
        F=B*mag(z_acc)/24/(1-q)
        error=D*F*h*h/30
        low=(min(abs(z_acc.l),abs(z_acc.u))*N.l/24-error)*l**4
        high=F*h**4
        assert low>Q('4e-7')
        return out_bounds(I(low,high) if z_acc.u<0 else I(-high,-low))
    tests={}
    for b in (0,-50,50,100):
        assert abs(b)*h*h<sizes[207]
        control=2*b-force[207]
        assert mag(control)<25000
        answer=compare(I(2*b)) if b else [0,0]
        tests[str(b)]=dict(control_Z=out_bounds(control),signal=answer)
    return dict(tZ0=t0[207].out(10),wZ0=wZ0, wW0=(start*(1/L)).out(10),
                RZ=out_bounds(force[207]), RW=out_bounds(force[-1]),
                weights=out_bounds(I(min(w.l for w in weights),max(w.u for w in weights))),
                abs_RX_upper=out_bounds(I(ax))[1],abs_RU_upper=out_bounds(I(us))[1],
                abs_RV_upper=out_bounds(I(max(map(mag,sliders))))[1],
                peak_upper=out_bounds(I(peak))[1],
                D_upper=out_bounds(I(D))[1], B_upper=out_bounds(I(B))[1],
                partial_W=out_bounds(P), minus_partial_Z=out_bounds(N),
                dZ=out_bounds(force[207]*I(l*l/2,h*h/2)),
                signal=compare(force[207]),prescribed=tests)


def check_reference():
    # Expand by homogeneous terms in the two increments, NOT time steps.
    m=Q('68.4812')
    g=(Q('.34'),Q('.02'))
    def p(x): return 5*x[0]+3*x[1],x[0]-x[1]
    def m1(x): return -Q('.68')*x[0]-Q('.12')*x[1]
    def m2(x): return 3*(x[0]-x[1])**2-8*x[0]**2
    def jac(x,i): return m*p(x)[i]+m1(x)*g[i]
    a=[m*r/2 for r in g]
    b=[jac(a,i)/12 for i in (0,1)]
    c=[(jac(b,i)+m1(a)*p(a)[i]+m2(a)*g[i])/30 for i in (0,1)]
    h=Q('.01')
    for i,r in enumerate([Q('.002'),Q('.0001')]):
        assert abs(a[i])<12 and abs(b[i])<344 and abs(c[i])<4325
        assert abs(a[i])*h**2+abs(b[i])*h**4+abs(c[i])*h**6 < r
    assert m*8+Q('.8')*g[0]<549 and Q('.8')*8+20*g[0]<14
    assert 12+344*h*h+4325*h**4<13 and 344+4325*h*h<345
    err=(549*4325+14*26*345+160*13**3)*h**8/56/(1-548*h*h/2)
    assert err<Q('1e-11')
    t=h+Q('3e-7')
    assert 24*t+4*344*t**3+6*4325*t**5<Q('.25')
    assert err+Q('3e-7')/4+Q('1e-8')+Q('1e-7')<Q('2e-7')
    return dict(W_coefficients=['0',str(a[0]),str(b[0]),str(c[0])],
                U_coefficients=['0',str(a[1]),str(b[1]),str(c[1])],
                err_upper=str(err))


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
                assert result['dZ'][0]>10**10//2000 and result['signal'][1]<-4000
            else:
                assert result['dZ'][1]<-10**10//2000 and result['signal'][0]>4000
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
    assert len({p['wW0'] for p in profiles.values()})==1
    for b in ('0','-50','50','100'):
        signals={tuple(p['prescribed'][b]['signal']) for p in profiles.values()}
        assert len(signals)==1
        low,high=next(iter(signals))
        if b=='0': assert low==high==0
        elif b=='-50': assert low>4000
        else: assert high< -4000
    return dict(reference=check_reference(),bound_unit="1e-10",cases=dict(counts),profiles=profiles,signature_count=len(signatures),
                matrices=len(mats),matrix_types=dict(by_matrix),transported=transported,
                total=sum(classes.values()),inapplicable=sum(classes.values())-sum(counts.values()),
                witness=dict(indices=list(idx),zero=list(example[0]),one=list(example[1])))


if __name__=='__main__':
    print(json.dumps(run(),sort_keys=True,indent=2))

