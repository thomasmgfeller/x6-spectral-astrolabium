# SPDX-License-Identifier: Apache-2.0
"""Independent test of N616 serial admission for the fixed I | J experiment."""
from collections import Counter, defaultdict
from itertools import permutations
from math import factorial
from pathlib import Path
import json

# Each of nine additional contacts is unique. Initial I is held fixed.
CELLS = tuple((i, j) for i in range(3) for j in range(3))
CODES = dict(I='ABC', C='BCA', D='CAB', T='ACB', S='BAC', R='CBA')
NAMES = {tuple('ABC'.index(x) for x in seq): name for name, seq in CODES.items()}


def admitted(seq):
    left, right = [1]*3, [1]*3
    for i, j in seq:
        if left[i] != min(left) or right[j] != min(right):
            return False
        left[i] += 1
        right[j] += 1
    return True


def word(seq):
    parts = []
    for k in (0, 3, 6):
        edges = sorted(seq[k:k+3])
        assert [i for i, j in edges] == [0, 1, 2]
        parts.append(NAMES[tuple(j for i, j in edges)])
    return ''.join(parts)


def neighbours(seq, blocks):
    for i in range(8):
        yield seq[:i]+(seq[i+1],seq[i])+seq[i+2:]
    if blocks:
        for i in (0, 3):
            yield seq[:i]+seq[i+3:i+6]+seq[i:i+3]+seq[i+6:]


def connected(graph, blocks):
    unseen = set(graph)
    rows = []
    while unseen:
        stack = [unseen.pop()]
        words = Counter()
        while stack:
            seq = stack.pop()
            words[graph[seq]] += 1
            for other in neighbours(seq, blocks):
                if other in unseen:
                    unseen.remove(other)
                    stack.append(other)
        assert len({frozenset(s) for s in words}) == 1
        rows.append(dict(size=sum(words.values()), words=sorted(words)))
    return sorted(rows, key=lambda x: x['words'])


def counts(seq):
    c = [1]*6
    for i, j in seq:
        c[i] += 1
        c[j+3] += 1
    return tuple(c)


def main():
    valid = {s:word(s) for s in permutations(CELLS) if admitted(s)}
    assert len(valid) == 2592
    assert Counter(valid.values()) == {''.join(w):216 for group in ('ICD','TSR')
                                        for w in permutations(group)}
    transitions = Counter()
    observations = [defaultdict(set) for _ in range(10)]
    counters = [defaultdict(set) for _ in range(10)]
    for seq, w in valid.items():
        for i, other in enumerate(neighbours(seq, False), 1):
            assert (other in valid) == (i % 3 != 0)
            if other in valid:
                transitions[i] += 1
        # Track parity relative to the first pairing. There is no measured phase.
        group = tuple(sorted(sum(i == j for i, j in seq[k:k+3]) for k in (0,3,6)))
        assert group == ((0,0,3) if 'I' in w else (1,1,1))
        for k in range(10):
            observations[k][frozenset(seq[:k])].add(group)
            counters[k][counts(seq[:k])].add(group)
    single = connected(valid,False)
    larger = connected(valid,True)
    assert [r['size'] for r in single] == [216]*12
    assert [r['size'] for r in larger] == [1296]*2
    cuts = []
    for k,(seen,c) in enumerate(zip(observations, counters)):
        assert all(len(x) == (1 if 2 <= k <= 7 else 2) for x in seen.values())
        assert all(len(x) == 2 for x in c.values())
        cuts.append(dict(new_contacts=k,subsets=len(seen),counter_vectors=len(c),
                         ambiguous_subsets=sum(len(x)==2 for x in seen.values()),
                         ambiguous_counters=sum(len(x)==2 for x in c.values())))
    return dict(fixed_prefix='I',suffix='J',all_orders=factorial(9),admissible=len(valid),
                admissible_after_swapping_positions_i_and_next_1_based=[transitions[i] for i in range(1,9)],
                adjacent_components=single,also_allow_adjacent_block_swaps=larger,artificial_cuts=cuts)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run without -O')
    Path('kontrolle.json').write_text(json.dumps(main(),indent=2,sort_keys=True)+'\n', encoding='utf-8')
    print('PASS N616 | 9! orders | 2592 accepted | adjacent swaps and prefix sets')
