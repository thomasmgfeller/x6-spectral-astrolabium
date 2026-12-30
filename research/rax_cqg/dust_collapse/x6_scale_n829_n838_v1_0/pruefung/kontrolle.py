# SPDX-License-Identifier: Apache-2.0
"""N832. Exact graph and order-gap check. No project imports or fitted times."""
from collections import Counter
from itertools import permutations, product, combinations
import json

if not __debug__:
    raise SystemExit("Run without -O")

C = (1, -9, 16, -8)
U, V = 207, 208


def stem_data():
    """Build the fixed Hasse diagram from two copies of the 99-site pattern."""
    parents, level, ends = [], [], []

    def new(tag, *p):
        n = len(parents)
        assert all(i < n for i in p)
        parents.append(p)
        level.append(tag)
        return n

    for _ in range(2):
        top = new('.')
        for __ in range(4):
            top = new('.', top)
        arms = []
        for __ in range(2):
            arm = [top]
            for ___ in range(9):
                arm.append(new('.', arm[-1]))
            arms.append(arm)
        roots, leaves = [], []
        for i, j in [(5, 2), (4, 4), (4, 1), (2, 5), (2, 2), (1, 4)]*2 + [(3, 3)]*6:
            root = new('.', arms[0][10-i], arms[1][10-j])
            roots.append(root)
            leaves.append(new('.', new('.', root)))
        for n in (12, 14, 16):
            h = new('h', *leaves[n:n+2])
            tips = [new('l', new('k', h)) for __ in range(2)]
            ends.append(new('r', new('q', *tips)))
        new('.', *roots[-6:])
    assert len(parents) == 198
    return parents, level + ['X']*9 + ['U', 'V'], ends


def past_links(rows):
    """Bit i denotes a strict ancestor."""
    past = []
    for row in rows:
        bits = 0
        for i in row:
            bits |= (1 << i) | past[i]
        past.append(bits)
    return past


def future_links(rows):
    future = [0]*len(rows)
    for j in reversed(range(len(rows))):
        for i in rows[j]:
            future[i] |= (1 << j) | future[j]
    return future


def column(j, rows, past, future, level):
    counts = Counter()
    mask = past[j]
    while mask:
        pick = mask & -mask
        mask ^= pick
        i = pick.bit_length() - 1
        n = (future[i] & past[j]).bit_count()
        assert (n == 0) == (i in rows[j])
        if n < len(C):
            assert level[i] in ('q', 'r', 'l', 'X', 'U')
            counts[n, level[i]] += 1
    return tuple(sorted((n, tag, count) for (n, tag), count in counts.items()))


def upper(col):
    """Upper bound on sum c*(t_j-t_i) in gaps (t_j-r, r-q, q-ell)."""
    a = b = d = 0
    for n, tag, count in col:
        c = C[n]*count
        if tag in ('X', 'U'):
            # Each of these ancestors lies strictly between r and t_j.
            a += max(c, 0)
        else:
            a += c
            if tag in ('q', 'l'):
                b += c
            if tag == 'l':
                d += c
    return a, b, d


def run():
    stem, level, tips = stem_data()
    # Distinct tables obtained as sums of three permutations.
    triples = product(permutations(range(3)), repeat=3)
    tables = {tuple(sorted((i, 3+j) for p in triple for i, j in enumerate(p)))
              for triple in triples}
    assert len(tables) == 55
    profiles, counts = {}, Counter()
    for table in sorted(tables):
        base = stem + [(tips[i], tips[j]) for i, j in table]
        old = past_links(base)
        assert sum(mask.bit_count() for mask in old) == 4282
        for x, y in combinations(range(198, 207), 2):
            s = len(set(base[x]) & set(base[y]))
            assert (old[x] & old[y]).bit_count() == 38 + 13*s
            for name, first, last in [('A', (x, y), (U,)),
                                      ('B', (x,), (U, y)),
                                      ('B', (y,), (U, x))]:
                rows = base + [first, last]
                past, future = past_links(rows), future_links(rows)
                assert past[:U] == old
                assert future[U] == 1 << V and not future[V]
                assert (future[x] & future[y]) & (1 << V)
                cols = [column(j, rows, past, future, level) for j in (U, V)]
                # Can a free U and V coexist? E_U must be positive and E_V zero.
                cert = [(tag, upper(col)) for tag, col in zip('UV', cols)
                        if max(upper(col)) <= 0 and min(upper(col)) < 0]
                assert cert
                key = name + str(s)
                entry = dict(U=cols[0], V=cols[1], negative=cert)
                assert profiles.setdefault(key, entry) == entry
                counts[key] += 1
    assert counts == dict(A0=1206, A1=558, A2=216, B0=2412, B1=1116, B2=432)
    return dict(tables=len(tables), cases=dict(counts), profiles=profiles)


if __name__ == '__main__':
    print(json.dumps(run(), sort_keys=True, ensure_ascii=True))
