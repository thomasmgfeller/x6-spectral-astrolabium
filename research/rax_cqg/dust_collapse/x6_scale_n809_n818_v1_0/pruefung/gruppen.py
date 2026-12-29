# SPDX-License-Identifier: Apache-2.0
from collections import Counter
from itertools import product
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import kern as k
o = k.Order()
o.stem(6)
o.stem(6)
roles = list(range(59)) + list(range(59,62))*6 + list(range(62,69))*3 + [69]
g = roles + [70+x for x in roles] + [140]*9
assert len(g)==207
seen = set()
cases = 0
for a,b,c,d in product(range(4),repeat=4):
    m = (a,b,3-a-b,c,d,3-c-d,3-a-c,3-b-d,a+b+c+d-3)
    if min(m)<0:
        continue
    p = o.past.copy()
    for e,n in enumerate(m):
        i,j = o.pins[0][1+e//3],o.pins[1][1+e%3]
        p.extend([p[i]|p[j]|{i,j}]*n)
    assert len(p)==207
    inc,out = [Counter() for _ in g],[Counter() for _ in g]
    for j,v in enumerate(p):
        for i in v:
            l = sum(i in p[u] for u in v)
            if l<4:
                inc[j][g[i],l]+=1
                out[i][g[j],l]+=1
    profiles = {}
    for h,x,y in zip(g,inc,out):
        q = (tuple(sorted(x.items())),tuple(sorted(y.items())))
        assert profiles.setdefault(h,q)==q
    seen.add(tuple(sorted(profiles.items())))
    cases += 1
assert (cases,len(profiles),len(seen))==(55,141,1)
print(cases,len(profiles),len(seen))
