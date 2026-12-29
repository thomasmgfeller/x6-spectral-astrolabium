# SPDX-License-Identifier: Apache-2.0
"""N762. Static prescribed subsets, contact susceptibility and exact controls."""
import copy
import json
import sys
from fractions import Fraction as F
from itertools import combinations, permutations, product
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kern as K

V = range(3)
cells = list(product(V, repeat=2))
tau = (K.r - 9*K.q + 32*K.ell - 16*K.v)*F(1, 8)
mass = K.A + 2*K.B(tau)
gamma = mass*F(1, 16) - 2*(tau-K.r)**2
weight = mass*(1/K.L)


def independent_derivative():
    # Exact polynomial coefficient extraction from the reduced scalar action
    # at midpoint data. Not a time evolution or a physical perturbation.
    v, l = (F(t.a+t.b, 2*K.D) for t in (K.v, K.ell))
    def action(a, b):
        times = [(c, t) for x in (a, b) for c, t in
                 ((1, K.r+x), (-9, K.q), (32, l), (-16, v))]
        z = sum(c*t for c, t in times)/sum(c for c, t in times)
        w = (K.A + sum(c*(z-t)**2 for c, t in times))/K.L
        return 16-1024*w*w

    def mixed(h):
        return sum(i*j*action(i*h, j*h) for i, j in product((-1, 1), repeat=2))/(4*h*h)
    # Total degree <= 4. Symmetric mixed difference has only O(h^2) error.
    result = (4*mixed(F(1, 2))-mixed(F(1)))/3 * K.L**2/4096
    assert gamma.a < result*K.D < gamma.b
    return K.iv(result).dec(12)


def signature(X):
    a = [[int(i == j)+int((i,j) in X) for j in V] for i in V]
    det = sum(a[0][i]*(a[1][i-2]*a[2][i-1]-a[2][i-2]*a[1][i-1]) for i in V)
    minor = any(a[i][j]*a[u][v] != a[i][v]*a[u][j]
                for (i,u),(j,v) in product(combinations(V,2),repeat=2))
    # Nonzero since I is prescribed.
    return (3 if det else 2 if minor else 1, abs(det))


def prefixes(sign, k):
    full, rem = divmod(k, 3)
    for p in permutations(V):
        groups = [[(i, (sign*i+b)%3) for i in V] for b in p]
        for tail in combinations(groups[full] if rem else [], rem):
            yield frozenset(tail).union(*groups[:full])


def main():
    assert gamma.inside('1.18297402', '1.18297403')
    base = K.Order()
    base.stem(6)
    base.stem(6)
    def attach(o, i, j):
        return o.add('X', tau, [o.pins[0][1+i], o.pins[1][1+j]], late=True, bridge=True)
    for i in V:
        attach(base, i, i)
    base.check()

    def key(z):
        return z.a, z.b
    profiles = {}
    actions = {}
    cuts = []
    for k in range(10):
        for seq in combinations(cells, k):
            o = copy.copy(base)
            for name, value in vars(o).items():
                if isinstance(value, list):
                    setattr(o, name, value.copy())
            for i,j in seq:
                attach(o,i,j)
            o.check()
            assert all((z-weight).zero() for z in o.w[198:])
            assert all(z.zero() for z in o.R[198:])
            assert (o.S-base.S-k*(16-1024*weight**2)).zero()
            assert actions.setdefault(k, key(o.S)) == key(o.S)
            h = tuple(sum(x[side] == i for x in seq) for side in (0,1) for i in V)
            profile = tuple(map(key,o.R[:201]))
            assert profiles.setdefault(h,profile) == profile
        plus,minus = [set(prefixes(s,k)) for s in (1,-1)]
        def counts(cuts):
            return {tuple(sum(x[d] == i for x in X) for d in (0,1) for i in V) for X in cuts}
        assert counts(plus)==counts(minus)
        p,m = ({signature(X) for X in sets} for sets in (plus,minus))
        assert bool(p & m) == (k in (0,1,8,9))
        common_det = {d for _,d in p} & {d for _,d in m}
        assert bool(common_det) == (k in (0,1,6,8,9))
        cuts.append(dict(k=k, subsets_per_family=[len(plus),len(minus)],
                         plus=sorted(p), minus=sorted(m), common_det=sorted(common_det),
                         reaction_profiles=len(counts(plus))))
    assert len(set(profiles.values())) == len(profiles)
    assert len(set(actions.values())) == 10
    output = dict(static_subsets=2**9, reaction_profiles=len(profiles),
                  action_values=len(actions), mass=mass.dec(12),
                  weight=weight.dec(12), gamma=gamma.dec(12),
                  gamma_midpoint_check=independent_derivative(), cuts=cuts,
                  signature=['rank','abs_det_normalized'])
    Path('wirkung.json').write_text(json.dumps(output,sort_keys=True,indent=2)+'\n', encoding='utf-8')
    print('PASS N762 | 512 prescribed subsets | mixed response and exact polynomial check')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run without -O')
    main()
