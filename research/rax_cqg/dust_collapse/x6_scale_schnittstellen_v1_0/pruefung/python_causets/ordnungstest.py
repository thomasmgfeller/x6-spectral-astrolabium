# SPDX-License-Identifier: Apache-2.0
"""Lokaler Vergleich von X6 mit zwei unveränderten Python-causets-Modulen."""
from collections import Counter
from hashlib import sha256
from importlib.util import find_spec
from pathlib import Path
import argparse
import json
import sys

ROOT = Path(__file__).resolve().parent
PIN = '0bad894fc868e803f648165e89c26d088ce93d4f'
FILES = {
    'causetevent.py': 'cbe90dda00ed8eb51ab0386b8722eb445d56aba1dc2dfa4ac01930f91e85325e',
    'causet.py': '4bae7e44daf83a1afa0e0230d3d2c90c85840c06e37e0f84c87ef0e785de7348',
    'LICENSE.md': 'd00cbc6d2b63178f05c0b88d593a7886b4b8a1412bc7c25f94569107ec19b612',
}
MODEL = '785552f24efe425bea60fc159e3a3c70e9a8b6fb46916f0ce32041d465006ea3'


def _api(matrix):
    if not __debug__:
        raise RuntimeError('Bitte ohne -O oder -OO prüfen.')
    source = json.loads((ROOT/'Quelle.json').read_bytes())
    assert source['commit'] == PIN
    for file, checksum in FILES.items():
        p = ROOT/'causets'/file
        assert not p.is_symlink() and sha256(p.read_bytes()).hexdigest() == checksum
        assert source['files'][file]['sha256'] == checksum
    # Nur die beiden Originalmodule laden, kein Installations- oder Plotmodul.
    sys.path.insert(0, str(ROOT))
    try:
        pkg = find_spec('causets')
        if pkg is None or pkg.origin is not None:
            raise RuntimeError('Andere causets-Installation im Suchpfad. Isolierte Umgebung verwenden.')
        from causets.causetevent import CausetEvent
        Causet = None
        if matrix:
            from causets.causet import Causet
        for name in ('causetevent', 'causet') if matrix else ('causetevent',):
            assert Path(sys.modules['causets.' + name].__file__).resolve() == ROOT/'causets'/(name+'.py')
        return CausetEvent, Causet
    finally:
        sys.path.pop(0)


def _matrizen(C, n, relation, links, sizes, levels):
    import numpy as np
    def matrix(pairs):
        M = np.zeros((n, n), dtype=bool)
        for i, j in pairs:
            M[i, j] = True
        return M
    M, L = matrix(relation), matrix(links)
    # C[i,j] indiziert die Zukunft von i. Matrixkonstruktor nummeriert ab 1.
    c = C.FromFutureMatrix(M)
    ev = [c.find(i+1) for i in range(n)]
    c.link()
    assert c.Card == n and c.LinkCount() == len(links)
    assert np.array_equal(c.FutureMatrix(ev), M) and np.array_equal(c.PastMatrix(ev), M.T)
    assert np.array_equal(c.LinkFutureMatrix(ev), L) and np.array_equal(c.LinkPastMatrix(ev), L.T)
    assert C.LayerNumbers(ev) == [levels[i] for i in range(n)]
    assert c.getHeight() == max(levels.values())+1
    assert all(C.IntervalCard(ev[i], ev[j], includeBoundary=False) == k
               for (i, j), k in sizes.items())
    a, b = ev[17], ev[20]
    # Kontrollrechnungen an derselben Version. Sie gehen nicht in die Auswertung ein.
    common = len(a.Future & b.Future)
    shortcut = len(C.FutureOf({a, b}, intersect=True))
    assert common == {25: 9, 26: 10}[n] and shortcut == 0
    links_only = C.FromFutureMatrix(L)
    order = [links_only.find(i+1) for i in range(n)]
    partial = links_only.FutureMatrix(order)
    assert not (partial & ~M).any()
    assert int(partial.sum()) == {25: 158, 26: 173}[n]
    return dict(Vollmatrix='PASS', Intervalle=len(sizes),
                Kontrollfall_nur_Linkmatrix=int(partial.sum()),
                Fehlend_nach_Linkmatrix=int((M & ~partial).sum()),
                FutureOf_intersect_Anzahl=shortcut, Mengenschnitt_Anzahl=common)


