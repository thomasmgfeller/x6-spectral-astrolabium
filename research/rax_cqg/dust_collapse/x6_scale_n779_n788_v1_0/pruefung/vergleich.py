# SPDX-License-Identifier: Apache-2.0
"""N779–782. Fixed labelled prefix, concrete precursor choices, no intermediate cuts."""
from fractions import Fraction as F
from itertools import permutations, product
from math import comb, prod
from pathlib import Path
import sys
import json

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kern

R = range(3)
I = (0,4,8)


def geometry():
    m = kern.Order()
    m.stem(6)
    m.stem(6)
    assert len(m.past) == 198 and max(map(len,m.past)) == 31
    assert all((a < 99) == (b < 99) for b,P in enumerate(m.past) for a in P)
    tau = (kern.r-9*kern.q+32*kern.ell-16*kern.v)*kern.Q(1,8)
    parents = [(m.pins[0][i+1],m.pins[1][j+1]) for i,j in product(R,repeat=2)]
    ideals = [m.past[i] | m.past[j] | {i,j} for i,j in parents]
    assert len(set(map(frozenset,ideals))) == 9
    for a,P in enumerate(ideals):
        assert len(P)==64 and max(P)<198
        assert P.difference(*(m.past[u] for u in P))==set(parents[a])
    # Verify prefix I and an extension with all nine candidate columns.
    for a in I+tuple(range(9)):
        m.add('X',tau,parents[a],late=True,bridge=True)
        assert m.past[-1] == ideals[a]
    m.check()
    assert all(all(i<j for i in P) for j,P in enumerate(m.past))
    return dict(prefix_size=len(m.past[:201]), precursor_size=list(map(len,ideals)),
                parents=parents, prefix_relations=sum(map(len,m.past[:201])))


def transition(n,past,maximal,c):
    return F(sum(comb(past-maximal,i-maximal)*c(i) for i in range(maximal,past+1)),
             sum(comb(n,i)*c(i) for i in range(n+1)))


def main():
    g = geometry()
    # B requires two uses per arm, over all six insertions.
    words = [w for w in product(R, repeat=6) if all(w.count(i)==2 for i in R)]
    bij = list(permutations(R))
    def event(left,right):
        cells = I + tuple(3*i+j for i,j in zip(left,right,strict=True))
        return len(set(cells)) == 9
    csg = [sum(event(u,v) for u,v in product(words,repeat=2)),len(words)**2]
    x6 = [sum(event(tuple(R)*2,a+b) for a,b in product(bij,repeat=2)),len(bij)**2]
    # Independent CSG coupling choices, holding fixed the same natural prefix.
    example = {}
    for name, c in [('ones',lambda i:1),('varying',lambda i:1+i*i),
                    ('only_empty',lambda i:int(i==0))]:
        p = prod(transition(n,64,2,c) for n in range(201,207))
        if name=='only_empty':
            assert p==0
            example[name] = 'no conditional law here'
            continue
        assert p>0 and 0<csg[1]*p<=1
        if name=='ones':
            assert p==F(1,2**849)
        example[name] = dict(word_given_I=str(p), B_given_I=str(p*csg[1]),
                             J_given_I_B=str(p*csg[0]/(p*csg[1])))
    print(json.dumps(dict(geometry=g, x6=x6, csg=csg, delta=str(F(*csg)-F(*x6)),
                          examples=example),sort_keys=True,indent=2))


if __name__=='__main__':
    main()
