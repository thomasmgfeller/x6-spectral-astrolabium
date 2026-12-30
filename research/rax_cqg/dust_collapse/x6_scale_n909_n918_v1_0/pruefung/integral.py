# SPDX-License-Identifier: Apache-2.0
"""N912. Picard integral bounds using Bernstein coefficients, no time derivatives."""
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from collections import Counter
import json

S = 10**30

class I:
    __slots__ = 'lo', 'hi'
    def __init__(self, lo, hi):
        assert lo <= hi
        self.lo, self.hi = lo, hi

    def __neg__(self):
        return I(-self.hi, -self.lo)

    def __add__(self, y):
        if isinstance(y, B):
            return NotImplemented
        if type(y) is int:
            y = iv(y)
        return I(self.lo+y.lo, self.hi+y.hi)

    __radd__ = __add__

    def __sub__(self, y):
        return self+(-y)

    def __rsub__(self, y):
        return y+(-self)

    def __mul__(self, y):
        if isinstance(y, B):
            return NotImplemented
        if type(y) is int:
            return I(self.lo*y,self.hi*y) if y>=0 else -self*(-y)
        a,b,c,d = self.lo*y.lo,self.lo*y.hi,self.hi*y.lo,self.hi*y.hi
        return I(min(a,b,c,d)//S, -(-max(a,b,c,d)//S))

    __rmul__ = __mul__

    def __truediv__(self, n):
        assert type(n) is int and n>0
        return I(self.lo//n,-(-self.hi//n))

    def __pow__(self, n):
        assert n==2
        return self*self

    def mag(self):
        return max(-self.lo,self.hi)

    def inside(self, a, b):
        return iv(a).hi < self.lo and self.hi < iv(b).lo


def iv(v):
    if isinstance(v,I):
        return v
    if type(v) is int:
        return I(v*S,v*S)
    assert type(v) is not float
    w = Q(v)*S
    return I(w//1,-(-w//1))


def band(v,r):
    b = iv(r).hi
    return iv(v)+I(-b,b)


def join(x,y):
    return I(min(x.lo,y.lo),max(x.hi,y.hi))


def fmt(x):
    def decimal(i):
        return ('-' if i<0 else '')+str(abs(i)//10**15)+'.'+str(abs(i)%10**15).zfill(15)
    return [decimal(x.lo//10**15),decimal(-(-x.hi//10**15))]


class B:
    """Bernstein basis on [0,1], coefficients ordered from left to right."""
    __slots__ = ('c',)
    def __init__(self,*c):
        self.c=c

    def __neg__(self):
        return B(*(-i for i in self.c))

    def __add__(self,y):
        a=self.c
        if not isinstance(y,B):
            return B(*(i+y for i in a))
        b=y.c
        if len(a)>len(b):
            return y+self
        n=len(a)
        while n<len(b):
            a=(a[0],)+tuple((j*a[j-1]+(n-j)*a[j])/n for j in range(1,n))+(a[-1],)
            n+=1
        return B(*(i+j for i,j in zip(a,b,strict=True)))

    __radd__=__add__

    def __sub__(self,y):
        return self+(-y)

    def __rsub__(self,y):
        return y+(-self)

    def __mul__(self,y):
        a=self.c
        if not isinstance(y,B):
            return B(*(i*y for i in a))
        b=y.c
        if len(a)>len(b):
            return y*self
        assert len(a)==2
        n=len(b)
        return B(a[0]*b[0],*((j*a[1]*b[j-1]+(n-j)*a[0]*b[j])/n for j in range(1,n)),a[1]*b[-1])

    __rmul__=__mul__

    def __truediv__(self,n):
        return B(*(v/n for v in self.c))

    def __pow__(self,n):
        assert n==2
        return self*self

    def mean(self):
        return sum(self.c)/len(self.c)


A=iv('68.5')
T0,T1=iv('1.8'),iv('1.7')
T2=band('1.65467793842674027029298210556638','4e-23')
T3=band('1.13025358156932349256429537023698','1e-23')
T=(T0-9*T1+32*T2-16*T3)/8
LAYERS=(1,-9,16,-8)
MX=A+2*((T-T0)**2-9*(T-T1)**2+32*(T-T2)**2-16*(T-T3)**2)
ZERO=iv(0)
BASE=list(map(iv,['0','.5','.53','.53','.55','.58','.58','.60','.63','.63','.65']))


def coeff(ns,offset):
    m,b,a=A,ZERO,0
    for count in ns:
        for c,k,t in zip(LAYERS[count+offset:],(1,1,2,2),(T0,T1,T2,T3)):
            m+=k*c*(T-t)**2
            b+=k*c*(T-t)
            a+=k*c
    return m,b,a


def arm(z,U):
    # Positions and speeds each ordered as u,w,s,r,y,g,f,l
    u,w,s,r,y,g,f,l=U[:8]
    pu,p,ps,pr,q,pg,pf,v=U[8:16]
    c,o,h,d,e,j=U[16:]
    wu,wz,sw,su,yr,yw,gy,gr,lf,ly=w-u,w-z,s-w,s-u,y-r,y-w,g-y,g-r,l-f,l-y
    mw=A+3*wu**2-8*wz**2
    ms=A+sw**2-27*su**2
    my=A+3*yr**2-8*yw**2
    mg=A+gy**2-27*gr**2
    ml=A+3*lf**2-8*ly**2
    a,b=p-c,q-d
    m,n=-160*o*a,-160*e*b
    R=-8*mw*wz
    F=[mw*wu-27*ms*su,
       mw*(8*wz-3*wu)+3*ms*sw-8*my*yw-a,
       ms*(27*su-sw),
       my*yr-27*mg*gr,
       my*(8*yw-3*yr)+m+3*mg*gy-8*ml*ly-b,
       mg*(27*gr-gy),
       ml*lf,ml*(8*ly-3*lf)+n,
       a-m,160*a*(q-c),a**2,
       b-n,160*b*(v-d),b**2]
    rates=U[8:16]+[x/1000 if i in (2,5,8,11) else x for i,x in enumerate(F)]
    return rates,R,[-a,m,F[8],F[9],-b,n,F[11],F[12],F[1],F[4],F[7]],(
        F,[mw,ms,my,mg,ml],[wu,wz,sw,su,yr,yw,gy,gr,lf,ly,u-z,r-w,f-y])


def signal(ns,drive):
    mz0,bz,az=coeff(ns,0)
    mv0,bv,av=coeff(ns,1)
    def rhs(X):
        x,z,v=X[:3]
        U=X[3:11]+X[14:]
        rates,R,AUX,_=arm(z,U)
        mz=mz0+2*bz*z+az*z**2+3*(z-x)**2
        mv=mv0+2*bv*v+av*v**2+(v-z)**2-27*(v-x)**2
        fx=-16*(MX+16*x**2)*x+mz*(z-x)-27*mv*(v-x)
        fz=-mz*(bz+az*z+3*(z-x))+3*mv*(v-z)+R
        fv=-mv*(bv+av*v+(v-z)-27*(v-x))
        dz=fz if drive is None else iv(2*drive)
        return X[11:14]+rates[:8]+[fx,dz,fv/1000]+rates[8:], [fz,ZERO if drive is None else dz-fz]+AUX
    return rhs


def reference(X):
    # Centre plus minus. Interval copies include all independent states.
    d,p=X[:2]
    U=X[2:24]
    V=X[24:]
    F,R,M,A1=arm(BASE[1]+d,U)
    G,Sr,N,A2=arm(BASE[1]-d,V)
    loads=[R,Sr,R-Sr]+M+N+A1[0]+A2[0]
    if isinstance(d,I):
        for _,ms,dist in (A1,A2):
            assert all(m.inside(68,69) for m in ms)
            assert all(v.lo>0 for v in dist)
    return [p,(R-Sr)/1000]+F+G, loads


N=160
H=Q(1,100)
dt=H/N
step=iv(dt)
span=I(0,step.hi)
eps,eta=Q('1e-6'),Q('1e-5')
mot=[band(0,eta),band(10,eta),I(0,iv(eps).hi)]*2
seed=[band(x,eps) for x in BASE]+[band(0,eta)]*11+mot
sensors=(15,18,21)
ref_sensors=(11,14,17)


def solve(rhs,x,radii,rotors):
    hist=[]
    total=None
    for i in range(N):
        box=[u+r for u,r in zip(x,radii,strict=True)]
        F,loads=rhs(box)
        assert all((step*f).mag()<r.hi for f,r in zip(F,radii,strict=True))
        for _ in range(2):
            box=[u+span*f for u,f in zip(x,F,strict=True)]
            F,loads=rhs(box)
        assert all(y.mag()<25000*S for y in loads)
        for j in rotors:
            assert box[j].inside(0,12) and box[j+1].mag()<S
        tube=box+loads
        total=list(map(join,total,tube)) if total else tube
        hist.append((x,F,box))
        chords=[B(u,u+step*f) for u,f in zip(x,F,strict=True)]
        G,_=rhs(chords)
        x=[u+step*(g.mean() if isinstance(g,B) else g) for u,g in zip(x,G,strict=True)]
    return hist,total


def event(hist,j):
    # Integrated phase of the signal rotor. W,Y use the first, L the second.
    mark=band('.075',2*eps)
    lag=iv('5e-8')
    phi=ZERO
    times=None
    for i,(_,_,box) in enumerate(hist):
        speed=box[j]
        assert speed.lo>0
        if i*dt<=Q('.008334'):
            assert speed.inside(9,11)
        p=phi+step*speed
        if p.hi>=mark.lo and phi.lo<=mark.hi:
            # delta t = (mark - phi)/average speed
            a=max(0,(mark.lo-phi.hi)*S//speed.hi)
            b=min(step.hi,-((phi.lo-mark.hi)*S//speed.lo))
            assert a<=b
            v=iv(i*dt)+I(a,b)+I(0,lag.hi)
            times=join(times,v) if times else v
        phi=p
    assert phi.lo>mark.hi and times.inside('.006818','.008334')
    assert 2*eps/9+Q('5e-8')<Q('3e-7')
    return times


def contrast(hist,other,j,k,window):
    acc=0
    D=None
    for i,((x,f,_),(y,g,_)) in enumerate(zip(hist,other,strict=True)):
        local=window-iv(i*dt)
        if local.lo>span.hi or local.hi<0:
            continue
        t=I(max(0,local.lo),min(span.hi,local.hi))
        d=x[j]-y[k]+t*(f[j]-g[k])
        acc=max(acc,g[k].mag())
        D=join(D,d) if D else d
    err=iv('2.003e-5')+iv('3e-7')*I(0,acc)
    return D,D+I(-err.hi,err.hi),I(0,acc)


def same_time(large,small,other):
    # Counterfactual common S time in the whole N904 interval.
    # The two reference preparations and both pairs of errors are independent.
    peak=[max(g[k].mag() for _,g,_ in other) for k in ref_sensors]
    err=[iv('2.003e-5')+iv('3e-7')*I(0,a) for a in peak]
    window=I(iv('.006818').lo,iv('.008334').hi)
    out=None
    for i,((x,f,_),(u,r,_),(y,g,_)) in enumerate(zip(large,small,other,strict=True)):
        local=window-iv(i*dt)
        if local.lo>span.hi or local.hi<0:
            continue
        t=I(max(0,local.lo),min(span.hi,local.hi))
        rows=[]
        for j,k,o,e in zip(sensors,ref_sensors,(-1,1,-1),err,strict=True):
            d=x[j]-u[j]-(y[k]-y[k])+t*(f[j]-r[j]-(g[k]-g[k]))
            rows.append(o*d+I(-2*e.hi,2*e.hi))
        out=list(map(join,out,rows)) if out else rows
    assert all(v.lo>0 for v in out)
    return [fmt(v)[0] for v in out]


def profiles():
    cells=list(product(range(3),range(3,6)))
    mats={tuple(sum(p[i]+3==j for p in rounds) for i,j in cells)
          for rounds in product(permutations(range(3)),repeat=3)}
    assert len(mats)==55
    out,counts,keys={},Counter(),set()
    for m in sorted(mats):
        edges=[p for p,n in zip(cells,m) for _ in range(n)]
        for idx in combinations(range(9),3):
            triple=tuple(edges[i] for i in idx)
            degree=Counter(u for pair in triple for u in pair)
            if degree[2] or degree[5]:
                continue
            keys.add(tuple(degree[i] for i in range(6)))
            ns=tuple(sorted(degree.values()))+(0,0)
            shared=len(set.intersection(*map(set,triple)))
            assert out.setdefault(shared,ns)==ns
            counts[shared]+=1
    assert counts=={0:232,1:48,2:16} and len(keys)==16
    return [out[i] for i in range(3)]


def run():
    if not __debug__: raise SystemExit("Run without -O")
    rad=[band(0,r) for r in [
        '.005','.003','.0003','.002','.001','.0003','.002','.001','.0003','.0003','.004',
        '.4','.25','.003','.15','.06','.001','.15','.30','.001','.005','1.5',
        '.001','.02','.001','.002','.30','.001']]
    pair=[band(0,eps),band(0,eta)]+(seed[3:11]+seed[14:])*2
    rr=[band(0,'.0001'),band(0,'.001')]+(rad[3:11]+rad[14:])*2
    other,ref=solve(reference,pair,rr,(19,22,41,44))
    groups=[]
    for n,ns in enumerate(profiles()):
        total=None
        modes={}
        for drive in (0,-50,50,100,None):
            x=seed[:]
            if drive is not None:
                x[1],x[12]=BASE[1],ZERO
            hist,tube=solve(signal(ns,drive),x,rad,(23,26))
            assert len(tube)==41
            total=list(map(join,total,tube)) if total else tube
            windows=[event(hist,j) for j in (23,26)]
            raw,read,acc=zip(*(contrast(hist,other,j,k,windows[i//2])
                               for i,(j,k) in enumerate(zip(sensors,ref_sensors))))
            if drive!=0:
                sign=(1 if n else -1) if drive is None else (1 if drive>0 else -1)
                for i,(_,_,box) in enumerate(hist):
                    if i*dt>=H/2:
                        assert ((box[1]-BASE[1])*sign).lo>iv('.0005').hi
            if drive==50:
                small=read
                prior=hist
            if drive==100:
                lower=same_time(hist,prior,other)
                gap=[(r-s)*p for r,s,p in zip(read,small,(-1,1,-1))]
            tag='C' if drive is None else str(drive)
            modes[tag]=dict(raw=list(map(fmt,raw)),read=list(map(fmt,read)),
                            times=list(map(fmt,windows)),acceleration_plus=list(map(fmt,acc)))
        groups.append(dict(ns=ns,modes=modes,tube=list(map(fmt,total)),gap=list(map(fmt,gap)),gap_lower=lower))
    return dict(N=N,profiles=groups,reference=list(map(fmt,ref)),counts=[232,48,16],matrices=55,signatures=16)


if __name__=='__main__':
    print(json.dumps(run(),indent=2,sort_keys=True))
