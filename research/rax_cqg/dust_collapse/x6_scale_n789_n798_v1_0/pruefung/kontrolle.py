# SPDX-License-Identifier: Apache-2.0
"""N791–792. Independent lower bound uniform in both stem release times."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations, permutations, product
import json
from math import comb, factorial, prod

F = tuple(map(factorial, range(88)))
J = (1,)*9


def pmean():
    # The first six vertices of a branch form two chains of length three.
    # The later of the two first vertices is at position L.
    positions = set(range(1,7))
    count = Counter(max(min(z),min(positions-set(z))) for z in combinations(sorted(positions),3))
    assert count == {2:12,3:6,4:2}
    # CDF of the L-th order statistic of 13 uniforms, averaged over L,
    # in the basis t^i (1-t)^(13-i), scaled by 20.
    c = [comb(13,i)*sum(n for j,n in count.items() if i>=j) for i in range(14)]
    # Integral of the cube of the CDF on [0,1].
    return sum(Q(c[i]*c[j]*c[k],20**3*40*comb(39,i+j+k))
               for i,j,k in product(range(14),repeat=3))


def matrices():
    for a,b,c,d in product(range(4),repeat=4):
        m = (a,b,3-a-b,c,d,3-c-d,3-a-c,3-b-d,a+b+c+d-3)
        if min(m)>=0:
            yield m


@lru_cache(maxsize=None)
def fold(word,exps):
    """Integrate an ordered simplex from the last endpoint backwards.
    Key (r,d) records q degree and upper-limit degree, coefficient scaled by d!.
    """
    if not word:
        return {(0,0):1}
    right = word[0]=='R'
    a = exps[0]
    out = defaultdict(int)
    for (r,d),v in fold(word[1:],exps[1:]).items():
        for l in range(a+1):
            b = v*(-1)**l*comb(a,l)*13
            for k in (range(1,14) if right else (13,)):
                h = d+k+l
                u = r+k if right else r
                out[u,h] += b*comb(12,k-1)*(F[h-1]//F[d])
    return out


def coefficients():
    # Sum over named matrices. A common factor 9! converts 1/prod(m!) to integers.
    weights = {m:F[9]//prod(F[x] for x in m) for m in matrices()}
    assert sum(weights.values()) == (F[9]//F[3]**3)**2
    total,good = [0]*40,[0]*40
    for z in range(4):
        # z right endpoints lie inside the shorter residual interval.
        for rights in combinations(range(3+z),z):
            w = ''.join('R' if i in rights else 'L' for i in range(3+z))
            left = [i for i in range(3+z) if i not in rights]
            right = list(rights)+[6]*(3-z)
            mult = F[3]*comb(3,z)*F[z]
            grouped = Counter()
            for m,weight in weights.items():
                a = [0]*(3+z)
                for i,j in product(range(3),repeat=2):
                    a[min(left[i],right[j])] += m[3*i+j]
                assert sum(a)==9
                grouped[tuple(a),m==J] += mult*weight
            for (a,hit),weight in grouped.items():
                for (r,d),v in fold(w,a).items():
                    f = weight*v*(F[87]//F[d])
                    total[r] += f
                    if hit:
                        good[r] += f
    # Constant coefficient from the third moments of the three left endpoints.
    third = Q(F[3]*F[13],F[16])
    assert total[0] == F[87]*sum(weights.values())*third**3
    assert good[0] == F[87]*F[9]*third**3
    return good,total


def main():
    if not __debug__:
        raise SystemExit('Run without -O')
    rounds = list(permutations(range(3)))
    x6 = Q(sum(all(len(set(col))==3 for col in zip(*t))
               for t in product(rounds,repeat=3)),len(rounds)**3)
    assert x6 == Q(1,18)
    mean = pmean()
    good,total = coefficients()
    assert all(0<x<=y for x,y in zip(good,total))
    ratios = [Q(x,y) for x,y in zip(good,total)]
    lower = min(ratios)*mean**2
    assert lower > Q(8,125) > x6
    print(json.dumps(dict(x6=x6,mean_p=mean,coefficient_count=len(ratios),
                          minimum_ratio=min(ratios),minimum_index=ratios.index(min(ratios)),
                          lower_bound=lower),indent=2,sort_keys=True,default=str))


if __name__=='__main__':
    main()
