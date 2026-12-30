# SPDX-License-Identifier: Apache-2.0
"""N927. Loaded reference heat and finite transfer."""
import json,sys
from fractions import Fraction as Q
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from vorstufe import solve,dt,span,ev,D,H
from abgleich import load

def fmt(x,up=True):
    a=x*10**22
    n=-(-a.numerator//a.denominator) if up else a.numerator//a.denominator
    return '0.'+str(n).zfill(22)
def run():
    rows,_=solve()
    lo=hi=0
    for row in rows:
        for i,j in ((11,18),(14,21),(33,40),(36,43)):
            v=ev(row[i],span)-ev(row[j],span)
            lo+=dt*Q(max(0,v.a,-v.b),D)**2
            hi+=dt*Q(v.mag(),D)**2
    assert 0<lo<hi<1
    a=load('kontakt')
    m=Q('1e-10')
    lower=m*(Q('.0198')-Q('.00002'))**2*(1-Q(a['tail_max'])**2)/8
    upper=2*Q(a['heat_per_link'])
    assert 0<lower<upper
    old=load('messung')
    r=Q(load('regeneration')['relay']['heat_upper'])
    new=Q(old['max_six_heat'])+r+upper
    t=a['time']
    tor=5*Q(t['force_max'])
    work=H*Q('10.001')*tor
    assert 0<new<Q('6e-9') and work<Q('2e-7')
    return dict(reference_heat=[fmt(lo,False),fmt(hi)],active_transfer_heat_min=fmt(lower,False),
      transfer_heat_max=fmt(upper),all_probes_A_and_B_heat_max=fmt(new),
      new_housing_angular_impulse_max=fmt(H*Q('.95')*tor),new_rotor_work_max=fmt(work),
      new_follower_energy_max=t['five_stores_max'],max_one_link_impulse=a['impulse_per_link'],
      receiver_momentum_difference_max=fmt(m*Q(a['active'][1])))
if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions required')
    print(json.dumps(run(),sort_keys=True,indent=2))
