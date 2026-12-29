# SPDX-License-Identifier: Apache-2.0
"""Independent count for wahl.json via six centred matching sums, no matrix search."""
from itertools import product
from operator import itemgetter
from pathlib import Path
import json

# Even matchings first. A column change and inverse row change act on matchings.
P = ((0, 1, 2), (1, 2, 0), (2, 0, 1), (1, 0, 2), (2, 1, 0), (0, 2, 1))
G = {tuple(P.index(tuple(c[p[r[i]]] for i in range(3))) for p in P)
     for r, c in product(P, repeat=2)}
assert len(G) == 36
ACTIONS = [(g, itemgetter(*g)) for g in G]


def canonical(v):
    return min(change(v) for g, change in ACTIONS)


def possible(m):
    # u[p] = sum(M[i,p[i]]) - m. Each triple sums to zero, and
    # 3*M[i,j] = m + u[even through i,j] + u[odd through i,j].
    # Thus residues in each triple coincide mod 3. The two minima
    # determine integrality and nonnegativity of all nine cells.
    # Single triple may be sorted via row & column relabelling.
    # On the other triple both orientations are tried: the even
    # translations act by independent cyclic shifts on both triples.
    triples = [[(-n, 3*k-n, 2*n-3*k) for k in range(n//2+1)]
               for n in range(m+1)]
    for a in range(m+1):
        for b in range((m-a) % 3, m-a+1, 3):
            for x, y in product(triples[a], triples[b]):
                yield canonical(x+y)
                if len(set(y)) == 3:
                    yield canonical(x+y[::-1])


def analyse(v):
    images, fixed = set(), set(range(6))
    for g, change in ACTIONS:
        w = change(v)
        images.add(w)
        if w == v:
            fixed.intersection_update(i for i in range(6) if g[i] == i)
    return len(images), fixed


def step(v, p):
    # New matching adds 3 on itself, 1 on opposite parity and 0
    # on others of its parity. The centring term grows by 1.
    return canonical(tuple(x + (2 if i == p else -int(i//3 == p//3))
                           for i, x in enumerate(v)))


def audit(path):
    rows = json.loads(path.read_text(encoding="utf-8"))
    assert [r["m"] for r in rows] == list(range(38))
    future = set()
    for row in rows[::-1]:
        m = row["m"]
        layer = set(possible(m))
        winners, late = set(), set()
        mass = good = blocked = 0
        for v in layer:
            size, fixed = analyse(v)
            mass += size
            if m == 37 or any(step(v, p) in future for p in fixed):
                good += size
                winners.add(v)
            elif fixed:
                late.add(v)
            else:
                blocked += 1
        assert (mass, len(layer), blocked, len(late), len(winners), good) == tuple(
            row[k] for k in ("labelled", "orbits", "blocked", "delayed_loss",
                             "win", "win_labelled")), m
        if late:
            M = row["witness"]
            assert all(sum(x) == m for x in [*M, *zip(*M)])
            assert all(n >= 0 for r in M for n in r)
            score = tuple(sum(M[i][p[i]] for i in range(3))-m for p in P)
            assert canonical(score) in late
        else:
            assert row["witness"] is None
        future = winners


if __name__ == "__main__":
    audit(Path(__file__).with_name("wahl.json"))
    print("PASS 38 Tabellenebenen und alle angegebenen Verlustbeispiele")
