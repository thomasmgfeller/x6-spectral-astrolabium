# SPDX-License-Identifier: Apache-2.0
"""N24. Post-opening control by exact rational arithmetic, no decimal library."""
from hashlib import sha256
from pathlib import Path
from fractions import Fraction as Q
from itertools import product
from math import isqrt
from random import Random
import json

if not __debug__:
    raise SystemExit('Run without -O')
root = Path(__file__).resolve().parent
grid = 10**38
times = (1, 3, 6)
digits = (9, 5)
indices = {'G': (0, 3), 'P': (0, 1, 3), 'K': (0, 1, 2, 3)}


def sqrt_bounds(x):
    assert x >= 0
    i = isqrt(int(x * grid**2))
    return Q(i, grid), Q(i+1, grid)


def cbrt_bounds(x):
    assert x > 0
    a = int(x * grid**3)
    lo, hi = 0, 1 << ((a.bit_length()+2)//3)
    while hi-lo > 1:
        mid = (hi+lo)//2
        if mid**3 > a:
            hi = mid
        else:
            lo = mid
    assert lo**3 <= a < hi**3
    return Q(lo, grid), Q(hi, grid)


def reference(m, t):
    # Expand the square before bounding the single radical.
    ll, hh = sqrt_bounds(2000*m)
    center = 1000 + Q(9, 2)*m*t*t
    a = cbrt_bounds(center-3*t*hh)[0]
    b = cbrt_bounds(center-3*t*ll)[1]
    return (a, b), (m/b**2, m/a**2)


def y_bounds(obs, t):
    # y=y0-t*speed. Do not assume speed strictly positive in vacuum.
    l, h = sqrt_bounds(obs[0]**3)
    u, v = sqrt_bounds(obs[3]**3)
    slow = max(Q(0), (l-v)*Q(8, 3))
    fast = (h-u)*Q(8, 3)
    assert obs[0] >= obs[3] and fast >= slow
    a = cbrt_bounds((l-fast*t)**2)[0]
    b = cbrt_bounds((h-slow*t)**2)[1]
    assert l-fast*t > 0
    return (obs[0]-b, obs[0]-a), (2*slow**2/(9*b**2), 2*fast**2/(9*a**2))


def newton(obs, nodes, t):
    # Divided differences at actual times, then nested evaluation of p,p',p''.
    x = [Q(j, 8) for j in nodes]
    c = [Q(obs[j]) for j in nodes]
    for k in range(1, len(x)):
        for i in range(len(x)-1, k-1, -1):
            c[i] = (c[i]-c[i-1])/(x[i]-x[i-k])
    p, dp, ddp = c[-1], Q(0), Q(0)
    for i in range(len(x)-2, -1, -1):
        z = t-x[i]
        p, dp, ddp = c[i]+z*p, p+z*dp, 2*dp+z*ddp
    return obs[0]-p, -ddp


def check(interval, recorded, n=14):
    lo, hi = interval
    assert lo <= hi and type(recorded) is int
    assert round(lo*10**n) == recorded == round(hi*10**n)


def rows(name, width, keys):
    data = json.loads((root/name).read_text())
    d = {tuple(r[:width]): r[width:] for r in data}
    assert len(d) == len(data) and set(d) == set(keys)
    return d


def audit():
    for name in ('Prognosesiegel.txt', 'Startwert.sha256'):
        for line in (root/name).read_text().splitlines():
            digest, filename = line.split()
            assert digest == sha256((root/filename).read_bytes()).hexdigest()
    rng = Random(int((root/'seed.txt').read_text(), 16))
    step = 10**12//20
    masses = [rng.randrange(i*step, (i+1)*step) for i in range(4, 36)] + [0]
    rng.shuffle(masses)
    ids = {f'B{i:02d}': v for i, v in enumerate(masses)}
    early = rows('inputs.json', 2, product(ids, digits))
    late = rows('targets.json', 3, [(k, v, t) for k, v in ids.items() for t in times])
    pred = rows('forecast.json', 4, product(ids, digits, times, 'GPKY'))
    for key, v in ids.items():
        mass = Q(v, 10**12)
        for t in times:
            for pair, value in zip(reference(mass, t), late[key, v, t], strict=True):
                check(pair, value)
        for n in digits:
            row = early[key, n]
            assert len(row) == 4
            for i, value in enumerate(row):
                check(reference(mass, Q(i, 8))[0], value, n)
            obs = [Q(x, 10**n) for x in row]
            for t in times:
                for symbol, nodes in indices.items():
                    for x, value in zip(newton(obs, nodes, t), pred[key, n, t, symbol], strict=True):
                        check((x, x), value)
                for pair, value in zip(y_bounds(obs, t), pred[key, n, t, 'Y'], strict=True):
                    check(pair, value)
    print('rounded scalars | early', 4*len(early), '| late', 2*len(late), '| forecasts', 2*len(pred))
    print('method time | path acceleration | same with R0 exact')
    for symbol, nodes in indices.items():
        for t in times:
            weights = [newton([int(i == j) for i in range(4)], nodes, t) for j in range(4)]
            norms = []
            for fixed in (False, True):
                norm = tuple(sum(map(abs, col)) for col in zip(*weights[int(fixed):]))
                vertices = list(product((0,) if fixed else (-1, 1), *[(-1, 1)]*3))
                assert norm == tuple(max(col) for col in zip(*(newton(v, nodes, t) for v in vertices)))
                norms.extend(norm)
            print(symbol, t, *norms)
    print('PASS N24 | exact rounding audit and vertex checks | internal only')


if __name__ == '__main__':
    audit()
