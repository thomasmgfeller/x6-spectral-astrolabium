# SPDX-License-Identifier: Apache-2.0
"""N26. Check the growth projection, a separate coupled rule and S1 weight columns."""
from collections import Counter
from fractions import Fraction as Q
from hashlib import sha256
from itertools import combinations
from json import dumps
from pathlib import Path

if not __debug__:
    raise SystemExit("Run without -O")

PLAN = "f99b0acb66fb581ebd1ba6401824a71e4b75d2e1504e43079a13c41a8bbf1c47"
SIZES = 12, 24, 48, 96


def seed(m, d):
    n = m - d
    g = {i: set() for i in range(m)}
    for i in g:
        j = (i+1) % n if i < n else 0 if i == n else i-1
        g[i].add(j)
        g[j].add(i)
    assert all(g.values()) and sum(map(len, g.values())) == 2*m
    return g


def birth(g, q, coupled=False):
    """Children are indexed by original edges. Only the extra control uses q."""
    assert g.keys() == q.keys() and min(q.values()) >= 0
    children = {}
    for x, ns in g.items():
        for y in ns:
            edge = frozenset((x, y))
            if edge in children:
                continue
            parents = edge
            if coupled:
                parents = edge.union(v for v in ns | g[y] if q[v] > 0)
            children[edge] = parents
    return children


def incidence(g, parents):
    out = {v: [] for v in g}
    for c, p in parents.items():
        for v in p:
            out[v].append(c)
    assert all(out.values())
    return out


def next_graph(out, parents):
    h = {e: set() for e in parents}
    for stars in out.values():
        for e, f in combinations(stars, 2):
            h[e].add(f)
            h[f].add(e)
    assert all(h.values())
    return h


def send(g, q, parents, weighted):
    out = incidence(g, parents)
    r = dict.fromkeys(parents, Q(0))
    for x, stars in out.items():
        if not q[x]:
            continue
        if weighted:
            assert all(parents[e] == e and len(e) == 2 for e in stars)
            weights = [len(g[next(iter(e - {x}))]) for e in stars]
        else:
            weights = [1]*len(stars)
        unit = q[x] / sum(weights)
        spent = Q(0)
        for e, weight in zip(stars, weights, strict=True):
            sent = unit * weight
            spent += sent
            r[e] += sent
        assert spent == q[x] and unit > 0
    assert sum(r.values()) == sum(q.values())
    return r


def renamed(g, q, p, r, weighted, coupled):
    # Any bijection of this full frontier moves its adjacency map and charges.
    perm = dict(zip(g, range(-len(g), 0), strict=True))
    image = lambda e: frozenset(perm[x] for x in e)
    a = {perm[v]: image(g[v]) for v in reversed(g)}
    b = {perm[v]: q[v] for v in reversed(g)}
    c = birth(a, b, coupled)
    assert c == {image(e): image(s) for e, s in p.items()}
    assert send(a, b, c, weighted) == {image(e): r[e] for e in p}


def class_of(p):
    # Children are an antichain and old events are fixed pointwise.
    return Counter(p.values())


def classifier_checks():
    a, b, c = map(frozenset, ((1, 2), (2, 3), (3, 4)))
    p = {5: a, 6: a, 7: b}
    assert class_of(p) == class_of({9: b, 8: a, 7: a})
    assert class_of(p) != class_of({5: a, 6: b, 7: b})
    assert class_of(p) != class_of({5: a, 6: c, 7: b})
    # Changes in a separate reading leave the parent multiset untouched.
    read = lambda mask: (class_of(p), sum(len(e & mask) for e in p.values()))
    assert read({1})[1] != read({4})[1] and read({1})[0] == read({4})[0]