def _fall(n, data, Event, C):
    V = range(n)
    relation = set(map(tuple, data['E']))
    assert len(relation) == len(data['E']) and all(i in V and j in V and i != j for i, j in relation)
    assert all((i, l) in relation for i, j in relation for k, l in relation if j == k)
    # Referenz ohne Bibliothek. Die Links werden direkt aus dem Archiv bestimmt.
    sizes = {(i, j): sum((i, k) in relation and (k, j) in relation for k in V)
             for i, j in relation}
    links = {p for p, k in sizes.items() if k == 0}
    parents = {j: {i for i, k in links if k == j} for j in V}
    before = {j: sum(k == j for i, k in relation) for j in V}
    levels = {}
    for j in sorted(V, key=before.get):
        levels[j] = 1 + max((levels[i] for i in parents[j]), default=-1)
    # Aufbau nur aus direkten Eltern. Zwei Reihenfolgen und verschiedene Labels.
    for sign in [1, -1]:
        e = {}
        for j in sorted(V, key=lambda i: (before[i], sign*i)):
            e[j] = Event(label=sign*j, past={e[i] for i in parents[j]})
        index = {v: i for i, v in e.items()}
        assert {(i, j) for i in V for j in V if e[i] < e[j]} == relation
        assert {(i, index[v]) for i in V for v in e[i].Future} == relation
        assert {(i, j) for i in V for j in V if e[i].isFutureLink(e[j])} == links
        assert {(index[v], j) for j in V for v in e[j].LinkPast} == links
        assert {(i, j): len(e[i].Future & e[j].Past) for i, j in relation} == sizes
        assert all(Event.isLink(e[i], e[j]) == ((i, j) in links) for i, j in relation)
        a, b = e[17], e[20]
        assert a.Past == b.Past == {e[0]} and a.Future == b.Future
        assert a.LinkFuture == b.LinkFuture == {e[18], e[22]}
        assert e[18].isSpacelikeTo(e[22]) and a.isSpacelikeTo(b)
        assert Event.isLink(a, b) and not a.isFutureLink(b)  # Kontrollfall
        twins = [[i, j] for i in V for j in V if i < j and
                 e[i].Past == e[j].Past and e[i].Future == e[j].Future]
        assert twins == [[4, 5], [17, 20]] + ([[23, 24]] if n == 26 else [])
        ideals = {frozenset()}
        for event in e.values():
            ideals |= {X | {event} for X in ideals if event.Past <= X}
        assert len(ideals) == {25: 470, 26: 506}[n]
        ready = [X for X in ideals if e[18] not in X and e[18].Past <= X]
        assert len(ready) == {25: 94, 26: 108}[n] and sum(e[22] not in X for X in ready) == 32
    hist = Counter(sizes.values())
    D = n - hist[0] + 9*hist[1] - 16*hist[2] + 8*hist[3]
    assert (len(relation), len(links), D) == {25: (190, 40, 46), 26: (205, 45, -48)}[n]
    out = dict(N=n, Relationen=len(relation), Links=len(links), Intervalle_N0_bis_N3=[hist[k] for k in range(4)],
               D_X6=D, Kettenhoehe_Ereignisse=max(levels.values())+1, Zwillinge=twins,
               Ideale=len(ideals), vor_18=len(ready), davon_ohne_22=32,
               gemeinsame_direkte_Nachfolger=sorted(index[v] for v in a.LinkFuture & b.LinkFuture),
               Kontrollfall_17_20=dict(isLink=Event.isLink(a,b), isFutureLink=a.isFutureLink(b)))
    if C is not None:
        out['Matrix'] = _matrizen(C, n, relation, links, sizes, levels)
    return out


def run(model_path=None, matrix=False):
    Event, C = _api(matrix)
    data = (ROOT/'Modell.json' if model_path is None else Path(model_path)).read_bytes()
    assert sha256(data).hexdigest() == MODEL
    model = json.loads(data)[0]
    results = [_fall(n, model[str(n)], Event, C) for n in (25, 26)]
    return {'Python-causets': PIN, 'X6_SHA256': MODEL, 'Aufbauvarianten': 2,
            'Modus': 'CausetEvent + Causet' if matrix else 'CausetEvent', 'Ergebnisse': results}


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('modell', nargs='?', type=Path, help='Optionaler Pfad zur unveränderten Modell.json.')
    parser.add_argument('--matrix', action='store_true', help='Causet mit bereits vorhandenem NumPy prüfen.')
    opts = parser.parse_args()
    print(json.dumps(run(model_path=opts.modell, matrix=opts.matrix), sort_keys=True, ensure_ascii=False, indent=2))
