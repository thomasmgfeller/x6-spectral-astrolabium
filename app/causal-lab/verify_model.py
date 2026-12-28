#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Cross-check model.js against the existing X6 interval kernel and exhaustive search."""
from collections import Counter
from functools import lru_cache
from hashlib import sha256
from itertools import combinations, product
from pathlib import Path
import json
import runpy
import subprocess

if not __debug__:
    raise SystemExit("Assertions required. Run python3 -IBS verify_model.py")

HERE = Path(__file__).resolve().parent
ROOT = next((p for p in HERE.parents if (p / "research/rax_cqg").is_dir()), None)
if ROOT is None:
    raise SystemExit("Expected a checkout containing research/rax_cqg.")
KERNEL = (ROOT / "research/rax_cqg/dust_collapse"
          / "x6_scale_n259_n298_v1_0/pruefung/grad/kern.py")
HASH = "a656777168dd235df423f585f568bbaaddc5784ebd7603f4a845a5b6ee23dade"
V = range(4)
I = range(6)
EDGES = list(combinations(V, 2))


def decode(word):
    """Prüfer word of length two to an ordered list of three edges."""
    left = set(V)
    edges = []
    while word:
        leaf = min(left.difference(word))
        edges.append(tuple(sorted((leaf, word[0]))))
        left.remove(leaf)
        word = word[1:]
    edges.append(tuple(sorted(left)))
    return edges


def reference():
    assert sha256(KERNEL.read_bytes()).hexdigest() == HASH, "Unexpected X6 kernel"
    kernel = runpy.run_path(str(KERNEL))
    scale = kernel["D"]
    peaks, verdict, actions = {}, {}, set()
    for word in product(V, repeat=2):
        pairs = decode(word)
        tree = ''.join('1' if e in pairs else '0' for e in EDGES)
        order = kernel["Order"]()
        for _ in V:
            order.stem(6)
        for pair in pairs:
            order.finish(pair, "4.80")
        order.check()
        assert len(order.t) == 399 and len(order.targets) == 72 and len(order.held) == 236
        actions.add((order.S.a, order.S.b))
        # Enclose max_i |R_i| from both sides, including zero-crossing intervals.
        low = max(max(0, r.a, -r.b) for r in order.R)
        high = max(max(-r.a, r.b) for r in order.R)
        assert high < 25000 * scale or low > 25000 * scale
        peaks[tree] = float(kernel["I"](low, high).dec(9))
        verdict[tree] = "pass" if high < 25000 * scale else "fail"
        assert (verdict[tree] == "pass") == (word[0] != word[1])
    assert len(actions) == 1 and len(peaks) == 16
    return peaks, verdict