def experiment(m, d):
    g = seed(m, d)
    q0 = {v: Q((len(s)-2)**2, 2) for v, s in g.items()}
    alt = {v: Q(max(len(s)-2, 0)) for v, s in g.items()}
    total = int(d > 0)
    assert sum(q0.values()) == sum(alt.values()) == total
    assert (q0 != alt) == bool(d)
    # E and W stand for equal and degree-weighted transport. B is the other seed.
    rows = {"E": q0, "W": q0, "B": alt}
    counts = Counter()
    for t in range(6):
        if t == 2:
            for k in ("E", "W"):
                rows[k+"+"] = {x: y+Q(1, 7*len(g)) for x, y in rows[k].items()}
                assert all(rows[k+"+"][x] > rows[k][x] for x in g)
                counts["source_pairs"] += 1
        for name, q in rows.items():
            assert sum(q.values()) == total + Q(name.endswith("+"), 7)
        if t == 1:
            assert (rows["E"] != rows["B"]) == bool(d)
        if t == 5:
            break
        # G: reconstruct the full list of admissible two-parent births.
        edges = {frozenset((v, w)) for v, near in g.items() for w in near}
        expected = Counter(edges)
        after = {}
        for k, q in rows.items():
            weighted = k.startswith("W")
            p = birth(g, q)
            assert class_of(p) == expected and all(p[e] == e for e in p)
            after[k] = send(g, q, p, weighted)
            renamed(g, q, p, after[k], weighted, False)
            counts["renamed"] += 1
        if t >= 2:
            counts["source_steps"] += 2
            for k in ("E", "W"):
                assert all(after[k+"+"][x] > after[k][x] for x in edges)
        if t >= 1:
            counts["seed_steps"] += 1
        if t == 2 and d == 0:
            # The same prefix and the same number of births. Only this rule is new.
            classes = []
            for k in ("E", "E+"):
                q = rows[k]
                pos = birth(g, q, True)
                dest = send(g, q, pos, False)
                renamed(g, q, pos, dest, False, True)
                classes.append(class_of(pos))
                links = sum(map(len, pos.values()))
                assert len(dest) == m and links == (2 if k == "E" else 4)*m
                assert len(set(pos.values())) == m
                assert set(dest.values()) == {Q(0) if k == "E" else Q(1, 7*m)}
            assert classes[0] == expected != classes[1]
            counts["extra"] += 1
            print(f"Zusatzmodell Kreis m={m} Kinder={m}/{m} Links={2*m}/{4*m} Ladung=0 und 1/7")
        g = next_graph(incidence(g, p), p)
        rows = after
    return counts


# Transitive reductions of E from the S1/A7 archive. Hash = SHA-256 of the
# sorted full relation as compact JSON. See Herleitung.md for the provenance.
HASH = {
    25: "2641b13ea11a8c25e72d13c643a8cda9f953eab78315376f67b2358502314874",
    26: "794267548f5a863aea95e57e7d68098c55254b96ee1bad2fade807eb99f6bbdd",
}
MARKS = {(i, j): 1-Q(1, 10**11) for i, j in [(15, 16), (16, 18), (17, 18), (18, 7)]}
MARKS.update({(22, 7): Q(-81, 8), (22, 21): Q(20225, 256)})


def archive(n):
    links = {(0, 1), (0, 17), (0, 20), (1, 2), (1, 22), (2, 3), (2, 15),
             (3, 4), (3, 5), (3, 6), (4, 11), (4, 13), (4, 23), (5, 11),
             (5, 13), (5, 23), (6, 12), (6, 13), (6, 23), (7, 8), (8, 9),
             (9, 10), (11, 12), (12, 14), (13, 14), (14, 7), (15, 16),
             (16, 18), (16, 19), (17, 18), (17, 22), (18, 7), (19, 7),
             (19, 21), (20, 18), (20, 22), (21, 23), (22, 7), (22, 21)}
    links |= ({(23, 24)} if n == 25 else
              {(4, 24), (5, 24), (6, 24), (21, 24), (23, 25), (24, 25)})
    past = {j: {i for i, v in links if v == j} for j in range(n)}
    for h in range(n):
        for a in past.values():
            if h in a:
                a.update(past[h])
    rel = sorted((i, j) for j, p in past.items() for i in p)
    assert sha256(dumps(rel, separators=(",", ":")).encode()).hexdigest() == HASH[n]
    return past, links


