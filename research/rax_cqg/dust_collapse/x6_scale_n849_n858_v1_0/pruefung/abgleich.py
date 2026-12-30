# SPDX-License-Identifier: Apache-2.0
"""Compare full interval claims and reconstruct the audit strings from the slot order."""
from fractions import Fraction as Q
from itertools import combinations
from collections import Counter
from pathlib import Path
import json


def check(a,b):
    assert len(a['matrices'])==b['matrices']==55
    assert a['transported']==b['transported']==332640 and b['total']==4620
    assert a['excluded']==b['inapplicable']==4324
    assert a['counts']==b['cases']=={'0':232,'1':48,'2':16}
    assert b['signature_count']==16 and b['bound_unit']=='1e-10'
    kinds=Counter()
    for key,row in a['matrices'].items():
        edges=[(j//3,j%3) for j,n in enumerate(key) for _ in range(int(n))]
        assert len(edges)==9
        for e,mark in zip(combinations(edges,3),row,strict=True):
            sides=list(map(set,zip(*e)))
            expected='-' if any(2 in s for s in sides) else str(sum(len(s)==1 for s in sides))
            assert mark==expected
        kinds[''.join(sorted(set(row)-{'-'}))]+=1
    assert kinds==b['matrix_types']
    for p in a['profiles']:
        s=str(p['profile'].count(3))
        q=b['profiles'][s]
        lo,hi=map(Q,p['initial_w'])
        assert lo<=Q(q['wZ0'])<=hi
        l,r=(Q(i,10**10) for i in q['d'])
        x,y=map(Q,p['window'])
        assert l<=x<=y<=r
        assert (r<-Q(1,2000) if s=='0' else l>Q(1,2000))
        assert len(p['steps'])==10
        for j,step in enumerate(p['steps'],1):
            assert step['end_milli_lambda']==j
            if j>5:
                u,v=map(Q,step['delta'])
                assert x<=u<=v<=y
        assert abs(Q(a['peak'][1])-Q(q['peak_upper'],10**10))<Q(1,10**6)
    assert sorted(p['profile'].count(3) for p in a['profiles'])==[0,1,2]


if __name__=='__main__':
    if not __debug__: raise SystemExit('Run without -O')
    check(*(json.loads(Path(__file__).with_name(name+'.json').read_bytes())
            for name in ('zeit','gegen')))
    print('N852 PASS')
