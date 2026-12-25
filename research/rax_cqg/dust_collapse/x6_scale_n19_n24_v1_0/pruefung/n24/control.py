# SPDX-License-Identifier: Apache-2.0
"""Separate early and late calls. No late queries in early mode."""
import random, sys, json
from pathlib import Path
from decimal import Decimal as D, getcontext
getcontext().prec=85

def make(seed,mode):
    rng=random.Random(int(seed,16))
    cases=[200000000000+50000000000*j+rng.randrange(50000000000) for j in range(32)]+[0]
    rng.shuffle(cases)
    rows=[]
    assert mode in ('early','late')
    for i,v in enumerate(cases):
        key='B%02d'%i
        m=D(v)/10**12
        def radius(t):
            y=D(1000).sqrt()-D('1.5')*t*(2*m).sqrt()
            assert y>0
            return y**(D(2)/3)
        if mode=='early':
            for digits in (9,5):
                rows.append([key,digits]+[round(radius(D(j)/8)*10**digits) for j in range(4)])
        else:
            for t in (1,3,6):
                r=radius(t)
                rows.append([key,v,t,round(r*10**14),round(m/r**2*10**14)])
    return rows
if __name__=='__main__':
    print(json.dumps(make(Path(sys.argv[2]).read_text().strip(),sys.argv[1])))
