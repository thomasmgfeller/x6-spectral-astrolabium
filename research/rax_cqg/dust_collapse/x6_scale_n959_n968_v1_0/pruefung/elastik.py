# SPDX-License-Identifier: Apache-2.0
"""N930–N932. Rational bounds for one differential elastic port."""
import json,sys
from pathlib import Path
from fractions import Fraction as Q
from math import isqrt
from collections import Counter
sys.path.insert(0,str(Path(__file__).resolve().parent))
from abgleich import load
from vergleich import show

m,e,v,l,H=map(Q,('1e-10','1e-6','1e-5','5e-8','.01'))
G,g=1005,995
k=Q('.00001225')
K,k0=k*Q('1.005'),k*Q('.995')
def box(x,y):
    assert x<=y
    return [show(x,True),show(y)]
def sqrtup(x):
    return Q(1+isqrt(x.numerator*10**36//x.denominator),10**18)
def clock(mark=Q('.09934')):
    w,W=Q('9.94'),Q('10.001')
    A=e+H*(v+H*e)
    d=e+A/20+l
    f=(W*H+2*e+A/20-mark)/10000
    assert 0<f<20*e and w>(v+H*e)/20 and mark>2*e+A/20
    moment=Q(load('kontakt')['time']['rotor1_load_max'])+2*f
    assert moment<20*e
    def date(M):
        return (M+2*l-d-e)/W,(M+2*l+d+e)/w+l
    def delay(D):
        return (D-2*d)/W-l,(D+2*d)/w+l
    length=Q('.000045')
    a,b=delay(mark-Q('.098012'))
    a-=l
    t0,t1=delay(length)
    t,u=date(mark+length)
    assert a>=Q('.000132') and t0>0 and u+l<H
    return dict(storage=box(a,b),duration=box(t0,t1),on=box(*date(mark)),
                output=box(t,u+l),torque=show(moment),one_torque=show(f),
                stores=show((v+H*e)**2+f*f*10000)),t0,t1,u+l

def phase(t0,t1):
    lo,hi=Q(694700),Q(705300)
    assert lo**2<=4*g*g*k0/m and 4*G*G*K/m<=hi**2
    # Machin formula. Alternating sums ending in a negative term bound below.
    def atan(n,N):
        return sum(Q((-1)**i,n**(2*i+1)*(2*i+1)) for i in range(N))
    p=16*atan(5,8)-4*atan(239,5)
    P=16*atan(5,9)-4*atan(239,4)
    z=max(P-t0*lo,t1*hi-p)
    assert 0<z<1
    return z,lo,box(t0*lo,t1*hi)

def proof():
    src=load('kontakt')
    u,U=map(Q,src['active'])
    n=max(Q(src['null_max']),Q(src['cut_link_u_max']))
    q=Q(src['q_max'])
    timing,t0,t1,last=clock()
    z,w,angles=phase(t0,t1)
    # Transfer coefficient ab(1-cos)/S and off-diagonal perturbations.
    ratio=1-Q((G-g)**2,2*g*g)
    gain=ratio*(1-z*z/4)
    err=2*v+2*K*G*e*z/(m*w)
    low=gain*u-err
    high=U+err
    quiet=n+err
    assert low>Q('.009301') and high<Q('.024999') and quiet<Q('.000959')
    # Diagonal residual on B. Open branch separately.
    residual=(Q(G*G-g*g,2*g*g)+z*z/2)*U+err
    energy=m*(U**2+(2*v)**2)/4+K*e*e/2
    speed=sqrtup(4*energy/m)
    stretch=sqrtup(2*energy/k0)
    assert stretch<Q('.0001') and energy<1 and G*K*stretch<25000
    assert speed>U and Q('2.02')+speed/2<4 and e+4*H<Q('.041')
    # N923: B starts each pulse at |velocity|<=v and finishes
    # between there and the midpoint with |A|<=4.02.
    assert (Q('4.02')+v)/2<Q('2.02')
    drift=q+speed*(H-Q(src['time']['handover'][0]))
    place=2*(e+H*v)+speed*(t1+l)
    assert drift<Q('.00001') and place<Q('3.40925e-6')
    assert 2*(e+H*v)<place and 2*v<quiet
    # Decode all routes from N922. Signs follow the certified positive
    # lower bound and quiet bound, not a lookup in the dynamics.
    graph=load('graph')['cases']
    counts=Counter()
    cases={}
    modes=['C','0','-50','50','100']
    assert len(graph)==55
    for key,line in graph.items():
        assert len(line)==84
        for j,char in enumerate(line):
            if char=='-':continue
            i=int(char)
            counts[i]+=1
            result=''
            for mode,target in zip(modes,[1 if i else -1,0,-1,1,1],strict=True):
                for k1,b in zip((1,0,-1),src['per_profile'][i][mode],strict=True):
                    for k2 in (1,0,-1):
                        direction=k2*b
                        assert direction==k2*k1*target
                        result+='-0+'[direction+1]
            cases[key+'/'+str(j)]=result
    assert counts=={0:232,1:48,2:16}
    return dict(clock=timing,angles=angles,phase_error=show(z),gain_min=show(gain,True),
        residual_B_max=show(residual),qB_max=show(drift),qC_max=show(place),
        active=box(low,high),quiet_max=show(quiet),open_max=show(2*v),
        energy=show(energy),stroke=show(stretch),speed=show(speed),force=show(G*K*stretch),
        modes=modes,wires=['direct','open','crossed'],counts=dict(counts),cases=cases,
        checks=sum(map(len,cases.values())))
if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions required')
    print(json.dumps(proof(),sort_keys=True,indent=2))
