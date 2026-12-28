# SPDX-License-Identifier: Apache-2.0
"""N178. Enumerate concrete parent subsets using transitive pasts."""
from collections import Counter
from fractions import Fraction as Q
from math import comb

if not __debug__:
    raise SystemExit("Ohne -O starten.")

scale = 10**12
t = 13*scale
x = scale//64
h = t+scale//4
base = 137*scale**2//2
limit = Q(4096*137, 1062)*scale**2
c = (1, -9, 16, -8) + (0,)*78
cases = {"I": "00101/00220/12021/02200/10100",
         "II": "00020/02002/00600/20020/02000",
         "III": "00101/01030/10401/03010/10100"}


def build(rows):
    past, future, times = [], [], []

    def add(lo, hi, *parents):
        k = len(times)
        old = 0
        for p in parents:
            old |= past[p] | (1 << p)
        past.append(old)
        times.append((lo, hi))
        future.append(0)
        for p in range(k):
            if old >> p & 1:
                assert times[p][1] < lo
                future[p] |= 1 << k
        return k

    r = add(-5*scale//4, -5*scale//4)
    for v in range(4):
        r = add(v*scale, v*scale, r)
    arms = []
    for _ in range(2):
        arm = [r]
        for v in range(4, 13):
            arm.append(add(v*scale, v*scale, arm[-1]))
        arms.append(arm)
    tops = []
    for i, row in enumerate(rows.split('/'), 5):
        for j, n in enumerate(row, 5):
            for _ in range(int(n)):
                e = add(t, t, arms[0][i], arms[1][j])
                f = add(t+x, t+x, e)
                g = add(h, h, f)
                tops.append(g)

                def weight(k, time):
                    return base + sum(c[(past[k] & future[p]).bit_count()]
                                      * (time-times[p][0])**2 for p in range(k)
                                      if past[k] >> p & 1)

                # Free e at fixed old times. All earlier terms are exact.
                def reaction(time):
                    own = weight(e, t)*sum(c[(past[e] & future[p]).bit_count()]
                                            * (times[p][0]-t) for p in range(e)
                                            if past[e] >> p & 1)
                    return own + weight(f, t+x)*x - 9*weight(g, time)*(time-t)

                L, H = t+x, h
                while H-L > 1:
                    m = (L+H)//2
                    if reaction(m) > 0:
                        L = m
                    else:
                        H = m
                assert t+x < L < H < h and reaction(L) > 0 > reaction(H)
                times[g] = L, H
    assert len(times) == 77 and len(tops) == 18
    return [past[p] | (1 << p) for p in tops], future, times


def run(name, rows):
    blocks, future, times = build(rows)
    # Table per site and interval size. Exterior predecessors are skipped.
    terms = []
    for lo, hi in times:
        a, b = (h-hi)**2, (h-lo)**2
        terms.append([(min(v*a, v*b), max(v*a, v*b)) for v in c])
    good, bad, high = Counter(), Counter(), Counter()
    past = [0]*(1 << len(blocks))
    for mask in range(1, len(past)):
        bit = mask & -mask
        old = past[mask] = past[mask ^ bit] | blocks[bit.bit_length()-1]
        lo = hi = base
        rest = old
        while rest:
            bit = rest & -rest
            p = bit.bit_length()-1
            rest ^= bit
            a, b = terms[p][(future[p] & old).bit_count()]
            lo += a
            hi += b
        n = mask.bit_count()
        if hi < 0:
            bad[n] += 1
        elif lo > limit:
            high[n] += 1
        else:
            assert 0 < lo <= hi < limit
            good[n] += 1
    assert all(good[n]+bad[n]+high[n] == comb(18, n) for n in range(1, 19))
    assert high.total() == good[1] == 0
    assert all(good[n] == comb(18, n) for n in range(11, 19))
    assert good.total() == {"I": 260330, "II": 259829, "III": 260074}[name]
    print(name, good.total(), bad.total(), high.total())
    print('count', *(good[i] for i in range(1, 19)))


print("N178 | Variante, zulässig, negativ, über eins | count nach Grösse 1 bis 18")
for name, rows in cases.items():
    run(name, rows)
print("PASS N178 | 786429 Elternmengen | Intervallzählung ohne Grenzfälle")
