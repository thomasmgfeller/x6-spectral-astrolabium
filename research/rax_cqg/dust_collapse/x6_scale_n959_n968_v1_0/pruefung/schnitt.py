# SPDX-License-Identifier: Apache-2.0
"""N932 cross-check both time envelopes, branches and all 13320 labels."""
from fractions import Fraction as Q
from itertools import product
from collections import Counter
from pathlib import Path
import json

def read(name):
    return json.loads(Path(__file__).with_name(name+'.json').read_bytes())

def overlap(p,q):
    assert max(Q(p[0]),Q(q[0]))<=min(Q(p[1]),Q(q[1]))

def run():
    a,b=read('elastik'),read('reihe')
    for i,j in [('on','on'),('duration','pulse'),('storage','storage'),('output','release_C')]:
        overlap(a['clock'][i],b['timing'][j])
    assert b['cases']['routes']==read('graph')['cases']
    counts=Counter()
    for key,line in b['cases']['routes'].items():
        for index,code in enumerate(line):
            if code=='-':continue
            row=''
            for d in (1 if code!='0' else -1,0,-1,1,1):
                for l,r in product((1,0,-1),repeat=2):
                    lo,hi=map(Q,b['mechanics']['branches'][f'{d},{l},{r}'])
                    sign=1 if lo>0 else -1 if hi<0 else 0
                    if sign:
                        overlap(sorted([sign*lo,sign*hi]),a['active'])
                    else:
                        x=Q(a['quiet_max'] if r else a['open_max'])
                        overlap((-x,x),(lo,hi))
                    row+='-0+'[sign+1]
                    counts[str(sign)]+=1
            assert row==a['cases'][key+'/'+str(index)]
    assert counts==b['cases']['outcomes'] and sum(counts.values())==a['checks']==13320
    assert len(a['cases'])==296
    return dict(overlapping_time_boxes=4,matched_cases=296,outcomes=dict(counts),checks=a['checks'])
if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions required')
    print(json.dumps(run(),indent=2,sort_keys=True))
