# SPDX-License-Identifier: Apache-2.0
"""All labelled witnesses at zero perturbation. Read rational boxes from the independent check."""
import json, sys
from itertools import product, combinations
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from bilanz import Pair, D, L, Q, iv
from kern import I
roots=json.loads(Path(__file__).with_name('gegenprobe.json').read_bytes())['roots']
def interval(bounds):
    a,b=map(Q,bounds)
    return I(iv(a).a,iv(b).b)
out=[]
pins=Pair(0,0).pins
allr=set(pins[0][1:]+pins[1][1:])
for a,b in product(pins[0][1:],pins[1][1:]):
    for j in (3,4):
        point=roots[f'2,{j},0']
        for extra in combinations(sorted(allr-{a,b}),j):
            g=Pair(0,0)
            before=g.R.copy()
            X=g.add('X',interval(point['x']),[a,b])
            Y=g.add('Y',interval(point['y']),[X,*extra])
            g.check()
            assert g.peak()[1].mag()<25000*D
            for i,key in ((X,'mX'),(Y,'mY')):
                assert g.R[i].zero() and g.R[i].mag()<D//10**10
                assert (g.w[i]*L-interval(point[key])).zero()
            changed=[i for i,u in enumerate(before) if not (u-g.R[i]).zero()]
            assert len(changed)==6*(2+j)
            assert all(g.R[i] is before[i] for i in g.targets+g.held)
            assert all(g.R[p[0]].b<0 for p in pins)
            out.append([a,b,extra,changed,g.peak()[1].dec(8)])
assert len(out)==45
print(json.dumps(out))