def verify():
    peaks, truth = reference()
    actual = json.loads(subprocess.check_output(
        ["node", "test_model.js", "--json"], cwd=HERE))
    assert actual["edges"] == ["AB", "AC", "AD", "BC", "BD", "CD"]
    assert actual["peaks"] == peaks
    assert len(actual["all"]) == 729

    def worlds(state):
        return tuple(sorted(t for t in truth if all(
            x == '?' or x == y for x, y in zip(state, t, strict=True))))

    def status(ts):
        labels = {truth[t] for t in ts}
        if not labels:
            return "conflict"
        if len(labels) > 1:
            return "open"
        return labels.pop()

    @lru_cache(None)
    def allowed(ts):
        return tuple(i for i in I if len({t[i] for t in ts}) == 2)

    @lru_cache(None)
    def feasible(ts, budget):
        if status(ts) != 'open':
            return True
        return budget > 0 and any(suffices(ts, i, budget) for i in allowed(ts))

    def suffices(ts, i, budget):
        return all(feasible(tuple(t for t in ts if t[i] == x), budget - 1) for x in '01')

    def check_conflict(state, indices):
        def compatible(subset):
            return any(all(state[i] == t[i] for i in subset) for t in truth)
        supplied = [i for i in I if state[i] != '?']
        assert set(indices) <= set(supplied) and not compatible(indices)
        assert all(compatible(c) for c in combinations(supplied, len(indices) - 1))

    def swap(tree, remove, add):
        old = {i for i in I if tree[i] == '1'}
        new = (old - {remove}) | {add}
        candidate = ''.join('1' if i in new else '0' for i in I)
        reason = None
        if remove == add:
            reason = 'same'
        elif remove not in old:
            reason = 'missing'
        elif add in old:
            reason = 'present'
        elif candidate not in truth:
            reason = 'disconnected'
        return dict(before=tree, after=None if reason else candidate,
                    status='invalid' if reason else truth[candidate], reason=reason)

    counts, depths, swaps = Counter(), Counter(), Counter()
    partial, cases, valid = 0, 0, 0
    robust, distinct = Counter(), {}
    open_classes = Counter()
    for state in map(''.join, product('01?', repeat=6)):
        ts = worlds(state)
        result = actual["all"][state]
        d = result["decision"]
        assert d["status"] == status(ts)
        counts[status(ts)] += 1
        assert d["paths"] == [t for t in ts if truth[t] == 'pass']
        assert d["stars"] == [t for t in ts if truth[t] == 'fail']
        if not ts:
            check_conflict(state, d["conflict"])
        else:
            assert d["conflict"] == []
        depth = next(n for n in range(7) if feasible(ts, n))
        optimal = [i for i in allowed(ts) if depth and suffices(ts, i, depth)]
        assert d["depth"] == depth and d["next"] == optimal
        if ts:
            depths[depth] += 1
            partial += int(not depth and len(ts) > 1)
        safe = 0
        for (i, j), out in zip(product(I, repeat=2), result["swaps"], strict=True):
            rows = [swap(t, i, j) for t in ts]
            good = [r['after'] for r in rows if r['status'] == 'pass']
            bad = [r['after'] for r in rows if r['status'] == 'fail']
            n = len(good) + len(bad)
            label = 'invalid' if n < len(ts) else status(good + bad)
            assert out == dict(status=label, rows=rows, paths=good, stars=bad,
                               valid=n, invalid=len(ts)-n)
            swaps[label] += 1
            cases += len(ts)
            valid += n
            safe += int(label == "pass")
        if status(ts) == 'open':
            robust[safe] += 1
            distinct[ts] = safe
            open_classes[len(d["paths"]), len(d["stars"]), safe] += 1
    assert robust == {0: 91, 2: 72}
    assert Counter(distinct.values()) == {0: 67, 2: 24}
    assert open_classes == {(1, 1, 2): 72, (2, 1, 0): 48, (4, 1, 0): 24,
                            (2, 2, 0): 6, (6, 2, 0): 12, (12, 4, 0): 1}
    assert cases == 36864 and valid == 6912
    assert counts == {'pass': 288, 'fail': 72, 'open': 163, 'conflict': 206}
    assert depths == {0: 360, 1: 120, 2: 30, 3: 12, 4: 1}
    assert partial == 84 and sum(swaps.values()) == 729 * 36
    for tree in truth:
        if truth[tree] == 'fail':
            assert sum(swap(tree, i, j)['status'] == 'pass' for i, j in product(I, repeat=2)) == 6
    print("X6 kernel SHA-256", HASH)
    print("16 trees x 399 sites | max |R|", dict(Counter(peaks.values())))
    print("729 states", dict(counts), "| decided with multiple worlds", partial)
    print("Depth for consistent states", dict(sorted(depths.items())))
    print("26244 exchanges", dict(swaps), "| world rows", cases, "| valid rows", valid)
    print("Robust single exchanges for open observations", dict(robust),
          "| by distinct set of possible worlds", dict(Counter(distinct.values())))
    print("PASS Python / JavaScript | fixed N262–264 assumptions")


if __name__ == '__main__':
    verify()