def columns(past):
    # F_j = 19 + sum_i c_ij (t_j - t_i)^2. Each column retains its own j.
    a = {j: {} for j in past}
    for j, p in past.items():
        for i in p:
            r = sum(i in past[h] for h in p)
            b = (1, -9, 16, -8)[r] if r < 4 else 0
            if (i, j) in MARKS:
                assert r == 0
            a[j][i] = MARKS.get((i, j), b)
    return a


def ideals(past):
    order = sorted(past, key=lambda j: (len(past[j]), j))
    assert all(past[i] < past[j] for j in past for i in past[j])

    def visit(p, k):
        if k == len(order):
            yield p
        else:
            j = order[k]
            yield from visit(p, k+1)
            if past[j] <= p:
                yield from visit(p | {j}, k+1)
    yield from visit(frozenset(), 0)


def audit(n):
    past, links = archive(n)
    coeff = columns(past)
    full = set(past)
    assert set(MARKS) <= links
    assert sum(map(len, past.values())) == {25: 190, 26: 205}[n]
    # Independent count by antichains of maximal elements, via recursive partition.
    def antichains(left):
        if not left:
            return 1
        i = min(left)
        rest = left - {i}
        return antichains(rest) + antichains({j for j in rest if i not in past[j] and j not in past[i]})
    cuts = set(ideals(past))
    assert len(cuts) == antichains(full)
    changed = tested = 0
    for p in cuts:
        # Recompute all interval coefficients in the induced prefix.
        restricted = columns({j: past[j] & p for j in p})
        assert restricted == {j: coeff[j] for j in p}
        tested += len(p)
        # Bad rule uses the OLD endpoint weight on a crossing pair.
        # A nonzero cross coefficient leaves a unique mixed time monomial.
        bad = {(i, j) for j in full - p for i, c in coeff[j].items() if c and i in p}
        assert bool(bad) == (0 < len(p) < n)
        if bad:
            assert bad & links
            changed += 1
    # The prefix ending at 4 has a nonconstant column whose old reaction can change.
    assert past[4] == set(range(4)) and coeff[4][3] == 1
    assert 4 in past[11] and coeff[11][4] == 1
    print(f"S1 N={n} Ideale={len(cuts)} alte_Spalten={tested} Abweichungen=0 "
          f"Fehlregel_erkannt={changed}/{len(cuts)-2}")
    # Additional check after the main run. I1.18 uses two independent terminal
    # births and a different final parent set for its branch labelled N26.
    body = {j: past[j] for j in range(n-1)}
    trunk = list(ideals(body))
    end = past[n-1]
    parents = {i for i in end if not any(i in body[j] for j in end)}
    assert parents == ({23} if n == 25 else {23, 24})
    amended = parents | ({11, 13} if n == 26 else set())
    required = amended.union(*(body[j] for j in amended))
    single = sum(end <= s for s in trunk)
    paired = sum(required <= s for s in trunk)
    assert len(cuts) == len(trunk) + single
    both = len(set(ideals(body | {n-1: required, n: required})))
    assert both == len(trunk) + 3*paired == {25: 506, 26: 518}[n]
    print(f"Zusatzabgleich N={n} Stamm={len(trunk)} S1_bereit={single} "
          f"I1.18_bereit={paired} I1.18_Ideale={both}")


def main():
    assert sha256(Path(__file__).with_name("Plan.md").read_bytes()).hexdigest() == PLAN
    classifier_checks()
    for n in (25, 26):
        audit(n)
    stats = Counter()
    for m in SIZES:
        for d in range(m-3):
            stats.update(experiment(m, d))
            stats["seeds"] += 1
    assert stats == Counter(seeds=168, source_pairs=336, source_steps=1008,
                            seed_steps=672, renamed=3528, extra=4)
    print("N15/N19", *[f"{k}={stats[k]}" for k in sorted(stats)])
    print("PASS N26 | N15/N19 faktorisiert | S1 Wachstum offen | Zusatzmodell gekoppelt | P3 HOLD")


if __name__ == "__main__":
    main()
