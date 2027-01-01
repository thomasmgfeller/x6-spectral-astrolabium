"""SW203. Scales for the physical feasibility discussion, not device data."""
from math import pi, sin, sqrt, log
import json

a,b=0.,1.
for _ in range(60):
    x=(a+b)/2
    if sin(pi*x)/(pi*x)>1/sqrt(2):
        a=x
    else:
        b=x
kT=1.380649e-23*300
def r(x):
    return round(x,8)
print(json.dumps(dict(
    windows=[dict(fs=w, half_power_THz=r(1000*x/w), first_zero_THz=r(1000/w))
             for w in (100,130,160)],
    RC_ps=r(1/log(2)), port_corner_THz=r(log(2)/(2*pi)),
    uncompensated_lag_fs_for_005=r(.005/2.5*1000),
    rms_mV=[dict(fF=r(c),mV=r(1000*sqrt(kT/(c*1e-15))))
            for c in (.1,21.35,40/log(2),140)],
    sampling_fF_for_5mV_rms=r(kT/.005**2*1e15),
    charges_fC_per_V=[r(53*t) for t in (.02,.10,.13,.16,.18)],
    nominal_bound=.015+2.5*.065,
    worst_bound=.015+2.5*.10),indent=2,sort_keys=True))
