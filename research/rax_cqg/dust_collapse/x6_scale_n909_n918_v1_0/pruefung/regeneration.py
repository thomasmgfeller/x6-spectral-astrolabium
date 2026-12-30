# SPDX-License-Identifier: Apache-2.0
"""N916. Earlier signal at L and conditional mechanical restoration on Y probes."""
from fractions import Fraction as Q
from math import factorial
import json
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from norm import read
from taylor import solve, initial, profiles, events, restrict, ev, add, limits, I, k

mu=Q('1e-6')
def sq(x):
    return x*x

def exp_lower(x):
    assert x>=0
    return sum(x**j/factorial(j) for j in range(20))

def upper(x):
    v=-(-x*10**18//1)
    return f'{v//10**18}.{v%10**18:018d}'

def lower(x):
    return upper(Q(x*10**18//1,10**18))

def chain():
    t=read('taylor')
    l=read('norm')['L']
    ytimes=[]; ltimes=[]
    for p in t['profiles']:
        assert max(map(abs,map(Q,p['tube'][40])))<340
        for m in p['modes'].values():
            ytimes.extend(map(Q,m['rotors'][0]['window']))
            ltimes.extend(map(Q,m['rotors'][1]['window']))
    assert max(map(abs,map(Q,t['reference'][58])))<248
    a=min(ltimes)-max(ytimes)
    b=max(ltimes)-min(ytimes)
    assert 0<a<b
    early=Q(l['taylor']['signal_min'])-(340+248)*b
    assert early>Q(l['threshold'][1])
    # Two opposite initial faults in the first converter at constant Z.
    result=[]
    for s in (-1,1):
        A,_,_=solve(profiles[0],0,initial(s))
        B,_,_=solve(profiles[0],0,initial(-s))
        row={}
        for j,r,tag in [(18,23,'Y'),(21,26,'L')]:
            win,_=events(A,r)
            parts=[ev(add(A[i][j],B[i][j],-1),x) for i,x in restrict(*win)]
            raw=k.I(min(x.a for x in parts),max(x.b for x in parts))
            bounds=read('norm')[tag]['threshold']
            assert raw.mag()<I(bounds[0]).a and (raw*(s if tag=='L' else -s)).a>0
            row[tag]=limits(raw,13)
        result.append(row)
    return dict(time_gap=[lower(a),upper(b)],signed_L_at_Y_min=lower(early),neutral_examples=result)


def relay():
    # Conservative envelope of Y speeds after the later pulse, without a read.
    m=Q('1e-10')
    x=read('messung')
    assert Q(x['momentum_bound'])==4*m
    assert Q(x["shift_upper"])<Q("3e-7")
    n,u,v=Q('.00096'),Q('.0093'),Q('.025')
    for j,p in enumerate(x['profiles']):
        for name,z in p['modes'].items():
            assert Q(z['end'][0][1])<=Q('.00755')
            a,b=map(Q,z['read'][1])
            if name=='0':
                assert max(-a,b)<n
            elif name=='-50' or (name=='C' and j==0):
                assert -v<a<=b<-u
            else:
                assert u<a<=b<v
    # Ideal arming within 5e-8 of last probe release.
    pos=2*(mu+Q('.010')*Q('1e-5'))+8*Q('1e-9')+4*Q('3e-7')+v*Q('5e-8')
    assert pos< Q('3.41e-6')
    dmin,dmax=6*mu-pos,8*mu+pos
    lam,lam_hi=Q(398),Q(402)
    F,G=Q(995),Q(1005)
    low,high=Q('.0199'),Q('.0201')
    hmin,hmax=3*mu,7*mu
    assert n/lam<dmin
    travel=Q('.00172')
    assert u/lam_hi*(1-1/exp_lower(lam_hi*travel))>dmax
    assert u-lam_hi*dmax>0
    mid=Q('.018')
    ramp=mid/(2*F*(1-sq(mid/low)))+hmax/mid
    end=Q('.0022')
    assert travel+ramp<end and Q('.00755')+Q('5e-8')+end<Q('.01')
    # Squared-speed deviation at the end of a ramp.
    error=v*v/exp_lower(4*F*hmin/sq(high))
    assert sq(Q('.0198'))<sq(low)-error and sq(high)+error<sq(Q('.0202'))
    neutral=n/exp_lower(lam*end)
    assert neutral<Q('.0004')
    assert m*(G+G*sq(v/low))<Q('3e-7') and m*lam_hi*v/2<Q('3e-7')
    heat=m*(sq(v)/4+G*hmax)
    assert heat<Q('8e-13')
    assert m*v<Q('1e-5')
    # Out-of-box fault. Nominal ramp starts at 7 microunits. Start one
    # microunit past the face at rest. Four microunits of stroke remain.
    assert sq(Q('.02'))*(1-1/exp_lower(4*F*4*mu/sq(high)))>sq(Q('.0198'))
    return dict(position_upper=upper(pos),neutral_excursion_upper=upper(n/lam),
        face_distance_min=lower(dmin),face_distance_max=upper(dmax),
        central_time_max=upper(travel),ramp_time_max=upper(ramp),
        elapsed_required=upper(end),neutral_speed_max=upper(neutral),
        active_speed=['0.0198','0.0202'],heat_upper=upper(heat),
        startup_fault='outside box, false positive',momentum_difference_max=upper(m*v))

if __name__=='__main__':
    if not __debug__: raise RuntimeError('Run without -O')
    print(json.dumps(dict(chain=chain(),relay=relay()),sort_keys=True,indent=2))
