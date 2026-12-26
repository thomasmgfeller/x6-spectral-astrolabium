# SPDX-License-Identifier: Apache-2.0
"""N42. Rational round trips and outward interval bounds. Time runs oldest first."""
from fractions import Fraction as Q
from itertools import product
from math import isqrt

C = (-8, 16, -9, 1)
T = tuple(map(Q, range(1, 5)))
V = tuple(Q(k, 8) for k in (32, -16, 2, 1))
P = sum(V)
S = 10**180


class Box:
    """Closed interval [l/S,h/S], exact integer arithmetic."""
    def __init__(self, l, h):
        assert isinstance(l, int) and isinstance(h, int) and l <= h
        self.l, self.h = l, h

    def __neg__(self):
        return Box(-self.h, -self.l)

    def __add__(self, x):
        x = box(x)
        return Box(self.l+x.l, self.h+x.h)

    __radd__ = __add__

    def __sub__(self, x):
        return self + (-x)

    def __rsub__(self, x):
        return x + (-self)

    def __mul__(self, x):
        x = box(x)
        a = [u*v for u in (self.l, self.h) for v in (x.l, x.h)]
        return Box(min(a)//S, -(-max(a)//S))

    __rmul__ = __mul__

    def __truediv__(self, x):
        x = box(x)
        assert x.l > 0
        a = [(u*S, v) for u in (self.l, self.h) for v in (x.l, x.h)]
        return Box(min(u//v for u,v in a), max(-(-u//v) for u,v in a))

    def root(self):
        assert self.l > 0
        return Box(isqrt(self.l*S), isqrt(self.h*S-1)+1)

    def contains(self, x):
        return self.l <= x*S <= self.h


def box(x):
    if isinstance(x, Box):
        return x
    return Box(int(x*S//1), -int(-x*S//1))


def dot(x, y):
    return sum(a*b for a,b in zip(x, y, strict=True))


def check(t, p, u, q, w):
    d = [u[3]-s for s in t]
    for r in (sum(p)-sum(q), dot(u,q)-dot(t,p)-19*w,
              19+dot(C, [x*x for x in d]), p[0]-8*d[0]*w):
        assert r.contains(0) if isinstance(r, Box) else r == 0


def ahead(t, p):
    B = dot(C, t)
    assert B != 0
    y = (19+dot(C, [x*x for x in t]))/(2*B)
    assert y > t[-1]
    w = p[0]/(8*(y-t[0]))
    assert 0 < w < 1
    u = t[1:]+(y,)
    q = tuple(p[i]+C[i]*(y-t[i])*w for i in (1,2,3))+(B*w,)
    check(t, p, u, q, w)
    return u, q, w


def clock(u):
    a,b,c = [u[3]-s for s in u[:3]]
    R = (19+16*a*a-9*b*b+c*c)/8
    if isinstance(R, Box):
        if R.h <= (a*a).l:
            raise ValueError('order')
        assert R.l > (a*a).h
        d = R.root()
    else:  # used only for rational images
        assert R > a*a
        d = Q(isqrt(R.numerator), isqrt(R.denominator))
        assert d*d == R
    B = 8*d-16*a+9*b-c
    assert B.l > 0 if isinstance(B, Box) else B != 0
    return (u[3]-d,)+u[:3], (d,a,b,c,B)


def back(u, q):
    t, (d,a,b,c,B) = clock(u)
    w = q[3]/B
    if isinstance(w, Box):
        if w.h <= 0 or w.l >= S:
            raise ValueError('weight')
        assert 0 < w.l <= w.h < S
    elif not 0 < w < 1:
        raise ValueError('weight')
    p = (8*d*w, q[0]-16*a*w, q[1]+9*b*w, q[2]-c*w)
    check(t, p, u, q, w)
    return t, p, w


def run(move, t, p, limit):
    for i in range(limit):
        try:
            t,p,_ = move(t,p)
        except ValueError as e:
            return i, str(e)
    return limit, 'limit'


def estimate(u, n=96):
    rows = []
    for _ in range(n+3):
        u,(d,a,b,c,B) = clock(u)
        rows.append((8*d, 8*d-16*a, B+c, B))
    W = [None]*n+[Box(0,S)]*3
    for i in reversed(range(n)):
        W[i] = (box(P)-sum(rows[i+j][j]*W[i+j] for j in (1,2,3)))/rows[i][0]
    # Fold the triangular identities for q, newest component first.
    q = []
    for i in (3,2,1,0):
        D,A,E,B = rows[i]
        q = [B*W[i]] + [q[j]+x*W[i] for j,x in enumerate((E-B,A-E,D-A)[:3-i])]
    assert sum(q).contains(P)
    assert all(0 < w.l <= w.h < S for w in W[:4])
    return [j for j,x in enumerate(reversed(q)) if not x.contains(V[j])]


def main():
    # Bounds in units of 0.001 except R (0.000001).
    assert 16*3*6003+9*2*4002+2001 < 8*46000
    assert 6*7994 > 46000
    assert 8*(16096+2114+1115) < 5*31952
    assert 8*19325 < 5*31952 and 32*373 < 31952-19325
    print('cube certified | gap and sequence constants < 5/8 | relative error < 1/32')
    ref = tuple(map(box,V))
    assert run(back,tuple(map(box,(0,1,99,100))),ref,1) == (0,'order')
    assert run(back,tuple(map(box,T)),ref[:3]+(-ref[3],),1) == (0,'weight')
    for move in (ahead,back):
        assert run(move,T,V,32) == (32,'limit')
    print('controls order, weight | uniform 32 each way')
    for i,s in product(range(4),(-1,1)):
        start = tuple(t+Q(s*(j==i),10**6) for j,t in enumerate(T))
        path = [(start,V)]
        for _ in range(5):
            u,q,w = ahead(*path[-1])
            path.append((u,q))
        for target in reversed(path[:-1]):
            u,q,_ = back(u,q)
            assert (u,q) == target
        boxes = tuple(map(box,start))
        count,why = run(back,boxes,ref,32)
        excluded = estimate(boxes)
        print('clock',i,s,'roundtrip 5+5 | direct back',count,why,'| excluded q indices',excluded)
    for i,s in product(range(3),(-1,1)):
        p = tuple(x+Q(s*((j==i)-(j==3)),10**6) for j,x in enumerate(V))
        assert sum(p) == P
        print('gradient',i,s,'ahead',*run(ahead,T,p,32),'back',*run(back,T,p,32))
    print('PASS N42 | fixed open chain | P3 HOLD')


if __name__ == '__main__':
    main()
