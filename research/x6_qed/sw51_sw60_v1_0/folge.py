"""SW56-58. Deterministic stress vectors, family bound and data path budget."""
from collections import Counter
from itertools import product
import json
import math
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parent))
import duo as d


def robustness():
    counts=Counter()
    widths=[]
    sizes=[]
    for profile in product(*([(.225,.275)]*5+[(-.5,.5)]*2+
                             [(-.02,.02),(-.005,.005)]+[(-.05,.05)]*2)):
        levels=profile[:5]
        errors=profile[5:7]
        dt,dv=profile[7:9]
        be=profile[9:]
        # Exercise three phases across the full set of extremal combinations.
        for offset in (4.75,5.0,5.225):
            for attack in (False,True):
                args=[offset]
                if attack:
                    args.append(offset+3.2)
                raw=d.acquire(1,d.old.lines(1,[],args),levels,errors,dt,dv,be)
                if attack:
                    counts['pair_'+d.old.block(d.seal,raw)]+=1
                else:
                    d.seal(raw)
                    widths.append(raw[5][0][0][1]-raw[5][0][0][0])
                    sizes.append(d.runs(raw[4][0])[0][1])
                    counts['accepted']+=1
    assert counts['accepted']==6144 and sum(counts.values())==12288
    scan={}
    for line in ('START','data'):
        outcomes=Counter()
        for i in range(400):
            at=i/40
            src=d.old.lines(1,[],[at]) if line=='START' else d.old.lines(1,[(30+at,0)])
            raw=d.acquire(1,src)
            try:
                d.seal(raw)
            except ValueError as e:
                outcomes[str(e)]+=1
            else:
                t=next(d.above([at],.25))[0]
                assert 2<=t<8 if line=='START' else 0<=t<10
                outcomes['accepted']+=1
        scan[line]=outcomes
    return dict(corners=counts,phase_step_ps=25,phase_scan=scan,
                widths_100ps=[min(widths),max(widths)],codes=[min(sizes),max(sizes)])


def statistics():
    trials,margin=d.old.statistik.N,d.old.statistik.MARGIN
    alpha=6*math.exp(-2*margin**2/trials)
    assert trials==6000 and margin==144 and alpha<.01
    return dict(n=trials,margin=margin,union_upper=round(alpha,10),
                model_false_release_upper=0,physical_rate=None)


def wire(edge):
    r,f=edge
    d.demand(0<=r<f<28800200 and 25<=f-r<=35,'range')
    return ((r<<25)|f).to_bytes(7,'big')


def unpack(row):
    d.demand(len(row)==7 and row[0]<4,'format')
    x=int.from_bytes(row,'big')
    edge=x>>25,x%2**25
    d.demand(wire(edge)==row,'pair')
    return edge


def capacity():
    # A 4-sample word in 3 bytes, B 2x25-bit time fields in 7 bytes.
    ticks=36000*80
    a=5*(ticks*2+120)*6//8
    b=5*d.CAP*7
    h,w=[5*math.ceil((ticks+40)/dt)*3 for dt in (8,9)]
    for pair in ((0,25),(44,74),(28800164,28800199)):
        assert unpack(wire(pair))==pair
    for bad in (b'',bytes(7),bytes([4])+bytes(6)):
        d.old.block(unpack,bad)
    for codes in ((0,1,40,63),(63,63,63,63)):
        v=sum(c<<(18-6*i) for i,c in enumerate(codes))
        packet=v.to_bytes(3,'big')
        assert tuple((int.from_bytes(packet,'big')>>j)&63 for j in (18,12,6,0))==codes
    return dict(A_bytes=a,B_bytes=b,H_bytes=h,W_bytes=w,subtotal_bytes=a+b+h+w,
                A_Gbit_s=60,B_min_pair_spacing_ps=2780+500,
                B_Gbit_s_upper=round(5*56/3.28,5),
                example_hex=wire((44,74)).hex())


if __name__=='__main__':
    print(json.dumps(dict(SW56=robustness(),SW57=statistics(),SW58=capacity()),
                     sort_keys=True,indent=2))
