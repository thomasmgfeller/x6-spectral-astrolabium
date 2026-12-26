# SPDX-License-Identifier: Apache-2.0
"""Independent finite cross-check. Run with python3 -IBS test.py."""
from collections import Counter
from fractions import Fraction as Q
from math import prod

if not __debug__:
    raise SystemExit("Please run without -O")


def bits(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit


def seed(m, d):
    # Cycle ends at vertex h-1, from which the tail continues.
    return [(i, i + 1) for i in range(m - 1)] + [(0, m - d - 1)]


def frames(m, d):
    n, edges = m, seed(m, d)
    for t in range(6):
        incident = [0] * n
        for e, (u, v) in enumerate(edges):
            incident[u] |= 1 << e
            incident[v] |= 1 << e
        degree = [s.bit_count() for s in incident]
        assert min(degree) > 0 and sum(degree) == 2 * len(edges)
        yield edges, incident, degree
        if t < 5:
            n = len(edges)
            edges = [(i, j) for i, (u, v) in enumerate(edges)
                     for j in bits((incident[u] | incident[v]) >> (i + 1) << (i + 1))]


def cut(frame, k):
    edges, _, degree = frame
    inside = [d > 2 if k else d != 2 for d in degree]
    return sum(1 << i for i, (a, b) in enumerate(edges) if inside[a] ^ inside[b])


def bijections(src, dst, incident):
    # Inclusion-exclusion over missing images, including the empty map.
    n = src.bit_count()
    if dst.bit_count() != n:
        return 0
    count, subset = 0, dst
    while True:
        count += (-1)**(n - subset.bit_count()) * prod(
            (incident[x] & subset).bit_count() for x in bits(src))
        if not subset:
            return count
        subset = (subset - 1) & dst


def check(m, d, rows, k, stats):
    boundary = [cut(row, k) for row in rows]
    counts, closed = [], all(boundary[:5])
    for t in range(1, 6):
        old, new = boundary[t - 1:t + 1]
        inc = rows[t][1]
        counts.append(bijections(old, new, inc))
        if t < 5:
            closed &= all(inc[x] & new == inc[x] for x in bits(old))
    if (m, d) == (12, 6):
        assert counts == [1, 1, 1, 1, 0]
        print('m=12 d=6 k=', k, 'counts', *counts)
    if not d:
        assert not any(boundary) and counts == [1] * 5
        stats['empty'] += 1
        return
    assert not closed
    if not prod(counts):
        stats['failed'] += 1
        return
    assert counts == [1] * 5
    stats['success'] += 1
    for x in bits(boundary[0]):
        stats['paths'] += 1
        live, full = Q(1), {x: Q(1)}
        for t in range(1, 6):
            _, inc, deg = rows[t]
            choice = inc[x] & boundary[t]
            assert choice.bit_count() == 1
            if t == 5:
                break  # No sixth carrier is observed.
            share = Q(1, deg[x])
            stats[str(share)] += 1
            live *= share
            following = {}
            for z, mass in full.items():
                for y in bits(inc[z]):
                    following[y] = following.get(y, 0) + mass / deg[z]
            x, full = choice.bit_length() - 1, following
            assert sum(full.values()) == 1 and full[x] >= live
        assert live == Q(1, 81) or (not k and live == 1)
        stats['whole'] += int(live == 1)
        stats['returns'] += int(full[x] > live)
        assert full[x] == live


def transport(q, edges, weights):
    den = [0] * len(q)
    for a, b in edges:
        den[a] += weights[b]
        den[b] += weights[a]
    result = [q[a] * weights[b] / den[a] + q[b] * weights[a] / den[b]
              for a, b in edges]
    assert sum(result) == sum(q) == 1
    return result


def feedback():
    first = frames(12, 1)
    seed_edges, _, deg = next(first)
    pairs, _, _ = next(first)
    q0 = [Q((i - 2)**2, 2) for i in deg]
    a, b = [transport(q0, seed_edges, w) for w in ([1] * len(deg), deg)]
    assert max(a) == Q(2, 3) and max(b) == Q(3, 5)

    def birth(q, rule, links):
        children = [pair for pair in links for _ in
                    range(1 + int(rule and max(q[i] for i in pair) > Q(5, 8)))]
        transport(q, children, [1] * len(q))
        return Counter(children)

    # Exploratory control with fixed H=1 and a different N19 preparation.
    branch = [Q(i > 2) for i in deg]
    alternate = transport(branch, seed_edges, [1] * len(deg))
    assert max(alternate) == Q(1, 3)
    # Intermediate distribution, for the negative control only.
    c = [(x + 3*y) / 4 for x, y in zip(a, b)]
    plain = birth(a, False, pairs)
    assert plain == birth(b, False, pairs)
    u, v = birth(a, True, pairs), birth(b, True, pairs)
    assert birth(alternate, True, pairs) == v
    assert c != b and birth(c, True, pairs) == v
    assert (plain.total(), u.total(), v.total()) == (13, 15, 13)

    def renamed(link):
        return tuple(sorted(len(a) - 1 - i for i in link))

    assert birth(a[::-1], True, list(map(renamed, pairs))) == Counter(
        map(renamed, u.elements()))
    print('fixed H=1, branch only', birth(alternate, True, pairs).total())
    print('N15', plain.total(), 'threshold', u.total(), v.total(),
          'equal-output control', v.total(), 'renaming OK')


def main():
    stats = [Counter(), Counter()]
    sites = 0
    for m in (12, 24, 48, 96):
        for d in range(m - 3):
            rows = list(frames(m, d))
            sites += sum(len(row[2]) for row in rows)
            for k in range(2):
                check(m, d, rows, k, stats[k])
    assert sites == 91748
    print('sites', sites)
    for k, s in enumerate(stats):
        print('k=', k, sorted(s.items()))
        fields = ('empty', 'failed', 'success', 'paths', '1', '1/3', 'whole')
        assert tuple(s[f] for f in fields) == (
            (4, 35, 129, 516, 516, 1548, 129),
            (4, 32, 132, 396, 0, 1584, 0))[k]
    feedback()
    print('PASS | internal cross-check | P3 HOLD')


if __name__ == '__main__':
    main()
