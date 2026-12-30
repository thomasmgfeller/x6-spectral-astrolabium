# SPDX-License-Identifier: Apache-2.0
"""N920–922. Exact pulse solution with rational outer envelopes."""
from fractions import Fraction as Q
from math import factorial
from pathlib import Path
from collections import Counter
from itertools import combinations
import json,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from motor import tables, extra
from norm import read
from regeneration import upper,lower

e=Q('1e-6')
v=10*e
m=Q('1e-10')
H=Q('.01')
lag=Q('5e-8')
w0,w1=Q('9.94'),Q('10.001')
r=Q('.05')
k=Q('1e-4')
g0,g1=Q('.002'),Q('.003')
cut,on,off=map(Q,('.0978','.098','.098012'))
qmax=Q('3.40925e-6')
def interval(a,b):
    assert a<=b
    return [lower(a),upper(b)]

def marks():
    # Bootstrap the five followers under the existing torque budget.
    vel=v+H*e
    angle=e+H*vel
    F=k*(H*w1+2*e+r*angle-cut)
    assert r*F<e and w0-r*vel>0 and cut-2*e-r*angle>0
    torque=4*Q('2.502e-6')+5*F
    assert torque<20*e
    ds=Q('5e-8')
    dev=e+r*angle+ds
    def event(mark):
        return ((mark+2*ds-dev-e)/w1,(mark+2*ds+dev+e)/w0+lag)
    def delay(d):
        return ((d-2*dev)/w1-lag,(d+2*dev)/w0+lag)
    shift=delay(0)[1]
    duration=delay(off-on)
    assert shift<Q('3e-7') and duration[0]>shift and delay(on-cut)[0]>0
    ready=Q('.00755')+lag+Q('.0022')
    assert ready<event(cut)[0] and event(off)[1]+lag<H
    info=dict(force_max=upper(F),rotor1_load_max=upper(torque),
              follower_speed_max=upper(vel),follower_angle_max=upper(angle),
              five_stores_max=upper(5*(vel**2+F**2/k)/2),
              ready_by=upper(ready),cut=interval(*event(cut)),on=interval(*event(on)),
              off=interval(*event(off)),handover=interval(event(off)[0],event(off)[1]+lag),
              cut_to_on=interval(*delay(on-cut)),duration=interval(*duration),skew=upper(shift))
    return info,duration,shift

def relay():
    timing,(t0,t1),skew=marks()
    # Q introduces no branch in the dynamics. The retained potential is flat.
    amax=Q('4.02')
    assert Q(4)+Q('.025')/2<amax
    c=amax+v
    rate=2*g0/m
    # positive partial sum lower bounds exp(rate*t0)
    exp_tail=1/sum((rate*t0)**i/factorial(i) for i in range(60))
    assert exp_tail<Q('1e-14')
    # For either wiring the selected A difference has magnitude at most 0.0202.
    du=v+c*exp_tail
    lo=Q('.0198')/2-du
    hi=Q('.0202')/2+du
    null=Q('.0004')/2+du
    q=2*e+2*H*v+(Q('.0202')+2*v)*(t1+skew+lag)/2+c*(skew+2/rate)/2+c*(skew+lag)*exp_tail
    assert q<qmax and lo>Q('.0093')+e and hi<Q('.025')-e and null<Q('.00096')-e
    assert 2*v<null and 2*e+2*H*v<q
    heat=m*c*c/4
    assert e+heat<1 and g1*c<25000
    out=dict(time=timing,tail_max=upper(exp_tail),active=interval(lo,hi),null_max=upper(null),
             q_max=upper(q),q_margin=lower(qmax-q),cut_link_q_max=upper(2*e+2*H*v),
             cut_link_u_max=upper(2*v),source_residual_speed=upper(du),
             heat_per_link=upper(heat),impulse_per_link=upper(m*c/2),
             peak_force=upper(g1*c),speed_margin=lower(min(lo-Q('.0093'),Q('.025')-hi,Q('.00096')-null)))
    # Verify prior certificates and bind every case to the common bounds.
    data=read('messung')
    assert Q(data['spring_upper'])<=Q('2.502e-6')
    assert Q(data['shift_upper'])<Q('3e-7')
    assert max(map(Q,[data['graph']['peak_plus_contact']]))<25000
    assert min(map(Q,data['margins']))>e
    assert read('regeneration')['relay']['active_speed']==['0.0198','0.0202']
    assert Q(read('regeneration')['relay']['neutral_speed_max'])<Q('.0004')
    counts=Counter()
    rows={}
    codes={}
    modes=['0','-50','50','100','C']
    def decisions(s):
        return [s,0,-s]
    for i,p in enumerate(data['profiles']):
        assert set(p['modes'])==set(modes)
        for mode in modes:
            val=p['modes'][mode]
            a,b=map(Q,val['read'][1])
            assert Q(val['end'][0][1])<=Q('.00755')
            if max(abs(a),abs(b))<Q('.00096'):s=0
            elif Q('.0093')<a<=b<Q('.025'):s=1
            elif -Q('.025')<a<=b<-Q('.0093'):s=-1
            else:raise AssertionError('Outside N916')
            codes[i,mode]=decisions(s)
    ms=sorted(set(tables()))
    assert len(ms)==55
    for matrix in ms:
        line=[]
        for idx in combinations(range(9),3):
            edges=[matrix[i] for i in idx]
            hist=Counter(j for z in edges for j in z)
            if any(hist[j] for j in extra):
                line.append('.')
                continue
            ns=sorted(hist.values())+[0,0]
            i,=[n for n,p in enumerate(data['profiles']) if p['ns']==ns]
            yes=len(set.intersection(*map(set,edges)))
            for mode,s in zip(modes,[0,-1,1,1,1 if yes else -1]):
                assert codes[i,mode]==[s,0,-s]
            counts[yes]+=1
            line.append('+' if codes[i,'C'][0]==1 else '-')
        key=''.join(str(matrix.count((a,b))) for a in range(3) for b in range(3,6))
        rows[key]=''.join(line)
    assert counts=={0:232,1:48,2:16} and len(rows)==55
    out.update(counts=dict(counts),cases=rows,per_profile=[{d:codes[i,d] for d in modes} for i in range(3)],
               order=['direct','disconnected','crossed'],checks=sum(counts.values())*len(modes)*3)
    return out
if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions required')
    print(json.dumps(relay(),indent=2,sort_keys=True))
