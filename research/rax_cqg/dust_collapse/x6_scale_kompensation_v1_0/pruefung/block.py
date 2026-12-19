# SPDX-License-Identifier: Apache-2.0
"""Prüft die endlichen Voraussetzungen des Blocksatzes in Block.md."""
from collections import Counter
from hashlib import sha256
from pathlib import Path
import json


def _pruefe(n, relation):
    alt = set(range(n))
    ende = n - 1
    rand = {0, 1, 2, 8, 9, 10, ende}
    vor = {j: {i for i, k in relation if k == j} for j in alt}
    nach = {i: {j for k, j in relation if i == k} for i in alt}
    assert all(i in alt and j in alt and vor[i] < vor[j] for i, j in relation)
    assert vor[18] == {0, 1, 2, 15, 16, 17, 20}
    assert nach[12] == {14, 7, 8, 9, 10}
    assert nach[14] == {7, 8, 9, 10}
    assert nach[7] == {8, 9, 10}
    assert {8, 9} <= vor[10] and 8 in vor[9]
    assert ende not in nach[7] and not nach[ende]
    # Jedes Ideal entsteht einmal in einer festen topologischen Reihenfolge.
    ideale = [frozenset()]
    for j in sorted(alt, key=lambda i: (len(vor[i]), i)):
        ideale += [s | {j} for s in ideale if vor[j] <= s]
    assert len(ideale) == len(set(ideale)) == {25: 470, 26: 506}[n]
    anzahl = Counter()
    for s in ideale:
        assert all(vor[j] <= s for j in s)
        if 18 not in s:
            continue
        k = {i: len(nach[i] & s) for i in s}
        r = len(s & {8, 9, 10})
        assert s & {8, 9, 10} == set(range(8, 8 + r))
        if r:
            i = {1: 12, 2: 14, 3: 7}[r]
            assert i in s - rand and k[i] == 3
            anzahl[f'Zeuge_{i}'] += 1
        else:
            aktiv = {i for i in s & rand if k[i] < 4}
            assert aktiv in (set(), {2}, {ende})
            anzahl['Rand_T' if ende in aktiv else 'Rand_2' if aktiv else 'Rand_leer'] += 1
    assert sum(anzahl.values()) == {25: 110, 26: 132}[n]
    assert anzahl['Rand_leer'] == {25: 88, 26: 104}[n]
    assert anzahl['Rand_T'] == 8 and anzahl['Rand_2'] == 2
    assert all(anzahl[f'Zeuge_{i}'] == {25: 4, 26: 6}[n] for i in (12, 14, 7))
    return dict(Ideale=len(ideale), Mit_18=sum(anzahl.values()), **dict(anzahl))


def run(modell):
    if not __debug__:
        raise RuntimeError('Ohne -O oder -OO prüfen.')
    raw = Path(modell).read_bytes()
    assert sha256(raw).hexdigest() == '785552f24efe425bea60fc159e3a3c70e9a8b6fb46916f0ce32041d465006ea3'
    daten = json.loads(raw)[0]
    return {str(n): _pruefe(n, set(map(tuple, daten[str(n)]['E']))) for n in (25, 26)}


if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('modell', type=Path, help='unveränderte Modell.json aus A7')
    print(json.dumps(run(parser.parse_args().modell), indent=2, sort_keys=True))
