# SPDX-License-Identifier: Apache-2.0
"""Independent count on labelled matrices, no canonicalisation, plus local checks."""
from collections import defaultdict
from fractions import Fraction as F
import json
from pathlib import Path

def data(name):
    return json.loads(Path(name+'.json').read_bytes())

def paths():
    # Entries in the top left square determine the five remaining entries.
    # Pack a,b,c,d into four base-64 digits, least significant first.
    # The six increments correspond to ABC, ACB, BAC, BCA, CAB, CBA.
    steps=(1+64**3,1,64+64**2,64,64**2,64**3)
    layer={0:(1,1)}
    total=0
    for m,row in enumerate(data('partner')['iid']['layers']):
        total+=len(layer)
        blocked=0
        clean=0
        count=0
        nxt=defaultdict(lambda:[0,0])
        for key,(n,k) in layer.items():
            a,b,c,d=key&63,(key>>6)&63,(key>>12)&63,key>>18
            l,r=m-a-c,m-b-d
            t,u=m-a-b,m-c-d
            if m<37 and ((a==c and b==d) or (a==l and b==r) or (c==l and d==r)
                       or (a==b and c==d) or (a==t and c==u) or (b==t and d==u)):
                blocked+=n
                if m:
                    k=0
            clean+=k
            count+=n
            if m<37:
                for step in steps:
                    entry=nxt[key+step]
                    entry[0]+=n
                    entry[1]+=k
        assert (m,str(count),str(clean),str(blocked))==tuple(row[f] for f in
                   ('m','histories','no_return_to_block','at_block'))
        assert count==6**m
        layer=nxt
    assert total==2258074 and m==37
    assert F(data('partner')['iid']['revisit'])==1-F(clean,count)
    print('PASS 2 258 074 labelled matrices, 38 weighted layers')

def checks():
    # Recompute the force-dependent transfer by endpoint differences,
    # using the rounded input in N675. Check independent response masks.
    w=data('wirkung')
    a=data('sensor')
    assert a['BB']['errors_plain']==180
    l=F(280576,531)
    m=sum(map(F,w['mass']))/2
    f=list(map(F,['145.809180839','-585.346766466','267.883604696','-1522.667087222']))
    du=sum(n*((x+F(y))**2-x*x) for (n,y),x in zip(a['ramp']['changes'],f))/2000000
    assert abs(1-du-m*m/4+l*l/256-F(a['channel'][1]['T_recipient']))<F(1,10**8)
    assert abs(F(a['channel'][0]['T_recipient'])-F(a['channel'][2]['T_recipient']))==0
    t=w['trials']
    assert [q['minimum'] for q in t]==['all','all','ABC','CBA','ABC','CBA']
    D=sum(map(F,w['time']))/2-F(9,5)
    for row in t[2:]:
        h=row['h']
        u=F(row['delta_r'])**2
        d=-1024/l**2*u*(32*D*D-h*m-h*u*F(15,8))
        actual=sum(map(F,row['added_difference_from_CBA']['ABC']))/2
        assert abs(d-actual)<F('1e-17')
    # Available masks (including stop) differentiated by remaining rounds.
    assert data('folge')['memory']['all']==[1+19*i for i in range(1,38)]
    assert data('folge')['serial']['pending']==37*(9+9*4+9)
    assert data('folge')['physical_loop']=='NOT_RUN'
    print('PASS sensor, sign reversal, memory and decision')
if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Run without -O')
    checks()
    paths()
