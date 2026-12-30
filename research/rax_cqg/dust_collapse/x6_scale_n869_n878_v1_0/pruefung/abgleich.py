# SPDX-License-Identifier: Apache-2.0
"""Compare the two enclosures, the reference budget and all 4,620 masks."""
from fractions import Fraction as Q
from itertools import combinations
from collections import Counter
from pathlib import Path
import json


def check(a,b,c):
    assert len(a['matrices'])==b['matrices']==55
    assert a['transported']==b['transported']==332640 and b['total']==4620
    assert a['excluded']==b['inapplicable']==4324
    assert a['counts']==b['cases']=={'0':232,'1':48,'2':16}
    assert b['signature_count']==16 and b['bound_unit']=='1e-10'
    assert Q(c['total_error_limit'])<=Q('2e-7')
    for key in ("U_coefficients","W_coefficients"):
        assert b["reference"][key]==c[key]
    assert Q(b["reference"]["err_upper"]) < Q("1e-11")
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
    assert len(a['profiles'])==3
    for i,p in enumerate(a['profiles']):
        q=b['profiles'][str(i)]
        for mode in ('C','0','-50','50','100'):
            w=p[mode]['window']
            assert Q(w[2][0])>0
            lb,ub=map(Q,w[4])
            v=q if mode=='C' else q['prescribed'][mode]
            l,r=(Q(j,10**10) for j in v['signal'])
            assert max(l,lb)<=min(r,ub)
            if mode=='0':
                assert l==r==lb==ub==0
                continue
            yes=i>0 if mode=='C' else int(mode)>0
            assert max(ub,r)<-Q('4e-7') if yes else min(lb,l)>Q('4e-7')
        x,y=map(Q,p['C']['window'][1])
        l,r=(Q(j,10**10) for j in q['dZ'])
        assert max(l,x)<=min(r,y)
        assert min(l,x)>Q('0.0005') if i else max(r,y)<-Q('0.0005')
        assert abs(Q(a['peak'][1])-Q(q['peak_upper'],10**10))<Q('1e-6')


if __name__=='__main__':
    if not __debug__: raise SystemExit('Run without -O')
    check(*(json.loads(Path(__file__).with_name(name+'.json').read_bytes())
            for name in ('schieber','gegen','referenz')))
    print('N872 PASS')
