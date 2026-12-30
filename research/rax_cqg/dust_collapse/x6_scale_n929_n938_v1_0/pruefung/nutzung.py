# SPDX-License-Identifier: Apache-2.0
"""N936. Handover box at C and reuse of B, up to H only."""
import json
from fractions import Fraction as Q
from pathlib import Path

def load(name):
    return json.loads(Path(__file__).with_name(name+'.json').read_bytes())

def show(x, lower=False):
    assert x>=0
    n=x*10**22
    v=n//1 if lower else -(-n//1)
    return f'{v//10**22}.{v%10**22:022d}'

def run():
    if not __debug__:raise SystemExit('Assertions required')
    a=load('elastik')
    w=load('grenze')['witness']
    H,qbox,e,v,m=map(Q,('.01','3.40925e-6','1e-6','1e-5','1e-10'))
    first,last=map(Q,a['clock']['output'])
    remaining=H-first
    rest_min=H-last
    assert 0<rest_min<remaining<Q('.000063')
    q=Q(a['qC_max'])
    low,high=map(Q,a['active'])
    null=max(Q(a['quiet_max']),Q(a['open_max']))
    # Centre of the optional second converter. Decay gives
    # |u(0)|(1-lambda*t) <= |u(t)| <= |u(0)|, also true in free flight.
    assert null<Q('.0004')<low<high<Q('.0198')
    gap=6*e-q
    path=remaining*high
    low_H=low*(1-402*remaining)
    assert path<gap and q+path<qbox and low_H>Q('.009301')
    assert null<Q('.000959') and high<Q('.024999')
    force=m*402*high/2
    heat=m*402*high**2*remaining/2
    assert e+heat<1 and force<Q('3e-7') and e+(v+high/2)*H<Q('.041')
    # Refine the N932 residual using the factor a²/(a²+b²).
    G,g=1005,995
    z=Q(a['phase_error'])
    K=Q('.00001225')*Q('1.005')
    ratio=Q(G**2-g**2,2*g**2)
    delta=ratio+(1+ratio)*z**2/4
    cap=Q('.010110001')
    res=delta*cap+2*v+2*G*K*e*z/(m*694700)
    assert res<Q('.0004') and res<Q(a['residual_B_max'])
    # Positive witness enters the spring outside the input box already.
    assert a['cases'][w['matrix']+'/'+str(w['triplet_index_zero_based'])][0]=='+'
    onset=Q(w['q_at_T_min'])+Q('.009889999')*Q(a['clock']['storage'][0])
    during=Q(a['speed'])*Q(a['clock']['duration'][1])
    after=res*remaining
    qrest=onset-during-after
    assert qrest>qbox and Q(a['qB_max'])<10*e
    return dict(remaining=[show(rest_min,True),show(remaining)],
                C=dict(active_speed_min_until_H=show(low_H,True),active_speed_max=show(high),
                       neutral_max=show(null),q_max_until_H=show(q+path),
                       ramp_distance_min=show(gap,True),travel_max=show(path),
                       force_max=show(force),impulse_max=show(force*remaining),
                       heat_increment_max=show(heat),ramp_reached=False,
                       activation_possible_by_H=False,inside_input_box_until_H=True),
                B=dict(connected_residual_max=show(res),witness=w['matrix'],
                       q_min_on_entry=show(onset,True),pulse_travel_max=show(during),
                       post_pulse_travel_max=show(after),q_min_entry_through_H=show(qrest,True),
                       fresh_input_guaranteed=False))
if __name__=='__main__':
    print(json.dumps(run(),sort_keys=True,indent=2))
