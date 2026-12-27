# SPDX-License-Identifier: Apache-2.0
"""d=3: integer distances and interval counts by class, without a graph generator."""
from fractions import Fraction as Q

assert __debug__


def column(n, m):
    # 256*U. Units of a station step. Every arm extends back in steps of 16.
    def c(h):
        return (1, -9, 16, -8)[h] if h < 4 else 0
    own = sum(c(lag - 1 + max(lag - 5, 0)) * lag**2
              for lag in range(1, n+1))
    other = sum(c(2*(lag - 3)) * lag**2 for lag in range(3, n+1))
    shared = sum(c(r + n + max(0, n - 2)) * (16*r + n + 1)**2
                 for r in range(4))
    return 137 * 128 + own + other + m*shared


def response(weights, start, power):
    def period(i):
        return Q(weights[i+1])**power + Q(weights[i+2])**power
    return period(start+3) / period(start)


regular, inverse = {}, {}
for m in (1, 2, 3, 4, 5):
    w = [column(n, m) for n in range(101)]
    assert w == [17536-4384*m, 17537-4100*m, 17501-2744*m, 17654] + [17782]*97
    assert (min(w) > 0) == (m < 4)
    if m >= 4:
        print('boundary', m, '| 256 U0,U1', *w[:2])
        continue
    for power in (-1, 0, 1):
        assert all(response(w, start, power) == 1 for start in range(3, 96))
    assert response(w, 0, 0) == 1
    regular[m] = response(w, 0, 1)
    inverse[m] = response(w, 0, -1)
    assert regular[m] == Q(17782, 17519 - 3422*m)
    print('m', m, '| 256 U0..4', *w[:5], '| P(U)', regular[m],
          '| F(U)', 1/regular[m], '| P(1/U)', inverse[m])

for table in (regular, inverse):
    dp = (table[1]+table[3])/2 - table[2]
    df = (1/table[1]+1/table[3])/2 - 1/table[2]
    print('extremes minus center | delta P', dp, '| delta F', df)
    assert (dp > 0 and df == 0) if table == regular else (dp < 0 and df > 0)
print('PASS d=3 | endpoint convention | 3 local readings | transient')
