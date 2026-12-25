# SPDX-License-Identifier: Apache-2.0
"""N20. Enumerate boundary permutations and test equal splitting on the carriers."""
from ast import literal_eval
from collections import Counter
from fractions import Fraction
from hashlib import sha256
from itertools import permutations
from math import prod
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise SystemExit('Run without -O')
root = Path(__file__).resolve().parents[1]
ref = run_path(str(root / 'ref/n15/test.py'))


def cases():
    for m in (12, 24, 48, 96):
        for d in range(m - 3):
            C = ref['history'](ref['seed'](m, d))
            G = ref['recover'](C)
            for k in (0, 1):
                yield m, d, k, C, G


def boundary(g, k):
    inside = {i for i in g if (len(g[i]) > 2 if k else len(g[i]) != 2)}
    return {frozenset([x, y]) for x in g for y in g[x] if (x in inside) != (y in inside)}


def edge_map(g, h, C, k):
    A, B = boundary(g, k), boundary(h, k)
    born = {frozenset(C[y].intersection(g)): y for y in h}
    assert len(born) == len(h)
    tr = {e: born[e] for e in A}
    choices = {e: {f for f in B if x in f} for e, x in tr.items()}
    maps = []
    if len(A) == len(B):
        for image in permutations(B):
            pairs = dict(zip(choices, image))
            if all(f in choices[e] for e, f in pairs.items()):
                maps.append(pairs)
    return tr, choices, maps


def data(C, G, k):
    return [edge_map(g, h, C, k) for g, h in zip(G, G[1:])]


def paths(L):
    if any(len(maps) != 1 for _, _, maps in L):
        return []
    tracks = []
    for e in L[0][0]:
        p = []
        for tr, _, maps in L:
            p.append(tr[e])
            e = maps[0][e]
        tracks.append(tuple(p))
    return tracks


def baseline():
    # Compare every entry in N17's published output, including the empty matching.
    traces = {}
    for s in (root/'ref/n17/Lauf.txt').read_text().splitlines():
        if s.startswith('m '):
            m = int(s.split()[1])
        if s.startswith('d '):
            group = literal_eval(s[2:s.index(']')+1])
            a, b = s.split('!=2 ')[1].split(' >2 ')
            for d in group:
                traces[m, d, 0] = literal_eval(a)
                traces[m, d, 1] = literal_eval(b)
    assert len(traces) == 336
    return traces


def main():
    assert sha256(Path(__file__).with_name('Plan.md').read_bytes()).hexdigest() == 'e7bb99ab2b37ee39564c7f3c74247b121e92ef3a7c6e90cbdb502aa0ec5c2e1c'
    old = baseline()
    stats = [Counter(), Counter()]
    print('m d k | Rand | Zahl der Paarungen | lokal eindeutig | kleinster und grösster verbleibender Einzelanteil pro Schritt (vier Trägerübergänge)')
    for m, d, k, C, G in cases():
        L = data(C, G, k)
        b = tuple(len(boundary(g, k)) for g in G)
        n = [len(M) for _, _, M in L]
        lost = tuple(sum(not a for a in r.values()) for _, r, _ in L)
        assert old.pop((m, d, k)) == (b, lost, tuple(map(bool, n)))
        rename = {x: sha256(str(x).encode()).digest() for x in C}
        assert len(set(rename.values())) == len(C)
        D = {rename[x]: {rename[v] for v in C[x]} for x in reversed(C)}
        H = ref['recover'](D)
        L2 = data(D, H, k)
        prefix = {}
        local, shares = [], []
        def edge(e):
            return frozenset(rename[i] for i in e)
        for j, (tr, r, M) in enumerate(L):
            prefix.update({x: C[x] for x in G[j]})
            prefix.update({x: C[x] for x in G[j+1]})
            P = ref['recover'](prefix)
            assert edge_map(P[-2], P[-1], prefix, k) == L[j]
            T, R, N = L2[j]
            assert {edge(e): rename[x] for e, x in tr.items()} == T
            assert {edge(e): {edge(f) for f in a} for e, a in r.items()} == R
            assert len(M) == len(N)
            assert all({edge(e): edge(f) for e, f in p.items()} in N for p in M)
            local.append(int(bool(M) and all(len(a)==1 for a in r.values())))
            if j < 4:
                nxt = L[j+1][0]
                row = []
                for e, x in tr.items():
                    children = {y for y in G[j+2] if x in C[y]}
                    assert len(children) == len(G[j+1][x]) > 0
                    kept = children.intersection(nxt.values())
                    assert kept == {nxt[f] for f in r[e]}
                    row.append(Fraction(len(kept), len(children)))
                shares.append(row)
        p = paths(L)
        assert {tuple(rename[x] for x in t) for t in p} == set(paths(L2))
        if d:
            out = stats[k]
            out['exist'] += int(prod(n)>0)
            out['unique'] += int(prod(n)==1)
            out['local'] += int(all(local))
            out['tracks'] += len(p)
            out['closure'] += int(all(b[:5]) and all(all(v==1 for v in row) for row in shares))
            if p:
                out['unique_closed'] += int(all(v==1 for row in shares for v in row))
                for j in range(4):
                    assert {t[j] for t in p} == set(L[j][0].values())
                    assert {t[j+1] for t in p} == set(L[j+1][0].values())
                    assert all(t[j] in C[t[j+1]] for t in p)
                    out['intact'] += sum(len(G[j+1][t[j]])==1 for t in p)
                    out['moves'] += len(p)
                    for v in shares[j]:
                        out['kept_'+str(v)] += 1
        else:
            assert not any(b) and not p
        print(m, d, k, '|', *b, '|', *n, '|', *local, '|',
              *[f'{min(row)}..{max(row)}' if row else '-' for row in shares])
    assert not old
    assert [a['exist'] for a in stats] == [129, 132]
    for k, a in enumerate(stats):
        print(k, sorted(a.items()))
    print('PASS N20 | 336 Randfolgen, 1680 Präfixtests und Umbenennungen | P3 HOLD')


if __name__ == '__main__':
    main()
