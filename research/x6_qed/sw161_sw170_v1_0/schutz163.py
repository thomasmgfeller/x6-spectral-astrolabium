"""SW163. Separate alarm receivers. Units ps, fF, mA per V."""
from pathlib import Path
import sys
import math
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'sw151_sw160_v1_0'))
from waechter153 import Frame, TIMES

NAMES='ABC'
CAP=40/math.log(2)
TAU=CAP*.025


def pack(epoch,kind,n,change=None,end_alarm=False):
    # 1 ready, 2 alarm. Address implied by position. Tail alarm is sticky.
    size=n*80+60
    buf=[b'\x01'*size for _ in range(5)]
    if change:
        j,i,value=change
        a=bytearray(buf[j])
        a[i]=value
        buf[j]=bytes(a)
    orig=tuple(Frame(epoch,kind,j,0,TIMES,row,end_alarm) for j,row in enumerate(buf))
    def copy():
        return tuple(f._replace(codes=memoryview(f.codes).tobytes()) for f in orig)
    return orig,copy(),copy()


def reader(epoch,kind,n,records):
    if len(records)!=3 or len(records[0])!=5 or not records[0]==records[1]==records[2]:
        return False
    for j,f in enumerate(records[0]):
        if ((f.epoch,f.sensor,f.lane,f.origin)!=(epoch,kind,j,0) or f.alarm or
            len(f.times)!=4 or not all(abs(x-y)<=10 for x,y in zip(f.times,TIMES)) or
            len(f.codes)!=80*n+60 or f.codes.count(1)!=80*n+60):
            return False
    return True


def profile(name):
    # name, peak departure, half support in ps, shape
    height,d,shape={
        'SW155':(.75,.09375,1),
        'SW155_short':(.75,.0000015,1),
        'smooth155':(.75,.1,3),
        'small':(.52,.06,1),
        'smooth':(.52,.06,3),
        'narrow':(.52,.000001,3)
    }[name]
    width=2*d*(1-(.5/height)**(1/shape))**(1 if shape==1 else .5)
    area=height*d*(1 if shape==1 else 32/35)
    # Charge of the driven port plus that of the local source, in C_D U.
    low=2*height-1e-12
    high=2*height+2*area/TAU+1e-12
    assert low>1.20 or high<1.10
    assert 2*d<=.2 and area/.4<.2
    # For d=.10 the smooth pulse has derivative zero at its centre.
    assert 2*d<.20 or shape==3
    return dict(name=name,height=height,d_ps=d,shape=shape,width_ps=width,
                area_ps=area,W_max=area/.4,throughput_bounds=[low,high],
                alarms=dict(A=False,B=False,C=low>1.20))


def normal_limits(ranges):
    # Each event is an isolated unit step. At most one edge per quota interval.
    for row in ranges:
        prev=-10**9
        for on,off in row:
            assert on-prev>2000 and off-on>2000
            prev=off
    assert 1000/25<50 and 1+math.exp(-900/TAU)<1.10
