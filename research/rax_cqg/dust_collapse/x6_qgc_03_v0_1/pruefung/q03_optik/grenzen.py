"""X6-QGC-03. Exact rational budgets. Numerical Jones checks are separate."""
import cmath
import itertools
import math
from fractions import Fraction as F

PI_UP = F(355, 113)
SQ3_UP = F(1732051, 10**6)
M = 10**12


def require(ok, msg):
    if not ok:
        raise ValueError(msg)


def sqrt_up(x):
    """Smallest multiple of 1/M above or equal to sqrt(x)."""
    s = math.isqrt((x.numerator * M**2) // x.denominator)
    return F(s + (F(s, M)**2 < x), M)


def decimal_up(x, digits=9):
    n = -((-x.numerator * 10**digits) // x.denominator)
    return f'{n // 10**digits}.{n % 10**digits:0{digits}d}'


def budget(axis_deg, waves, scalar=F(0)):
    """Common bounds, independently variable at each plate and each spot.
    scalar is a bound in radians on the residual V-H scalar phase, counted once.
    """
    a, t = PI_UP * axis_deg / 180, PI_UP * waves
    require(0 <= a < 1 and 0 <= t < 1 and scalar >= 0, 'domain')
    u, v = a / (1 - a*a/2), t / (1 - t*t/2)
    h2 = u*u + v*v
    require(3*h2 < 1, 'diagonal')
    leak = (2*sqrt_up(h2) + v)**2
    require(leak < 1, 'centre')
    longitudinal = 4*a
    correction = 2*u*v + 3*SQ3_UP*h2 / (2*(1-3*h2))
    phase = 2*(longitudinal + correction) + scalar
    # sqrt(1-L) >= 1 - L/(2-L), using sqrt(1-L) >= 1-L.
    imbalance = leak / (2 - leak/(2-leak))**2
    distance = sqrt_up(imbalance**2 + (phase/2)**2)
    return leak, longitudinal, correction, phase, imbalance, distance


def max_grid(f, upper):
    """Monotone certificate, not the physical optimum."""
    lo, hi = 0, upper
    require(f(lo) and not f(hi), 'inverse bracket')
    while hi-lo > 1:
        k = (lo+hi)//2
        if f(k):
            lo = k
        else:
            hi = k
    require(f(lo) and not f(lo+1), 'inverse check')
    return lo


def exact_report():
    # Alternating series enclosure of Machin's identity, no floating pi.
    def arc(q, n):
        return sum(F((-1)**k, (2*k+1)*q**(2*k+1)) for k in range(n))
    require(16*arc(5, 9)-4*arc(239, 4) < PI_UP and SQ3_UP**2 > 3, 'constants')
    print('X6-QGC-03 | DESIGN_ONLY | Hardware NOT_RUN | P3 HOLD')
    print('Rationale Obergrenzen, aufgerundet. a [Grad], f [Wellen], s [rad].')
    print('a f s | L | A | B | relative Phase [rad] | g | D')
    a, f = F(1, 10), F(1, 100)
    for x,y,s in [(a,0,0),(0,f,0),(a,f,0),(a,f,6*PI_UP*f),
                  (a,f/3,0),(a/2,f/3,0),(a/2,f/2,0),(a/2,f/2,F(1,100))]:
        print(x,y,s,'|',' | '.join(decimal_up(z) for z in budget(F(x), F(y), F(s))))
    L, _, _, _, _, D = budget(a,f)
    require(L < F(9,1000) and D < F(1,100), 'three plate example')
    inverse(a,f,F(1,100))
    inverse(a/2,f/2,F(1,200))


def inverse(a,f,limit):
    print('Rastergrenze L,D <=',limit,'bei a =',a,'Grad, f =',f,'Wellen, s = 0. Je eine Variable.')

    def ok(x,y,s):
        r = budget(x,y,s)
        return max(r[0], r[-1]) <= limit
    for x,y,z,label in [
        (None,f,0,'a in Mikrograd'),
        (a,None,0,'f in Nanowellen'),
        (a,f,None,'s in Nanorad'),
        (None,F(1,300),0,'a in Mikrograd bei f=1/300')]:
        idx = [x,y,z].index(None)
        def test(k):
            args = [x,y,z]
            args[idx] = F(k,[10**6,10**9,10**9][idx])
            return ok(*args)
        print(label, max_grid(test,[300000,30000000,50000000][idx]))


# Independent numerical propagation. All angles here are in radians.
pi = math.pi
p = pi/4
a0, r0 = pi/1800, pi/50


def column(phi, start, offsets, four=False, full=False):
    # Each spot has its own Jones matrices. Input 0 = H, input 1 = V.
    angles = (p, (p+phi/4) % (pi/2), p if four else -p) + ((p,) if four else ())
    delays = (pi/2, pi, pi/2) + ((pi,) if four else ())
    h,v = ((1,0),(0,1))[start]
    for theta, delta, (da,dr) in zip(angles,delays,offsets,strict=True):
        u,w = math.cos(theta+da),math.sin(theta+da)
        e = cmath.exp(1j*(delta+dr)/2)
        x,y = (u*h+w*v)/e, (-w*h+u*v)*e
        h,v = u*x-w*y, w*x+u*y
        if full:
            h,v = e*h,e*v
    same,center = ((h,v),(v,h))[start]
    require(abs(abs(same)**2+abs(center)**2-1)<2e-14,'norm')
    return center,abs(same)**2


def metrics(phi,h,v):
    # Individual H/V centre amplitudes after BD2, before W(22.5 deg).
    c,lh = h
    b,lv = v
    total = abs(c)**2+abs(b)**2
    if total < 1e-26:
        return None,None,None
    d = abs(c-b*cmath.exp(-1j*phi))/(abs(c)+abs(b))
    y0 = .5-(c.conjugate()*b).imag/total
    phase = None if min(abs(b),abs(c)) < 1e-13 else cmath.phase(b*c.conjugate()*cmath.exp(-1j*phi))
    return d,y0,phase


def checks():
    print('Numerische Gegenproben, keine Intervallbeweise.')
    z = (0.,0.)
    def test(phi,first,second,**kw):
        h = column(phi,0,first,**kw)
        v = column(phi,1,second,**kw)
        return h[1],v[1],*metrics(phi,h,v)
    def close(x,y):
        require(abs(x-y)<4e-13,(x,y))
    def show(tag,res):
        print(tag,'|',' | '.join('undef' if x is None else f'{x if abs(x)>1e-12 else 0.:.9f}' for x in res))
    print('Fall | L_H | L_V | D_max | p0(Y,+) | Phasenfehler')
    e = (z,(a0,0.),z)
    x = test(pi/2,e,e)
    close(x[0],0)
    close(x[4],4*a0)
    show('W-Achse',x)
    e = ((-a0,0.),(a0,0.),(-a0,0.))
    x = test(0,e,e)
    close(x[0],math.cos(4*a0)**2*math.sin(2*a0)**2)
    close(x[-1],2*math.atan(math.tan(4*a0)/math.cos(2*a0)))
    require(.5-x[3]>.005,'angle witness')
    show('drei Achsen',x)
    w = (0.,r0)
    e = (w,w,(0.,-r0))
    x = test(0,e,(z,)*3)
    close(x[0], math.sin(1.5*r0)**2)
    close(x[1],0)
    show('drei lokal',x)
    x = test(0,(w,)*4,(w,)*4,four=True)
    close(x[0], math.sin(2*r0)**2)
    require(x[0]>.01,'four plate witness')
    show('vier gemeinsam',x)
    x = test(0,((0.,-r0),z,(0.,-r0)),(w,z,w),full=True)
    close(x[0]+x[1],0)
    close(x[3],.5-.5*math.sin(2*r0))
    show('lokales J',x)
    n = (z,(0.,-pi),z)
    x = test(0,n,(z,)*3)
    require(x[-1] is None and x[-3]>.999999,'one zero')
    show('ein Nullzweig',x)
    x = test(0,n,n)
    require(x[-3:] == (None,)*3,'two zeros')
    show('zwei Nullzweige',x)
    high = [0.,0.,0.]
    L,A,B,P,g,D = map(float,budget(F(1,10),F(1,100)))
    corners = list(itertools.product(itertools.product((-a0,a0),(-r0,r0)),repeat=3))
    for k in range(32):
        phi = k*pi/16
        for j in (0,1):
            close(column(phi,j,(z,)*3)[1],0)
        h,v = ([column(phi,j,e) for e in corners] for j in (0,1))
        for first,second in itertools.product(h,v):
            d,y,err = metrics(phi,first,second)
            high[0] = max(high[0],first[1],second[1])
            high[1] = max(high[1],abs(err))
            high[2] = max(high[2],d)
    require(all(x<=limit for x,limit in zip(high,(L,P,D),strict=True)),high)
    print('32 x 64 x 64 lokale Ecken | Maxima L, abs(Phase), D',
          ' '.join(f'{v:.9f}' for v in high))


if __name__ == '__main__':
    exact_report()
    checks()
