"""Rolling threshold and clocked W frames. Standard library, units ps."""
import math
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'sw131_sw140_v1_0'))
from melder133 import Frame, TIMES, switches, integral, TAU

CANDIDATES=('Rs','Cs','W','RCW')
HIGH=bytes([2,1])+bytes([255])*254


def signal(model,width,offset,a,tau=TAU):
    """Departure from the original plateau, averaged on [s-a,s]."""
    if not (a>0 and width>0):
        raise ValueError('positive aperture and width required')
    if model=='RC':
        on,off=switches([offset-width/2,offset+width/2],tau)
        peak=off+tau*math.log1p(math.expm1(a/tau)*math.exp((on-off)/tau))
        def mean(s):
            return integral(s-a,s,0,[on,off],tau)/a
        return mean,peak
    if model!='triangle':
        raise ValueError(model)
    h=1.5*width
    def primitive(x):
        z=min(abs(x),h)
        return math.copysign(.75*z*(1-z/(2*h)),x)
    def mean(s):
        return (primitive(s-offset)-primitive(s-a-offset))/a
    return mean,offset+a/2


def above(mean,peak,left,right,level,weak=True):
    """Length above a level for a unimodal average, clipped to the gate."""
    mid=max(left,min(peak,right))
    def hit(x):
        return mean(x)>=level if weak else mean(x)>level
    if not hit(mid):
        return 0.
    def edge(x):
        if hit(x):
            return x
        y=mid
        for _ in range(58):
            z=(x+y)/2
            if hit(z):
                y=z
            else:
                x=z
        return y
    return edge(right)-edge(left)


def flags(times,limits=(.15,.15),weak=True):
    return sum(1<<j for j,(x,y) in enumerate(zip(times,limits))
               if x>y or (weak and x==y))


def response(initial,model,width,offset=0.,a=.5,delta=0.,thresholds=(.225,.225),
             limits=(.15,.15),weak=True,tau=TAU):
    mean,peak=signal(model,width,offset,a,tau)
    def duration(bit):
        level=thresholds[bit]
        edges=(mean,peak,delta-8,delta+8)
        if bit==initial:
            return above(*edges,level,weak)
        return 16-above(*edges,1-level,not weak)
    times=[duration(bit) for bit in (0,1)]
    return flags(times,limits,weak),[round(x,10) for x in times]


def mount():
    # Match the #714 witness in four SEPARATE admissible devices.
    out={}
    for name in CANDIDATES:
        rs=.15 if name in ('Rs','RCW') else 0.
        cs=.75 if name in ('Cs','RCW') else 0.
        cw=.2 if name in ('W','RCW') else 0.
        r=25-rs
        alt=40/math.log(2)-30-cs-cw
        tau=(r+rs)*(alt+30+cs+cw)/1000
        assert 20<=r<=30 and 0<=alt<=100 and abs(tau-TAU)<1e-14
        out[name]=dict(driver_ohm=r,series_ohm=rs,base_fF=round(alt,10),
                       extra_fF=cs+cw,tau_ps=round(tau,10))
    return out


def seal_w(epoch,lanes):
    bank=tuple(Frame(epoch,'W',i,0,TIMES,row) for i,row in enumerate(lanes))
    def copy():
        return tuple(f._replace(codes=memoryview(f.codes).tobytes()) for f in bank)
    return bank,copy(),copy()


def read_w(epoch,packet,stored,n):
    """Only W receipts, expected epoch, length and transferred bits."""
    if len(packet)!=3 or len(packet[0])!=5 or not packet[0]==packet[1]==packet[2]:
        return 'custody'
    if len(stored)!=5:
        return 'lanes'
    for j,fr in enumerate(packet[0]):
        if (fr.epoch!=epoch or fr.sensor!='W' or fr.lane!=j or fr.origin!=0 or fr.alarm or
            len(fr.codes)!=80*n+60 or len(fr.times)!=4 or
            any(abs(t-target)>10 for t,target in zip(fr.times,TIMES))):
            return 'frame'
        if fr.codes!=stored[j].translate(HIGH) or 255 in fr.codes:
            return 'flags'
    return 'allow'


def actions(base_ok,w_status):
    return {k:('allow' if base_ok and (k in ('Rs','Cs') or w_status=='allow') else 'veto')
            for k in CANDIDATES}
