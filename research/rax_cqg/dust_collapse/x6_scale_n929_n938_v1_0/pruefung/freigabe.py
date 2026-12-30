# SPDX-License-Identifier: Apache-2.0
"""N934. After gate. Radial cam and ideal directional rolling contact."""
from fractions import Fraction as Q
from pathlib import Path
import json,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from elastik import phase,box,show,load,m,K,k0,G,g,e,l,H,v

def run():
    ref=load('vorstufe')
    for profile in ref['profiles']:
        for i in [15,18,22]:
            assert all(abs(Q(x))<1 for x in profile['tube'][i])
    # With current rotor budget: drive = 160*(p_w-c)*(p_y-c).
    cap=20*e
    base=Q(load('elastik')['clock']['torque'])
    raw=640
    assert raw+cap<641
    slow,fast=Q('9.94'),Q('10.001')
    width_min,width_max=Q('1.9e-6'),Q('2.1e-6')
    dmax=Q('.000101')
    mass=Q('1e-19')
    xp=dmax*Q(3,2)/width_min
    xpp=6*dmax/width_min**2
    acc=xpp*fast**2+xp*641
    force=mass*acc
    reflected=xp*force
    brake_min,brake_max=Q('2.98e-7'),Q('3.02e-7')
    assert reflected<brake_min
    worst=base+reflected+brake_max
    assert worst<cap
    heat=brake_max*H*fast
    store=mass*(xp*fast)**2/2
    assert e+heat<1 and store<1 and force<25000
    assert (1+xp)*force<25000
    # Independent manufacturing errors of both centre angles.
    shift=Q('1.106e-6')
    trail=Q('5.001e-7')
    assert shift>e+l+(e+H*(v+H*e))/20 and trail>=fast*l
    A,B=Q('.099340'),Q('.099385')
    start_angle=A+2*l-shift-width_max/2
    end_angle=B+2*l+shift+trail+width_max/2
    first=(start_angle-e)/fast
    last=(end_angle+e)/slow+l
    wait=(A-Q('.098012')-2*shift-width_max/2)/fast-2*l
    assert wait>Q('.000132') and last<H
    assert first>Q('.009932')
    small=B-A-2*shift-trail
    large=B-A+2*shift+trail
    assert small>width_max
    t0=Q('.99')*small/fast
    t1=Q('1.01')*large/slow
    z,w,angles=phase(t0,t1)
    gain=(1-Q((G-g)**2,2*g*g))*(1-z*z/4)
    error=2*v+2*K*G*e*z/(m*w)
    src=load('kontakt')
    low=Q(src['active'][0])*gain-error
    high=Q(src['active'][1])+error
    null=max(Q(src['null_max']),Q(src['cut_link_u_max']))+error
    assert low>Q('.009301') and high<Q('.024999') and null<Q('.000959')
    old=load('elastik')
    speed,stroke=Q(old['speed']),Q(old['stroke'])
    body=G*K*stroke*Q('1.01')
    traction=K*stroke
    assert body<Q('3e-7') and traction<Q('1e-9')
    drift=2*(e+v*H)+speed*(H-first)
    assert drift<Q('3.40925e-6')
    assert Q(old['qB_max'])<Q('.00001') and stroke<Q('.0001')
    # Misalignment: one admissible geometric offset in an alternative
    # unseated design suffices for a non-zero premature force at rest.
    premature=g*k0*e*(e/Q('.0001'))
    assert premature>0
    return dict(radial_force_max=show(force),reflected_torque_max=show(reflected),
        rotor_load_max=show(worst),slider_energy_max=show(store),brake_heat_max=show(heat),
        physical_window=box(first,last),storage_min=show(wait,True),
        effective_duration=box(t0,t1),phase=angles,active=box(low,high),
        neutral_max=show(null),C_position_max=show(drift),
        body_force_max=show(body),traction_max=show(traction),
        unseated_witness_force_min=show(premature,True),
        ideal_directional_rolling=True,exact_seat_required=True)
if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions required')
    print(json.dumps(run(),sort_keys=True,indent=2))
