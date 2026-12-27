# SPDX-License-Identifier: Apache-2.0
"""N132/133. Exakte Brüche. Alle Dezimalwerte sind nach unten abgerundet."""
from fractions import Fraction as Q
from math import comb

assert __debug__
ROWS = [(-73240, -154481, 80682, -8261, 310600),
        (219720, -136431, 82980, -14105, 318216)]
PULSES = [Q(1), Q(1,1024), Q(1,4096), Q(1,16384), Q(0)]
DELTA = Q(1,2**21)


def fmt(x):
    h = (x*10**9)//1
    return f'{h//10**9}.{h%10**9:09}'


def mul(z, w):
    a,b = z
    c,d = w
    return a*c-b*d, a*d+b*c


def norm(z):
    return abs(z[0])+abs(z[1])


def powers(c):
    zz = [(1,0)]
    for _ in range(64):
        zz.append(mul(zz[-1],c))
    return zz


def certificate(d, plus):
    eps = Q(1,10**6)
    c = tuple(k*eps for k in ((-364422,0) if plus else (652105,590880)))
    t = 364424*eps if plus else Q(88,100)
    cp = powers(c)
    assert sum(k*k for k in c)<(t-eps)**2
    b = [tuple(sum(comb(i,k)*d[i]*cp[i-k][axis] for i in range(k,9))
               for axis in range(2)) for k in range(9)]
    assert max(map(abs,b[1]))*eps > sum(norm(b[k])*eps**k for k in range(9) if k!=1)
    denom = t**14/(1-t*t)
    if not plus:
        x,y = cp[2]
        r,s = cp[14]
        real = (r*(1-x)-s*y)/((1-x)**2+y*y)
        denom = (denom+real+eps*(14/(1-t*t)+2/(1-t*t)**2))/2
    lower = 1/denom
    assert lower > (Q(119019809,100) if plus else Q(269,100))
    print('L >',fmt(lower),'U >',fmt((1-t)/t**7),'(a=1)')
    # Radius für die Änderung des Polynoms, sofern |u| <= 1.
    if plus:
        lo,hi = c[0]-eps,c[0]+eps
        def value(x):
            return sum(k*x**j for j,k in enumerate(d))
        for _ in range(110):
            mid = (lo+hi)/2
            if value(lo)*value(mid) < 0:
                hi = mid
            else:
                lo = mid
        assert value(lo)*value(hi)<0 and -lo<t and hi<0
        cp = powers(((lo+hi)/2,0))
        eps = (hi-lo)/2
    return [(z[0],z[1],t**(k+1)/(1-t)+eps/(1-t)**2) for k,z in enumerate(cp)]


def poly(a,b):
    out = [0]*(len(a)+len(b)-1)
    for i,v in enumerate(a):
        for k,w in enumerate(b):
            out[i+k] += v*w
    return out


def dot(a,seq):
    return sum(v*w for v,w in zip(a,reversed(seq)))


def step(d,x,p):
    return (128*p-dot(d[1:],x))/Q(d[0])


def gains(d):
    b = []
    for k in range(7):
        b.append(step(d,b,int(k==0)))
    c = [v/128 for v in poly(d,b)]
    c[0] -= 1
    assert not any(c[:7]) and all(c[7:])
    h = [v/128 for v in poly(d,c)]
    m,n,l = (sum(map(abs,w)) for w in (b,c,h))
    print('B1 C1 H1',fmt(m),fmt(n),fmt(l))
    print('Puls Umax',fmt(max(map(abs,c))),'Puls a_max',fmt(1/max(map(abs,c))))
    print('Rasterbeitrag X U',fmt(n*DELTA),fmt(l*DELTA))
    for bits in range(1,64):
        if l < 2**(bits+1):
            print('Fehlerbox allein, Kraft sicher ab Bits',bits)
            break
    return b,c,h


def trial(i,d,kernels,cert,a,rounded,capped):
    b,c,h = kernels
    w,u,e,q = [0]*14,[0]*6,[],[]
    s,r = a,0
    clip = warn = escape = None
    for j in range(64):
        seen = w[-14:-6]
        y = [round(z*2**20)*Q(1,2**20) for z in seen] if rounded else seen
        for uk in u[-6:]:
            y.append(step(d,y,uk))
        ask = dot(d[1:],y)/Q(128)
        applied = max(-1,min(1,ask)) if capped else ask
        if ask != applied and clip is None:
            clip = j
        q.append(applied-ask)
        u.append(applied)
        actual = step(d,w,applied+a*(j==0))
        w.append(actual)
        if warn is None and abs(actual)>Q(1,16):
            warn = j+4
        e.append(round(actual*2**20)*Q(1,2**20)-actual if rounded else 0)
        assert abs(e[-1])<=DELTA
        assert actual == (a*b[j] if j<len(b) else 0) + dot(c,e) + 128*q[-1]/Q(d[0])
        assert applied == (a*c[j] if j<len(c) else 0) + dot(h,e) + dot(d,q)/Q(d[0])
        if capped and escape is None:
            cx,cy,lim = cert[j]
            s,r = s+applied*cx,r+applied*cy
            if s*s+r*r > lim*lim:
                escape = j
    assert not any(u[:13])
    if not rounded and clip is None:
        assert not any(w[21:]) and not any(u[21:])
    peak = max(map(abs,w))
    rest = not any(w[-14:]+u[-6:])
    if capped and i==0:
        k = PULSES.index(a)
        if rounded:
            assert escape == [0,16,9,12,None][k]
            assert clip == [7,17,11,14,None][k]
            assert warn == [8,26,19,23,None][k]
        else:
            assert rest == (a!=1)
    if capped and i==1:
        assert warn is None and escape is None and (rounded or rest)
    print(a,int(rounded),int(capped),clip,warn,escape,fmt(peak),fmt(max(map(abs,u))),
          sum(bool(z) for z in q),int(rest))
    return clip,warn,escape


for i,row in enumerate(ROWS):
    d = row+row[-2::-1]
    print('Sektor', '+-'[i])
    cert = certificate(d,i==0)
    kernels = gains(d)
    print('a Raster Kappe erster_Clip_j Warnung_x_Index Flucht_j maxAbsX maxAbsU Clips Ruhe')
    for a in PULSES:
        for rounded in (False,True):
            for capped in (False,True):
                trial(i,d,kernels,cert,a,rounded,capped)
print('PASS N132–133 | 40 x 64 Schritte | ideal versorgt')
