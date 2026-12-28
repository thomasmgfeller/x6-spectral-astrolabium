# SPDX-License-Identifier: Apache-2.0
"""Abschluss unter unbeschränkter Verzögerung. Keine Importe aus transport."""
from collections import Counter
from fractions import Fraction
from itertools import combinations


def rooted(n, arcs, root):
    # Orient each edge towards the observer. The observer is not in the protocol.
    dist = {root: 0}
    queue = [root]
    mask = 0
    for b in queue:
        for i, (a, c) in enumerate(arcs):
            if c == b and a not in dist:
                queue.append(a)
                dist[a] = dist[b] + 1
                mask |= 1 << i
    return mask, dist


def check(n, edges):
    arcs = edges + tuple((b, a) for a, b in edges)
    if len(rooted(n, arcs, 0)[1]) != n:
        return None
    observers = [rooted(n, arcs, v) for v in range(n)]
    need = [t[0] for t in observers]
    eccentricity = [max(t[1].values()) for t in observers]
    inbox = [sum(1 << i for i, (_, b) in enumerate(arcs) if b == v)
             for v in range(n)]
    m = len(arcs)
    ready = [(1 << i, inbox[a] ^ (1 << ((i+n-1) % m)))
             for i, (a, b) in enumerate(arcs)]
    # Each reachable mask occurs in one layer. Keep every legal prefix count.
    layer = {0: 1}
    states = transitions = partial = 0
    for depth in range(m+1):
        states += len(layer)
        nxt = Counter()
        for s, count in layer.items():
            done = 0
            for iv, nv in zip(inbox, need):
                assert (iv & s == iv) == (nv & s == nv)
                done += int(iv & s == iv)
            partial += int(0 < done < n)
            for bit, req in ready:
                if not bit & s and s & req == req:
                    nxt[s | bit] += count
                    transitions += 1
        if depth < m:
            layer = nxt
    full = (1 << m) - 1
    assert set(layer) == {full}
    for i, (a, b) in enumerate(arcs):
        s = 0
        end = full ^ (1 << i)
        # Block a->b, close all other deliveries.
        while True:
            t = s | sum(bit for bit, req in ready if bit & end and s & req == req)
            if s == t:
                break
            s = t
        got = {v for v in range(n) if s & inbox[v] == inbox[v]}
        assert got == {v for v in range(n)
                       if observers[v][1][a] < observers[v][1][b]}
    s = 0
    for tick in range(1, n):
        s |= sum(bit for bit, req in ready if s & req == req)
        for v in range(n):
            assert (s & inbox[v] == inbox[v]) == (tick >= eccentricity[v])
    for v, w in combinations(range(n), 2):
        assert (need[v] | need[w]).bit_count() == n - 1 + observers[v][1][w]
    failures = 0
    hist = Counter()
    subsets = Counter()
    if n <= 5:
        for allowed in range(full+1):
            s = 0
            while True:
                t = s | sum(bit for bit, req in ready
                            if bit & allowed and s & req == req)
                if s == t:
                    break
                s = t
            completed = [iv & s == iv for iv in inbox]
            assert completed == [nv & allowed == nv for nv in need]
            subsets[tuple(completed), allowed.bit_count()] += 1
            hist[sum(completed)] += 1
            failures += 1
        # Check the whole polynomial by grouping masks by number of
        # working directed edges, not just counting at p = 1/2.
        from math import comb
        for code in range(1, 1 << n):
            inside = tuple(bool(code >> a & 1) for a in range(n))
            size = sum(inside)
            inner = sum(inside[a] and inside[b] for a, b in edges)
            boundary = sum(inside[a] != inside[b] for a, b in edges)
            required = n + size - 2
            for working in range(m+1):
                expected = 0
                if inner == size-1 and working >= required:
                    expected = comb(m-required-boundary, working-required)
                assert subsets[inside, working] == expected
        assert sum(hist.values()) - hist[0] == (n+1)*2**(n-2)
        assert hist[n] == 1
        assert sum(i * k for i, k in hist.items()) == n * 2**(n-1)
    if n == 5 and (edges == tuple((i, i+1) for i in range(n-1))
                   or edges == tuple((0, i) for i in range(1, n))):
        print("N404", edges, "Abschlüsse 0..5", [hist[j] for j in range(6)])
    return states, transitions, partial, layer[full], m, failures


print("N399–405/407 K Bäume Zustände Übergänge Teilabschlusszustände "
      "volle_Folgen einzelne_Sperren alle_Masken_bis_K5")
for k in range(2, 7):
    rows = [r for es in combinations(combinations(range(k), 2), k-1)
            if (r := check(k, es)) is not None]
    assert len(rows) == k**(k-2)
    print(k, len(rows), *map(sum, zip(*rows)))
for k in [5, 128]:
    p = Fraction(99, 100)
    print("N405", k, "p=99/100 lokal/alle/mindestens_einer",
          *(f"{float(p**i):.9f}" for i in (k-1, 2*k-2)),
          f"{float(k*p**(k-1)-(k-1)*p**k):.9f}")


def decision(own, messages, ports, epoch):
    seen = {}
    for e, port, words in messages:
        if e != epoch or port not in ports:
            continue
        if port in seen:
            assert seen[port] == words  # honest copies only
            continue
        seen[port] = words
        if len(seen) == len(ports):
            word = sorted([own]+[w for seq in seen.values() for w in seq])
            if len(word) != len(set(word)):
                return "Kollision"
            i = word.index(own)
            return tuple(word[max(i-1, 0):i]+word[i+1:i+2])
    return "offen"


left, right = (1, 'L', [3]), (1, 'R', [2])
both = {'L', 'R'}
for i in range(1, 33):
    assert decision(1, [left]*i, both, 1) == "offen"
    assert decision(1, [left]*i+[right], both, 1) == (2,)
assert decision(1, [left, (1, 'R', [2, 2])], both, 1) == "Kollision"
print("N401 Kopien 1..32 offen, dann (2,). Doppelte Marke im Paket abgelehnt.")
# With two equal leaf marks the repeated and the distinct arrival have
# identical payloads. They must not be treated as proof of two ports.
assert decision(1, [left, (1, 'R', [3])], both, 1) == "Kollision"
print("N402 3,3 an L,L offen. 3,3 an L,R Kollision.")
a = decision(1, [left], {'L'}, 1)
b = decision(1, [left], both, 1)
c = decision(1, [left, right], both, 1)
assert (a, b, c) == ((3,), "offen", (2,))
print("N406 Portmenge L / L,R vor und nach der 2", a, b, c)
old = (0, 'R', [4])
unsafe = decision(1, [left, (1, 'R', old[2]), right], both, 1)
safe = decision(1, [left, old, right], both, 1)
assert (unsafe, safe) == ((3,), (2,))
print("N408 Alte 4 als aktuell / erkannt", unsafe, safe)
