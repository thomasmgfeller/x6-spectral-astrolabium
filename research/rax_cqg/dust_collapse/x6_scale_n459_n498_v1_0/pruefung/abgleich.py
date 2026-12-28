# SPDX-License-Identifier: Apache-2.0
"""Independent floating-point count from set unions, no exchange reduction."""
import json, math, sys
from collections import Counter
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from kern import Order, D
s=Order()
s.stem(6)
t=[(a.a+a.b)/(2*D) for a in s.t]
M=sorted(set(range(99)).difference(*s.past))
incoming=[s.past[j]|{j} for j in M]
future=[{j for j,a in enumerate(s.past) if i in a} for i in range(99)]
groups=Counter()
for mask in range(65536):
    ids=[i for i in range(16) if mask>>i&1]
    P=set().union(*(incoming[i] for i in ids))
    hits=[(v,len(future[v]&P)) for v in P]
    terms=[(i,(1,-9,16,-8)[k]) for i,k in hits if k<4]
    tags=[s.names[M[i]] for i in ids]
    groups[max([t[M[i]] for i in ids],default=0),sum(a for i,a in terms),
           math.fsum(a*t[i] for i,a in terms),math.fsum(a*t[i]**2 for i,a in terms),
           tags.count('g0'),tags.count('p'),tags.count('r'),
           sum(i in s.targets for i,a in terms)]+=1
freq=Counter()
valid=Counter()
front=max(t)
for (l,c,b,a,g,p,r,h),k in groups.items():
    for (L,C,B,A,G,P,R,H),K in groups.items():
        if not (l or L): continue
        if c+C==0:
            assert abs(b+B)>1e-8
            freq['linear']+=k*K
            continue
        x=(b+B)/(c+C)
        if x<=max(l,L):
            freq['early']+=k*K
            continue
        mass=68.5+a+A-2*x*(b+B)+x*x*(c+C)
        if mass<=0: freq['negative']+=k*K
        elif mass>=280576/531: freq['heavy']+=k*K
        else:
            freq['pass']+=k*K
            valid[g+G,p+P,r+R,h+H,int(x>front),int(l>0 and L>0)]+=k*K
ref=json.loads(Path(__file__).with_name('wachstum.json').read_text())
assert dict(freq)==ref['counts']
assert [[*k,v] for k,v in sorted(valid.items())]==ref['table']
print('PASS all',sum(freq.values()),'maximal subsets,',len(valid),'accepted bins')
