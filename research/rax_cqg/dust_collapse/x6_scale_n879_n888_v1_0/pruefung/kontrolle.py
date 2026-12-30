# SPDX-License-Identifier: Apache-2.0
"""N882. Independent rational full-graph checks.
Adapted from N869–878 gegen.py and stufe.py (order, layers, interval arithmetic).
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


def whole(edges):
    parents,cones,start,cols=graph(edges)
    for j in range(212,216):
        p=(211,) if j!=215 else (212,213,214)
        parents.append(p)
        start.append(T+Q('.58' if j!=215 else '.60'))
        ancestors=set().union(*(cones[k] for k in p))
        cones.append(ancestors|{j})
        counts={i:sum(i in cones[k] for k in ancestors)-1 for i in ancestors}
        cols.append([(i,C[n]) for i,n in counts.items() if n<4])
        assert counts[207]>=4
    assert sorted(cols[211])==[(207,-8),(208,1),(209,1),(210,1)]
    for k in range(212,215):
        assert sorted(cols[k])==[(208,-9),(209,-9),(210,-9),(211,1)]
    assert sorted(cols[215])==[(211,-8),(212,1),(213,1),(214,1)]
    radii=([0]*198+[Q('.025')]*9+[Q('.015')]+[Q('.007')]*3+
           [Q('.002')]+[Q('.00025')]*3+[Q('.012')])
    splits=(208,209,210,212,213,214)
    dr=Q('.0001')
    dx=[I(-r,r) for r in radii]
    t=[a+b for a,b in zip(start,dx)]
    loads=[I(0) for _ in t]
    slides={}
    weights=[]
    def mag(x): return max(abs(x.l),abs(x.u))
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
            assert 0<m.l and m.u<L
            weights.append(m*(1/L))
            if j>=211:
                assert 68<m.l and m.u<69 and mag(slope)<2
                assert all(mag(b-t[i])<Q('.1') for i,c in col)
            return b,m,slope
        b,m,s=column(dx[j])
        if j in splits:
            assert dr<=radii[j]
            b,m,s=column(I(-dr,dr))
            slides[j]=-m*s
        else:
            loads[j]+=-m*s
        for i,c in col:
            loads[i]+=m*c*(b-t[i])
        if j==197:
            held=loads.copy()
    for i in range(198):
        if i%99<77 or i%99==98:
            assert loads[i] is held[i]
        if 59<=i%99<77:
            loads[i].near0()
    # w' / t, y' / t, c / t², (Ω−10) / t³ bounds valid from the start.
    box=[I(-29,29),I(-310,310),I(-27,27),I(-550000,550000)]
    p,q,d,o=box
    t=I(0,H)
    a=p-d*t
    b=q-d*t
    om=10+o*t**3
    motor=-160*a*om
    damp=-a
    im=[loads[211]+t*damp,loads[215]+t*motor*Q(1,2),
        -(damp+motor)*Q(1,2000),160*a*b*Q(1,3)]
    for i,(bound,val) in enumerate(zip(box,im)):
        assert strict(bound,val), (i,bound,val)
    for j in range(198,216):
        val=mag(loads[j])*H**2/2
        if j==211: val+=mag(damp)*H**3/6
        if j==215: val+=mag(motor)*H**3/6
        assert val<radii[j], (j,val,loads[j])
    for j,s in slides.items():
        assert mag(s)*H**2/2000<dr
        assert mag(s)+mag(loads[j])<25000
    peak=max(map(mag,loads+list(slides.values())))
    assert 0<om.l<om.u<12
    heat=mag(a)**2*H**3/3
    assert heat<1
    mforces=[t*motor,t*damp,t*(motor+damp),160*t**2*a*b,
             t*motor+loads[215],t*damp+loads[211]]
    assert peak<25000 and max(map(mag,mforces))<25000
    assert mag(loads[207])+200<25000
    assert Q(100)*H**2<radii[207]
    # Refine the Z acceleration from the X and Z motion tubes.
    def zforce(x,z,w,v):
        def column(j,d,offsets):
            f=sum((c*(start[j]-start[i]) for i,c in cols[j]),I(0))
            m=A+sum(c*(start[j]-start[i])**2 for i,c in cols[j])
            a=sum(c for _,c in cols[j])
            m+=2*f*d+a*d**2
            f+=a*d
            for i,c in cols[j]:
                if i>=198:
                    off=offsets[i]
                    m+=c*(off**2-2*(start[j]-start[i]+d)*off)
                    f-=c*off
            return m,f
        offsets={198:x,199:x,200:x,207:z}
        m,raw=column(207,z,offsets)
        mv,_=column(208,v,offsets)
        uz=Q('.03')+v-z
        wz=Q('.05')+w-z
        mw=A+3*(Q('.02')+w-dx[208])**2-8*wz**2
        return -m*raw+3*mv*uz-8*mw*wz
    assert all(strict(I(-105,-77),loads[i]) for i in range(208,211))
    assert all(mag(slides[i])<1000 and mag(loads[i])<Q("2.5") for i in range(212,215))
    # Also covers the passive control, which has the same graph.
    assert strict(box[0],loads[211]) and strict(box[1],loads[215])
    for k in (199,200):
        assert (loads[k].l,loads[k].u)==(loads[198].l,loads[198].u)
    assert all(sorted(cols[k])==sorted(cols[208]) for k in (209,210))
    z=loads[207]
    for _ in range(5):
        z=clean(zforce(t**2*loads[198]*Q(1,2),t**2*z*Q(1,2),
                       t**2*im[0]*Q(1,2),t**2*slides[208]*Q(1,2000)))
    return z, dict(peak=out_bounds(I(peak))[1],rotor=out_bounds(om),
        heat=out_bounds(I(heat))[1],abs_forces=[out_bounds(I(mag(f)))[1] for f in mforces],
        weights=out_bounds(I(min(w.l for w in weights),max(w.u for w in weights))),
        Z_force=out_bounds(z))

H,h=Q(1,100),Q(1,200)

def mag(x):
    return max(abs(x.l),abs(x.u))

def strict(x,y):
    return x.l<y.l and y.u<x.u

def clean(x):
    scale=10**25
    return I(Q(x.l*scale//1,scale),-Q((-x.u)*scale//1,scale))


def hull(x,y):
    return I(min(x.l,y.l),max(x.u,y.u))


def local(B):
    # W U S Y R velocities / t, c / t², angular change / t³
    t=I(0,H)
    u=I(-105,-77)
    b=[I(-29,29),u,I(-1,1),I(-310,310),I(Q('-2.5'),Q('2.5')),I(-27,27),I(-550000,550000)]
    for _ in range(8):
        p,g,k,q,l,d,o=b
        z,w,u,s,y,r=[x*t*t*Q(1,2) for x in (B,p,g,k,q,l)]
        W=Q('.02')+w-u
        Z=Q('.05')+w-z
        S=Q('.03')+s-w
        U=Q('.05')+s-u
        Y=Q('.02')+y-r
        R=Q('.05')+y-w
        mw=A+3*W**2-8*Z**2
        ms=A+S**2-27*U**2
        my=A+3*Y**2-8*R**2
        fw=3*W-8*Z
        fs=S-27*U
        fy=3*Y-8*R
        a=p-d*t
        beta=q-d*t
        om=10+o*t**3
        b=[clean(x) for x in (
            -mw*fw+3*ms*S-8*my*R-t*a*Q(1,2),
            mw*W-27*ms*U,
            -ms*fs*Q(1,1000),
            -my*fy-80*om*t*a,
            my*Y,
            (1+160*om)*a*Q(1,2000),
            160*a*beta*Q(1,3))]
    return b


def propagate(B):
    t=I(0,H)
    actual=local(B)
    null=local(I(0))
    p,g,k,q,l,d,o=actual
    a0=null[0]-null[5]*t
    beta=q-d*t
    om=10+o*t**3
    z=t*t*hull(B,I(0))*Q(1,2)
    w,u,s,y,r=[hull(x,y)*t*t*Q(1,2) for x,y in zip(actual[:5],null[:5])]
    W=Q('.02')+w-u
    Z=Q('.05')+w-z
    S=Q('.03')+s-w
    U=Q('.05')+s-u
    Y=Q('.02')+y-r
    R=Q('.05')+y-w
    mw=A+3*W**2-8*Z**2
    ms=A+S**2-27*U**2
    my=A+3*Y**2-8*R**2
    fw=3*W-8*Z
    fs=S-27*U
    fy=3*Y-8*R
    # Differences of w,u,s,y,r, w',y',c, Ω, normalised by t^k.
    box=[I(-v,v) for v in (15000,1000,100,12000000,10000,60000,60000000,50000,800000000)]
    for step in range(10):
        dw,du,ds,dy,dr,dp,dq,dc,do=box
        da=dp-t*dc
        db=dq-dc
        dc2=160*(om*da+t**3*do*a0)
        # First three Jacobian rows divided by t²
        dW=t*t*(dw-du)
        dZ=t*t*dw-Q(1,2)*B
        dS=t*t*(ds-dw)
        dU=t*t*(ds-du)
        dY=t**3*(dy-dr)
        dR=t*t*(t*dy-dw)
        dmw=6*W*dW-16*Z*dZ
        dms=2*S*dS-54*U*dU
        dmy=6*Y*dY-16*R*dR
        aw=-(dmw*fw+mw*(3*dW-8*dZ))+3*(dms*S+ms*dS)-8*(dmy*R+my*dR)-t*da
        au=dmw*W+mw*dW-27*(dms*U+ms*dU)
        av=-(dms*fs+ms*(dS-27*dU))*Q(1,1000)
        # Last two Jacobian rows divided by t³
        dY=t*t*(dy-dr)
        dR=t*(t*dy-dw)
        dmy=6*Y*dY-16*R*dR
        ay=-(dmy*fy+my*(3*dY-8*dR))-dc2
        ar=dmy*Y+my*dY
        im=[clean(x) for x in (aw*Q(1,12),au*Q(1,12),av*Q(1,12),ay*Q(1,20),
                ar*Q(1,20),aw*Q(1,3),ay*Q(1,4),(da+dc2)*Q(1,4000),
                32*(da*beta+t*a0*db))]
        if not step:
            for i,(x,y) in enumerate(zip(box,im)):
                assert strict(x,y),(i,x.l,y)
        box=im
    assert lower(B)*h**2/2>Q(".0005")
    coords=[box[j] for j in (0,3,5,6)]
    powers=[4,5,3,4]
    signs=[-1,1,-1,1]
    assert all((v.l>0)==(B.l*sign>0) for v,sign in zip(coords,signs))
    signals=[v*I(h**k,H**k) for v,k in zip(coords,powers)]
    assert min(map(lower,signals[:2]))>Q('4e-7')
    assert min(map(lower,signals[2:]))>Q('2e-5')
    gains=[lower(coords[j+1])*h/mag(coords[j]) for j in (0,2)]
    assert min(gains)>1
    assert mag(null[0])*H<Q(".022") and mag(null[3])*H<Q(".241")
    return dict(signals=[out_bounds(v) for v in signals],gain_lower=[int(10**10*v) for v in gains],
                Z=out_bounds(B*I(h*h/2,H*H/2)),
                normalized=[out_bounds(v) for v in coords])


def lower(v):
    assert v.l>0 or v.u<0
    return min(abs(v.l),abs(v.u))


@lru_cache(None)
def by_force(l,u):
    return propagate(I(l,u))


def solve(edges):
    z,d=whole(edges)
    modes={"0":dict(signals=[[0,0] for _ in range(4)])}
    for key,acc in [("C",z),("-50",I(-100)),("50",I(100)),("100",I(200))]:
        modes[key]=by_force(acc.l,acc.u)
    d["modes"]=modes
    return d


def run():
    if not __debug__:
        raise SystemExit("Run without -O")
    cells=list(product(range(3),range(3,6)))
    mats={tuple(sum(p[i]+3==j for p in rounds) for i,j in cells)
          for rounds in product(permutations(range(3)), repeat=3)}
    assert len(mats)==55
    classes,counts,by_matrix=Counter(),Counter(),Counter()
    signatures,profiles={},{}
    for m in sorted(mats):
        edges=[p for p,n in zip(cells,m) for _ in range(n)]
        types=set()
        for idx in combinations(range(9),3):
            triple=tuple(edges[i] for i in idx)
            classes[m,triple]+=1
            degree=Counter(u for pair in triple for u in pair)
            if degree[2] or degree[5]:
                continue
            key=tuple(degree[i] for i in range(6))
            if key not in signatures:
                ordered=list(triple)+[e for j,e in enumerate(edges) if j not in idx]
                signatures[key]=solve(ordered)
            result=signatures[key]
            shared=len(set.intersection(*map(set,triple)))
            values=result["modes"]["C"]["signals"]
            assert (values[0][0]>0)==(values[1][1]<0)==(shared==0)
            counts[str(shared)]+=1
            types.add(shared)
            assert profiles.setdefault(str(shared),result)==result
        by_matrix[''.join(map(str,sorted(types)))]+=1
    assert sum(classes.values())==4620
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
    assert counts=={'0':232,'1':48,'2':16} and len(signatures)==16
    assert transported==332640
    for profile in profiles.values():
        modes=profile["modes"]
        for i,k in enumerate((4,5)):
            large=modes["100"]["normalized"][i]
            small=modes["50"]["normalized"][i]
            gap=min(map(abs,large))-max(map(abs,small))
            assert gap*h**k>4000  # 4e-7 in output units
    return dict(bound_unit="1e-10",cases=dict(counts),profiles=profiles,signature_count=len(signatures),
                matrices=len(mats),matrix_types=dict(by_matrix),transported=transported,
                total=sum(classes.values()),inapplicable=sum(classes.values())-sum(counts.values()))


if __name__=='__main__':
    print(json.dumps(run(),sort_keys=True,indent=2))
