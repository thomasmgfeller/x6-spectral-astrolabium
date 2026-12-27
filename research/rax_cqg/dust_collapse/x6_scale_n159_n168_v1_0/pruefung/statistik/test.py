# SPDX-License-Identifier: Apache-2.0
"""N167. Exakte Momente bei gleichverteilten Reihenfolgen."""
from fractions import Fraction as Q
from itertools import combinations,permutations
from math import comb
if not __debug__:
    raise SystemExit("Ohne -O starten.")
rows = ('00101/00220/12021/02200/10100','00020/02002/00600/20020/02000',
        '00101/01030/10401/03010/10100')
weights = [Q(1,k) for k in range(24,42)]
for label,matrix in zip(('I','II','III'),rows):
    D = sorted(4*(i//5+i%5-4) for i,k in enumerate(matrix.replace('/','')) for _ in range(int(k)))
    assert len(D)==18 and sum(D)==0
    v = Q(sum(x*x for x in D),18)
    cov = Q(sum(x*y for x,y in permutations(D,2)),18*17)
    fourth = Q(sum(x**4 for x in D),18)
    assert v==Q(64,3) and cov==-v/17
    assert fourth==(Q(4096,3) if label=='III' else 1024)
    for k in range(19):
        # Alle Teilmengen der indizierten Spitzen. Jede hat dieselbe Masse.
        a = [sum(t) for t in combinations(D,k)]
        assert len(a)==comb(18,k) and sum(a)==0
        assert Q(sum(y*y for y in a),len(a))==v*k*(18-k)/17
    varB=sum(w*u*(v if i==j else cov) for i,w in enumerate(weights)
             for j,u in enumerate(weights))
    assert varB==v*(18*sum(w*w for w in weights)-sum(weights)**2)/17>0
    peak=sum(w*x for w,x in zip(weights,reversed(D)))
    assert peak==-sum(w*x for w,x in zip(weights,D))>0
    assert sum(x for x in D if x>0)==(24 if label=='III' else 32)
    print(label,'E(D^4)',fourth,'| Var(B18)',varB,'| max(B18)',peak)
print('PASS N167 | 3 x 262144 Teilmengen | Var(D) 64/3 | Corr -1/17')
