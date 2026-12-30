# SPDX-License-Identifier: Apache-2.0
"""N909. Enclose solutions by residual barriers for local polynomial paths."""
from fractions import Fraction as Q
import json
from pathlib import Path
import sys

D = 10**44


def upper(a, b):
    return -((-a)//b)


def interval(x, width=0):
    a, b = (Q(x)-Q(width))*D, (Q(x)+Q(width))*D
    return (a//1, -(-b//1))


def times(x, y):
    a, b = x
    c, d = y
    v = a*c, a*d, b*c, b*d
    return min(v)//D, upper(max(v), D)


def hull(a, b):
    return min(a[0], b[0]), max(a[1], b[1])


def decimals(e, digits=14):
    def fmt(x):
        return ('-' if x < 0 else '') + f'{abs(x)//unit}.{abs(x)%unit:0{digits}d}'
    unit = 10**digits
    return [fmt(e[0]*unit//D), fmt(upper(e[1]*unit, D))]


class P:
    """Full polynomial. Each coefficient is an outward rounded integer pair."""
    def __init__(self, coefficients):
        self.c = coefficients

    def __add__(self, other):
        a, b = self.c, poly(other).c
        m = min(len(a), len(b))
        return P([(x+u, y+v) for (x,y), (u,v) in zip(a,b)]+a[m:]+b[m:])

    __radd__ = __add__

    def __neg__(self):
        return P([(-y,-x) for x,y in self.c])

    def __sub__(self, other):
        return self + (-poly(other))

    def __rsub__(self, other):
        return (-self) + other

    def __mul__(self, other):
        a, b = self.c, poly(other).c
        result = [(0,0)]*(len(a)+len(b)-1)
        for i, x in enumerate(a):
            for j, y in enumerate(b):
                u, v = times(x,y)
                r, s = result[i+j]
                result[i+j] = (r+u, s+v)
        return P(result)

    __rmul__ = __mul__

    def __truediv__(self, b):
        assert isinstance(b,int) and b>0
        return P([(x//b,upper(y,b)) for x,y in self.c])

    def range(self):
        a,b = self.c[0]
        for x,y in self.c[1:]:
            a += min(x,0)
            b += max(y,0)
        return a,b


def poly(x):
    if isinstance(x,P):
        return x
    return P([interval(x)])


A = poly('68.5')
v0 = P([interval('1.13025358156932349256429537023698', '1e-23')])
l0 = P([interval('1.65467793842674027029298210556638', '4e-23')])
q0, r0 = poly('1.7'),poly('1.8')
T = (r0-9*q0+32*l0-16*v0)/8
anchors = ((r0,1),(q0,1),(l0,2),(v0,2))
C = 1,-9,16,-8
M = A+2*sum(c*m*(T-a)*(T-a) for c,(a,m) in zip(C,anchors))

def field(y, free):
    # Potential gradient aggregated by equal coordinates, then split per copy.
    # x z v u w s r y g f l, momenta / inertia, two motors
    x,z,v,u,w,s,r,a,g,f,l = y[:11]
    ns = (1,2,3,0,0) if free else (1,1,2,2,0,0)
    links = (
        [(16, None, x)],
        [(3,0,z-x)],
        [(1,1,v-z),(-27,0,v-x)],
        [],
        [(3,3,w-u),(-8,1,w-z)],
        [(1,4,s-w),(-27,3,s-u)],
        [],
        [(3,6,a-r),(-8,4,a-w)],
        [(1,7,g-a),(-27,6,g-r)],
        [],
        [(3,9,l-f),(-8,7,l-a)])
    for i in (1,2):
        for n in ns:
            for c,(t,m) in zip(C[n+i-1:],anchors):
                links[i].append((c*m,None,T+y[i]-t))
    mult = (3,1,3,3,1,3,3,1,3,3,1)
    F = [poly(0)]*11
    for i,row in enumerate(links):
        mass = (M if i==0 else A)+sum(c*d*d for c,j,d in row)
        for c,j,d in row:
            force = mult[i]*c*mass*d
            F[i] -= force
            if j is not None:
                F[j] += force
    F = [p/n for p,n in zip(F,mult,strict=True)]
    for i in (2,5,8):
        F[i] /= 1000
    loads = [F[1],poly(0) if free else -F[1]]
    if not free:
        F[1] = poly(0)
    extras = []
    for i,k in ((4,22),(7,25)):
        left,right = y[11+i]-y[k], y[14+i]-y[k]
        drive = -160*left*y[k+1]
        torque = 160*left*right
        F[i] -= left
        F[i+3] += drive
        extras.extend([(left-drive)/1000,torque,left*left])
        loads.extend([-left,drive,left-drive,torque])
    return y[11:22]+F+extras, loads+[F[4],F[7],F[10]]


def initial(sign):
    pos = ('0','.50','.53','.53','.55','.58','.58','.60','.63','.63','.65')
    y = list(pos)+[0]*11+[0,10,0]*2
    y[15] = Q(sign,100000)
    y[22] = -y[15]
    return [interval(t) for t in y]


def step(box, free, dt):
    # Construct a trial path. Its accuracy is certified only by the residual.
    def mid(v):
        m = sum(v)//2
        return m,m
    path = [P([mid(t)]) for t in box]
    for k in range(11):
        forces,_ = field(path,free)
        for p,f in zip(path,forces,strict=True):
            p.c.append(mid((f*dt/(k+1)).c[k]) if k<len(f.c) else (0,0))
    start = [max(p.c[0][0]-x,y-p.c[0][0]) for (x,y),p in zip(box,path,strict=True)]
    radii = [2*x+10**15 for x in start]
    # At each instant the extra interval in the constant term may be
    # chosen independently. It bounds deviations from the entire path.
    for iteration in range(40):
        lifted = [p+P([(-r,r)]) for p,r in zip(path,radii,strict=True)]
        forces,loads = field(lifted,free)
        bounds = []
        for p,f,e in zip(path,forces,start,strict=True):
            derivative = P([(j*x,j*y) for j,(x,y) in enumerate(p.c) if j])
            defect = (f*dt-derivative).c
            bounds.append(e+sum(upper(max(abs(x),abs(y)),j+1)
                                for j,(x,y) in enumerate(defect)))
        if all(b<r for b,r in zip(bounds,radii,strict=True)):
            break
        radii = [max(r,b+b//4+1) for b,r in zip(bounds,radii,strict=True)]
    else:
        raise ArithmeticError('No residual enclosure')
    endpoint = [(sum(x for x,_ in p.c)-b,sum(y for _,y in p.c)+b)
                for p,b in zip(path,bounds,strict=True)]
    tube = [p.range() for p in lifted+loads]
    assert all(-25000*D < x <= y < 25000*D for x,y in tube[28:])
    for i in (23,26):
        assert 0 < tube[i][0] <= tube[i][1] < 12*D and tube[i+1][1]<D
    return endpoint, tube, max(radii)

def run_path(sign,free):
    y = initial(sign)
    start = 0
    hits = {}
    total = None
    radius = 0
    for t in (1000,2000,3000,4000,5000,5480,5490,6000,7000,8000,9000,10000):
        y, box, r = step(y,free,Q(t-start,10**6))
        radius = max(radius,r)
        total = box if total is None else list(map(hull,total,box))
        hits[t] = y[21]
        start = t
    return hits, total, radius


def subtract(u,v):
    return u[0]-v[1],u[1]-v[0]


def run():
    if not __debug__:
        raise RuntimeError('Run without -O')
    n, nt, nr = run_path(-1, False)
    m, mt, mr = run_path(1, False)
    r, rt, rr = run_path(0, False)
    c, ct, cr = run_path(0, True)
    zero = subtract(n[10000],m[10000])
    left = subtract(c[5480],r[5480])
    right = subtract(c[5490],r[5490])
    assert right[1]<zero[0]<zero[1]<left[0]<0
    # Only the graph checks below depend on previous software.
    sys.path.insert(0,str(Path(__file__).resolve().parent))
    import dritte
    from dritte import replay, k
    assert k.D % D == 0
    def convert(v):
        return k.I(v[0]*(k.D//D),v[1]*(k.D//D))
    def graph(M,sel,tube):
        peak,force,lo,hi = replay(M,sel,(list(map(convert,tube)),None))
        return dict(peak=peak,load=force,weights=dritte.limits(k.I(lo,hi),12))
    for tube in (mt,rt):
        z,u,w = map(convert,(tube[1],tube[3],tube[4]))
        assert (8*(k.iv(k.A)+3*(w-u)**2-8*(w-z)**2)*(w-z)).mag()<25000*k.D
    mat0 = ((0,3),)*3+((1,4),)*3+((2,5),)*3
    mat1 = ((0,3),)*2+((0,4),(1,3))+((1,4),)*2+((2,5),)*3
    assert {mat0,mat1} <= set(dritte.tables())
    return dict(zero_end=decimals(zero),yes_left=decimals(left),yes_right=decimals(right),
                max_path_radius=decimals((0,max(nr,mr,rr,cr)),22)[1],
                zero_graph=graph(mat0,(0,1,3),nt),yes_graph=graph(mat1,(0,1,2),ct))


if __name__ == '__main__':
    print(json.dumps(run(),sort_keys=True,indent=2))
