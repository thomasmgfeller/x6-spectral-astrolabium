# SPDX-License-Identifier: Apache-2.0
"""N22. Read the rank and test distinct clocks on the same conditional tracks."""
from collections import Counter
from fractions import Fraction as Q
from hashlib import sha256
from itertools import accumulate
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise SystemExit('Run without -O')
here = Path(__file__).resolve()
assert sha256(here.with_name('Plan.md').read_bytes()).hexdigest() == '2be7147076cf7e8f200464ad1bdc3ab6b1d42616ea4c9cfe7f785a5fb3a07d0b'
n20 = run_path(str(here.parents[1]/'n20/test.py'))


def rank(C, start, last):
    # The prefix up to and including last is sufficient.
    h = {start: 0}
    interior = [x for x in C[last] if start in C[x]]
    for y in sorted(interior, key=lambda x:len(C[x])) + [last]:
        h[y] = 1 + max(h[x] for x in C[y] if x in h)
    return h


def check_path(C, track):
    h = rank(C, track[0], track[-1])
    assert tuple(h[x] for x in track) == (0, 1, 2, 3, 4)
    for j, v in enumerate(track[1:]):
        u = track[j]
        assert u in C[v] and all(u not in C[x] for x in C[v])
        assert rank(C, track[0], v)[v] == j+1
    return tuple(h[x] for x in track)


def ticks(a):
    return tuple(accumulate([1, 1+a, 1-a, 1], initial=0))


hours = [ticks(0), tuple(2*i for i in ticks(0)), ticks(Q(1,2)), ticks(Q(-1,2))]
for t in hours:
    assert all(a < b for a, b in zip(t, t[1:]))
    print('Uhr', *t)
U, D, A, B = hours
assert D[-1] == 2*U[-1]
assert all(U[i] == A[i] == B[i] for i in (0, 1, 3, 4))
assert A[2]-B[2] == 1
# Infimum of worst-case absolute error for the elapsed time at one unknown phase.
for t in hours:
    widths = [b-a for a, b in zip(t, t[1:])]
    for a,b in zip(t,t[1:]):
        mid = Q(a+b)/2
        assert mid-a == b-mid == Q(b-a)/2
    print('grösster halber Tick', Q(max(widths))/2)

stats = [Counter(), Counter()]
print('m d k Status | Zahl Spuren | Schritte pro Spur')
for m, d, k, C, G in n20['cases']():
    paths = n20['paths'](n20['data'](C, G, k))
    label = 'Spur' if paths else ('Ausfall' if d else 'leer')
    stats[k][label] += 1
    steps = []
    if paths:
        rename = {x: -1-x for x in C}
        D2 = {rename[x]: {rename[v] for v in C[x]} for x in reversed(C)}
        H = n20['ref']['recover'](D2)
        paths2 = n20['paths'](n20['data'](D2, H, k))
        for p in paths:
            q = tuple(rename[x] for x in p)
            assert q in paths2 and check_path(C, p) == check_path(D2, q) == U
            stats[k]['Anzahl'] += 1
            steps.append(len(p)-1)
    print(m,d,k,label,'|',len(paths),'|',*steps)
for k, s in enumerate(stats):
    print(k, sorted(s.items()))
assert [s['Spur'] for s in stats] == [129,132]
assert [s['Anzahl'] for s in stats] == [516,396]
print('PASS N22 | Rang und Eichmehrdeutigkeit | P3 HOLD')
