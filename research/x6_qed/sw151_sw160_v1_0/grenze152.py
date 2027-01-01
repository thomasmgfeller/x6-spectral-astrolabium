"""Conditional bound for the W branch. Exact signs and targeted numerical tests."""
from fractions import Fraction as Q
import math
import json
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from waechter153 import above


def primitive(s,slope,height):
    t=min(abs(s),height/slope)
    return (1 if s>=0 else -1)*t*(height-slope*t/2)


def average(r,a,slope,height):
    return (primitive(r+a/2,slope,height)-primitive(r-a/2,slope,height))/a


def series_only():
    # Necessary (not sufficient) test for a purely additive series resistor.
    max_rs=(.05*1000/math.log(2)-30*1.25)/140.25
    min_rs=.25*.6*1000/(21.6*math.log(2))
    assert 0<max_rs<min_rs
    tau=max_rs*21.6/1000
    width=tau*math.log(4)
    peak=1-math.exp(-width/tau)
    assert abs(peak-.75)<1e-12 and width/.4<.2
    return dict(max_rs_ohm=round(max_rs,10),necessary_ohm=round(min_rs,10),
                delay_at_necessary_ps=round((min_rs*140.25+30*1.25)*math.log(2)/1000,10),
                pulse_ps=round(width,10),max_mean=round(width/.4,10))


def check():
    def polynomial(s):
        return 4*s*s+10*s-25
    root=5*(math.sqrt(5)-1)/4
    assert polynomial(Q(15450849,10**7))<0<polynomial(Q(15450850,10**7))
    assert abs(average(.1,.6,root,.5)-.25)<1e-12
    assert average(.1,.4,root,.5)>.25
    rows=[]
    for slope in (1.,1.5,1.54,root,1.55,1.6,2.):
        for height in (.5,.5001):
            mins=[average(.1,a/1000,slope,height) for a in range(400,601)]
            def value(s):
                return average(s-.3,.6,slope,height)
            duration=above(value,.3,-8,8,.25)
            if slope<root:
                assert min(mins)>.25 and duration>.2
            if slope>=1.55:
                assert duration<.2
            rows.append(dict(slope=round(slope,10),height=height,minimum=round(min(mins),10),
                             duration_ps=round(duration,10)))
    # A finite-slope strict bit error, first START at address 23.
    s=1.6
    height=.501
    def value(t):
        return average(t-.3,.6,s,height)
    duration=above(value,.3,-8,8,.25)
    area=height**2/s
    assert duration<.20 and area/8+.02<.25 and area/32+.01<1/16
    assert 2*(height-.5)/s<2
    caps=[21.1,21.6,40/math.log(2)]
    return dict(series_only=series_only(),critical_per_ps=round(root,11),checks=rows,
                net_mA_per_V_at_boundary=[round(root*c,8) for c in caps],
                witness=dict(slope=s,peak=height,area_ps=round(area,10),
                             duration_ps=round(duration,10),D_width_ps=round(2*(height-.5)/s,10),
                             net_mA_per_V=round(40*s/math.log(2),8)))


if __name__=='__main__':
    print(json.dumps(check(),indent=2,sort_keys=True))
