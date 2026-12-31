# SPDX-License-Identifier: Apache-2.0
"""N919. Geometry, switch-off and independent bounds along the N916 ramp.
All distances and times use rational inequalities, no transcendental library.
"""
from fractions import Fraction as Q
from pathlib import Path
from math import isqrt
import json

def decimal(n):
    return str(n//10**15)+'.'+str(n%10**15).zfill(15)

def above(x):
    assert x>=0
    return decimal(-(-x*10**15//1))

def below(x):
    assert x>=0
    return decimal(x*10**15//1)

def run():
    if not __debug__:
        raise SystemExit("Run without -O")
    eps,eta,H=Q("1e-6"),Q("1e-5"),Q(".010")
    # Bounds for physical Y velocities include the zero read-error choice.
    feed=json.loads(Path(__file__).with_name("messung.json").read_bytes())
    assert Q(feed["shift_upper"])<Q("3e-7")
    assert Q(feed["momentum_bound"])<=4*Q("1e-10")
    n,w,v=Q(".00096"),Q(".0093"),Q(".025")
    assert len(feed["profiles"])==3
    for i,group in enumerate(feed["profiles"]):
        assert set(group["modes"])=={"0","-50","50","100","C"}
        for name,test in group["modes"].items():
            assert Q(test["end"][0][1])<=Q(".00755")
            a,b=map(Q,test["read"][1])
            assert a<=b
            if name=="0":
                assert max(-a,b)<n
            elif name=="-50" or (name=="C" and i==0):
                assert -v<a and b<-w
            else:
                assert w<a and b<v
    delay=Q("5e-8")
    q0=2*(eps+eta*H)+8*Q("1e-9")+4*Q("3e-7")+v*delay
    assert q0==Q("3.40925e-6")
    # Neutral. Over each time cell the loss >= cell*398*final speed.
    T=Q(".0022")
    segments=4096
    neutral=n/(1+398*T/segments)**segments
    neutral_position=q0+n/398
    assert neutral_position<6*eps and neutral<Q(".0004")
    # Active. Integrate 1/(w-402*s) by an upper Riemann sum.
    distance=8*eps+q0
    entry=w-402*distance
    assert entry>0
    h=distance/256
    t_central=sum(h/(w-402*i*h) for i in range(1,257))
    # Lower comparison speed square along any forward ramp.
    Vmin,Vmax=Q(".0199"),Q(".0201")
    c=4*995/Vmax**2
    h=eps/16
    growth=1+c*h
    t_ramp=0
    for i in range(112):
        square=Vmin**2-(Vmin**2-entry**2)/growth**i
        speed=Q(isqrt(square*10**30//1),10**15)
        assert 0<speed and speed**2<=square
        t_ramp+=h/speed
    assert t_central+t_ramp<T
    worst=v*v/growth**48
    assert Vmin**2-worst>Q(".0198")**2 and Vmax**2+worst<Q(".0202")**2
    # Internal forces, no common-mode reset.
    L=4+v/2
    assert L==Q("4.0125")
    ready=Q(".00755")+delay+T
    # Additional O(10^-7) torque of each new follower fits original N915 hull.
    slow,fast=Q("9.94"),Q("10.001")
    r=Q(".05")
    psi=eps+H*eta+H*H*eps/2
    tol=2*eps+r*psi
    old=Q("1e-4")*(fast*H+tol-Q(".075"))
    extra=Q("1e-4")*(fast*H+tol-Q(".0978"))
    assert r*max(old,extra)<eps and slow>r*(eta+eps*H)
    assert 4*old+5*extra<Q("2e-5") and 2*old<Q("1e-5")
    earliest=(Q(".0978")-tol+Q("5e-8"))/fast
    latest=(Q(".0978")+tol+Q("1.5e-7"))/slow+delay
    first_on=(Q(".098")-tol+Q("5e-8"))/fast
    assert ready<earliest<latest<H and first_on<H
    gap_time=(Q(".0002")-2*eps-2*r*psi-Q("1e-7"))/fast-delay
    assert gap_time>0
    gap=11*eps-q0
    assert gap>0
    return dict(position_max=above(q0),neutral_position_max=above(neutral_position),
                neutral_speed_max=above(neutral),active_center_time_max=above(t_central),
                active_ramp_time_max=above(t_ramp),active_duration_max=above(t_ramp+t_central),
                ramp_exit_distance_min=below(11*eps),outside_by_at_least=below(gap),
                individual_speed_max=above(L),ready_by=above(ready),
                cutoff=[below(earliest),above(latest)],earliest_contact_bound=below(first_on),
                contact_after_cutoff_min=below(gap_time),
                torque_first_max=above(4*old+5*extra),torque_second_max=above(2*old))

if __name__=="__main__":
    print(json.dumps(run(),indent=2,sort_keys=True))
