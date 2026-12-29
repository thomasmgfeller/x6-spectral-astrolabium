# SPDX-License-Identifier: Apache-2.0
"""N780, N782. Exact absorption identities and a labelled socket check."""
import json
from collections import Counter
from fractions import Fraction as Q
from itertools import permutations
from math import factorial

if not __debug__:
    raise SystemExit('Run without -O')

# Bit 3*i+j represents a proposal at the pair i,j.
PROPOSALS = range(512)
ROWS = (7, 56, 448)
COLS = (73, 146, 292)
LINES = ROWS + COLS


def triple_type(g):
    # Count colliding pairs on either side. A star has three collisions on one side.
    return tuple(sorted(sum(n*(n-1)//2 for n in ((g & line).bit_count() for line in side))
                        for side in (ROWS, COLS)))


def matching(g):
    return all((g & line).bit_count() <= 1 for line in LINES)


STATES = tuple(s for s in PROPOSALS if matching(s))
FULL = tuple(s for s in STATES if s.bit_count() == 3)


def step(s, g):
    # N616. An occupied row or column is above the minimum until reset.
    if not g or s & g or not matching(s | g):
        return s
    return s | g


def weights(t):
    kinds = {g: triple_type(g) for g in PROPOSALS if g.bit_count() == 3}
    sizes = Counter(kinds.values())
    assert sizes == {(0, 0): 6, (0, 1): 36, (1, 1): 36, (0, 3): 6}
    conditional = {(0, 0): t, (0, 1): Q(4, 7)-2*t,
                   (1, 1): Q(5, 14)+t, (0, 3): Q(1, 14)}
    ref = [Q(2**(9-g.bit_count()), 3**9) for g in PROPOSALS]
    w = ref.copy()
    p3 = sum(ref[g] for g in kinds)
    for g, kind in kinds.items():
        w[g] = p3 * conditional[kind] / sizes[kind]
    assert min(w) >= 0 and sum(w) == 1
    assert (w == ref) == (t == Q(1, 14))
    for side in (ROWS, COLS):
        assert sum(w[g] for g in kinds if all((g & line).bit_count() == 1
                                               for line in side)) == p3 * Q(9, 28)
    return w


def h(s, goal):
    return Q(1, factorial(3-s.bit_count())) if s & goal == s else Q(0)


def verify_absorption(t):
    w = weights(t)
    progress = {}
    checks = 0
    for s in STATES:
        assert sum(h(s, goal) for goal in FULL) == 1
        if s in FULL:
            assert all(h(s, goal) == int(s == goal) for goal in FULL)
            continue
        probs = Counter()
        for g in PROPOSALS:
            z = step(s, g)
            probs[z] += w[g]
            assert z == s or z.bit_count() > s.bit_count()
        assert sum(probs.values()) == 1
        p = 1 - probs[s]
        assert p >= Q(256, 19683)
        assert p == progress.setdefault(s.bit_count(), p)
        for goal in FULL:
            assert sum(a*h(z, goal) for z, a in probs.items()) == h(s, goal)
            checks += 1
    return dict(t=t, identities=checks, progress_by_occupied=[progress[i] for i in range(3)])


def main():
    assert len(STATES) == 34 and len(FULL) == 6
    tests = [verify_absorption(t) for t in (Q(0), Q(1, 14), Q(2, 7))]
    # J requires distinct partners across I and the two completed matchings.
    start = (1 << 0) | (1 << 4) | (1 << 8)
    goal_mass = sum(h(0, a)*h(0, b) for a in FULL for b in FULL if start | a | b == 511)

    # Two labelled sockets per branch, independently of the round calculation.
    total = hits = 0
    for assignment in permutations(range(6)):
        contacts = {(0, 0), (1, 1), (2, 2)}
        contacts.update((left // 2, right // 2) for left, right in enumerate(assignment))
        total += 1
        hits += len(contacts) == 9
    assert hits == factorial(2)**6 and total == factorial(6)
    print(json.dumps(dict(proposals=len(PROPOSALS), transient=len(STATES)-len(FULL),
                          terminal=len(FULL), tests=tests, per_matching=h(0, FULL[0]),
                          J_rounds=goal_mass, socket_hits=hits, socket_total=total,
                          J_sockets=Q(hits, total)), indent=2, sort_keys=True, default=str))


if __name__ == '__main__':
    main()
