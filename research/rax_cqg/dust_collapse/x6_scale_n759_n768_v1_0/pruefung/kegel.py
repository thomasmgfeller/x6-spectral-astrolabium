# SPDX-License-Identifier: Apache-2.0
"""N760–761. Causal cones, single-root information and global time cuts."""
from collections import Counter
from itertools import permutations, product
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kern

if not __debug__:
    raise SystemExit('Use Python without -O')

tau = (kern.r - 9*kern.q + 32*kern.ell - 16*kern.v) * kern.Q(1, 8)
stems = set(range(198))
contacts = set(range(198, 210))
fresh = set(range(201, 210))
moves = dict(I="ABC", C="BCA", D="CAB", T="ACB", S="BAC", R="CBA")


def pairs(c):
    return tuple(a+b for a, b in zip("ABC", moves[c], strict=True))


def build(word):
    model = kern.Order()
    for _ in range(2):
        model.stem(6)
    sequence = [p for c in "I"+word for p in pairs(c)]
    for p in sequence:
        parents = [pins["ABC".index(a)+1] for pins, a in zip(model.pins, p, strict=True)]
        model.add("X", tau, parents, late=True, bridge=True)
    model.check()
    assert len(model.t) == 210 and len(set(sequence[3:])) == 9
    # Compute the transitive closure again via successive powers of the cover.
    direct = [anc.difference(*(model.past[i] for i in anc)) for anc in model.past]
    reach = [set() for _ in direct]
    while True:
        updated = [ps.union(*(reach[i] for i in ps)) for ps in direct]
        if updated == reach:
            break
        reach = updated
    assert reach == model.past
    assert sum(map(len, reach)) == 4474
    assert all(anc <= stems for anc in reach)
    assert all(len(reach[i]) == 64 for i in contacts)
    assert all(model.t[i].b < model.t[j].a for j, ps in enumerate(reach) for i in ps)
    return model, {p:i for i, p in enumerate(sequence[3:], 201)}


def time_cut(model):
    before = {i for i, t in enumerate(model.t) if t.b < tau.a}
    after = {i for i, t in enumerate(model.t) if t.a > tau.b}
    tied = {i for i, t in enumerate(model.t) if (t.a,t.b) == (tau.a,tau.b)}
    assert after == {pins[0] for pins in model.pins} == {98,197}
    assert before == stems - after and tied == contacts
    assert all(not model.past[p] & contacts for p in after)
    assert all(not model.past[c] & after for c in contacts)
    return dict(before=len(before), tied=len(tied), after=sorted(after),
                p_time=model.t[98].dec(12), contact_time=tau.dec(14),
                time_scale=kern.D, bounds=[tau.a, tau.b],
                possible_new_counts=[0,9])


def positions(word):
    freq = [Counter() for _ in range(9)]
    for blocks in permutations(word):
        for triple in product(*(permutations(pairs(c)) for c in blocks)):
            for i, p in enumerate(sum(triple, ())):
                freq[i][p] += 1
    assert all(f == Counter({a+b:144 for a in "ABC" for b in "ABC"}) for f in freq)
    return freq


def main():
    a, x = build("ICD")
    b, y = build("TSR")
    f = dict(zip(range(201),range(201)))
    f.update({i:y[p] for p,i in x.items()})
    assert set(f) == set(f.values()) == set(range(210))
    # Full transported cones with both strict and inclusive domains.
    result = {}
    for label, closed in (("strict", False), ("inclusive", True)):
        sizes = Counter()
        for i, j in f.items():
            u = a.past[i].union({i} if closed else set())
            v = b.past[j].union({j} if closed else set())
            assert {f[h] for h in u} == v
            sizes[len(u & fresh)] += 1
            for h in u:
                for name in ("t", "w", "R"):
                    s, t = getattr(a, name)[h], getattr(b, name)[f[h]]
                    assert (s.a, s.b) == (t.a, t.b)
        assert sizes == (Counter({0:201,1:9}) if closed else Counter({0:210}))
        result[label] = dict(sorted(sizes.items()))
    freq = positions("ICD")
    assert freq == positions("TSR")
    times = time_cut(a)
    assert times == time_cut(b)
    data = dict(events=210, relations=4474, cone_histogram_new=result,
                by_position_per_partition=freq, times=times)
    Path("kegel.json").write_text(json.dumps(data, sort_keys=True, indent=2)+"\n", encoding="utf-8")
    print("PASS N760–761 | 210 cones per order | 4474 relations | 196 + 12 + 2")


if __name__ == "__main__":
    main()
