# SPDX-License-Identifier: Apache-2.0
"""N771–772. Unabhängige Fixpunktzählung und Erzeugung vom leeren Zusatz an."""
import json
from itertools import combinations, permutations, product
from math import factorial
from fractions import Fraction

ABC = 'ABC'
CELLS = tuple(a + b for a, b in product(ABC, repeat=2))
S3 = tuple(permutations(range(3)))
ID = S3[0]


def maps(p, flip):
    rename = dict(zip(ABC, (ABC[j] for j in p)))
    for a, b in CELLS:
        x, y = rename[a], rename[b]
        yield CELLS.index(y+x if flip else x+y)


def colours():
    # Zuordnung jeder Zelle zu einem der drei Dreier. Noch keine Paarungsregel.
    for i in combinations(range(9), 3):
        for j in combinations([u for u in range(9) if u not in i], 3):
            yield tuple(0 if u in i else 1 if u in j else 2 for u in range(9))


def pairing(c):
    for group in range(3):
        for side in range(2):
            if len({s[side] for s, v in zip(CELLS, c) if v == group}) != 3:
                return False
    return True


def burnside(space):
    # Für ganze Wörter wirkt jede nichttriviale Zellumbenennung fixpunktfrei.
    # Bei ungeordneten Dreiern lassen wir auch die drei Farben permutieren.
    rows = []
    for flip, p in product([False, True], S3):
        g = tuple(maps(p, flip))
        fixed = [sum(all(c[g[i]] == h[c[i]] for i in range(9))
                     for c in space) for h in S3]
        rows.append([len(space)*6**3 if g == tuple(range(9)) else 0,
                     fixed[0], sum(fixed)])
    counts = {}
    for size, label in [(1, 'pointwise'), (6, 'simultaneous'), (12, 'with_side_swap')]:
        values = []
        for column, scale in zip(zip(*rows[:size]), [1, 1, 6]):
            n, r = divmod(sum(column), scale*size)
            assert r == 0
            values.append(n)
        counts[label] = dict(zip(['words', 'ordered_blocks', 'unordered_blocks'], values))
    return counts


def generate(word=(), left=(1, 1, 1), right=(1, 1, 1)):
    if len(word) == 9:
        yield word
        return
    for i, j in product(range(3), repeat=2):
        pair = ABC[i] + ABC[j]
        if pair in word or left[i] > min(left) or right[j] > min(right):
            continue
        yield from generate(word+(pair,), tuple(x+(k == i) for k, x in enumerate(left)),
                            tuple(x+(k == j) for k, x in enumerate(right)))


def swap(w, i):
    return w[:i]+(w[i+1], w[i])+w[i+2:]


def main():
    states = list(colours())
    valid = [c for c in states if pairing(c)]
    good = set(generate())
    assert len(states)*6**3 == factorial(9)
    # Jede erlaubte Färbung hat höchstens 6³ Wörter.
    assert all(tuple((w.index(cell)//3) for cell in CELLS) in valid for w in good)
    assert len(good) == len(valid)*6**3
    lost = [sum(swap(w, i) not in good for w in good) for i in range(8)]
    a = tuple('AA BB CC AB BC CA AC BA CB'.split())
    b = swap(a, 2)
    assert a in good and b not in good and set(a[:4]) == set(b[:4])
    assert not any(w[:3] == b[:3] for w in good)
    # N617, unbedingte Chance eines konkreten Einzelvorschlags je Versuch
    # vor dem Zählerfilter. Ohne Ablehnung oder Bündel auf dem geprüften Wort.
    p = Fraction(768, 6561*9)
    print(json.dumps(dict(all=burnside(states), accepted=burnside(valid),
                          lost_by_swap=lost, example=[a, b], proposal_one=str(p),
                          four_immediate_single_successes=[str(p**4), '0']),
                     indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
