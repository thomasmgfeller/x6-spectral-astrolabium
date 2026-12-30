# SPDX-License-Identifier: Apache-2.0
"""N937. Bound internal energy fractions and prove retained information."""
import json,sys
from pathlib import Path
from fractions import Fraction as Q
sys.path.insert(0,str(Path(__file__).resolve().parent))
from abgleich import load
from reihe import dec

def run():
    port=load('elastik')
    old=load('speicher')
    m,e,v=map(Q,('1e-10','1e-6','1e-5'))
    k=Q('.00001225')*Q('1.005')
    low,high=map(Q,load('kontakt')['active'])
    phase=Q(port['phase_error'])
    speed=Q(port['speed'])
    residual=Q(port['residual_B_max'])
    end=e+1005*(high+2*v)*phase/694700
    held=k*end**2/2
    input_min=m*low**2/4
    retained=held+m*residual**2/4
    fraction=1-retained/input_min
    separation=2*e*(1-phase**2/2)
    assert 0<retained<input_min and fraction>Q('.93')
    assert separation>Q('1.94e-6')
    F=Q(port['clock']['one_torque'])
    impulse=2*F*Q('.01')
    force=Q(port['force'])
    assert Q(old['reference_heat'][0])>0
    assert force*Q(port['clock']['duration'][1])<Q('1.3e-12')
    return dict(held_stroke_max=dec(end),held_energy_max=dec(held),
        active_input_min=dec(input_min,True),active_remaining_max=dec(retained),
        active_C_internal_fraction_min=dec(fraction,True),final_stroke_gap_min=dec(separation,True),
        max_body_impulse=dec(force*Q(port['clock']['duration'][1])),
        max_housing_angular_impulse=dec(Q('.95')*impulse),
        two_follower_energy_max=port['clock']['stores'],
        absolute_momentum_contrast_C_max=dec(m*speed),
        max_work_rotor=dec(Q('10.001')*impulse),reference_heat=old['reference_heat'])
if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions required')
    print(json.dumps(run(),sort_keys=True,indent=2))
