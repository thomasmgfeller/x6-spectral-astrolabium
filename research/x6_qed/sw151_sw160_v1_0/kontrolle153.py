"""Independent gate checks, extreme settings and custody tests."""
import itertools
import json
import sys
from pathlib import Path
P=Path(__file__).resolve().parent
sys.path.insert(0,str(P))
from waechter153 import (signal,response,flags,above,seal_w,read_w,actions,TAU)
from serien154 import e,w,normal_w

def controls():
    # Simulate both polarities for three offsets and apertures and all
    # independent corner assignments of thresholds and duration limits.
    grid=[]
    for m,x,off in [('RC',20,0),('RC',2,0),('RC',1,0),('RC',.5,-.5),
                    ('RC',.5,0),('RC',1e-6,0),('triangle',.125,0),
                    ('triangle',.0625,0),('triangle',1e-6,0)]:
        counters=[0,0]
        examples=0
        for b,a,d,l,u,t0,t1 in itertools.product((0,1),(.4,.5,.6),(-4.,0.,4.),
                        (.2,.25),(.2,.25),(.1,.2),(.1,.2)):
            code,_=response(b,m,x,off,a,d,(l,u),(t0,t1))
            counters[b]+=bool(code & (1<<b))
            examples+=1
        assert counters[0]==counters[1]
        if m=='RC':
            assert sum(counters)==examples
        if m=='triangle' and x<=.0625:
            assert sum(counters)==0
        grid.append(dict(profile=m,width=x,offset=off,settings=examples,
                         W_veto=sum(counters)))
    return grid


def cpu_check():
    # Bound dwell-time error of a midpoint lattice against root isolation.
    discrepancies=[]
    for model,x in [('RC',20),('RC',2),('RC',.5),('RC',1e-6),
                    ('triangle',.125),('triangle',.0625),('triangle',1e-6)]:
        for a,delta in ((.4,-4),(.5,0),(.6,4)):
            mean,_=signal(model,x,0,a)
            step=1/2048
            samples=[mean(delta-8+(j+.5)*step) for j in range(16*2048)]
            target=[sum(v>=.225 for v in samples)*step,sum(v<=.775 for v in samples)*step]
            code,dt=response(0,model,x,0,a,delta)
            discrepancies.append(max(abs(i-j) for i,j in zip(target,dt)))
            assert code==flags(target)
    assert max(discrepancies)<2*step
    return dict(cases=len(discrepancies),step_ps=step,max_error_ps=round(max(discrepancies),9))


def multiple():
    # For disjoint supports after filtering, high-dwell durations add.
    # A single occurrence can be below the timer even after a threshold crossing.
    a=.4
    width=.085
    theta=.239
    segments=[signal('triangle',width,x,a) for x in (-1.,0.)]
    assert 3*width+a<1
    def dwell(n):
        return sum(above(f,p,-8,8,theta) for f,p in segments[:n])
    one,two=dwell(1),dwell(2)
    assert .1<one<.2<two
    for number,exact in [(1,one),(2,two)]:
        observed=sum(sum(f(-8+(k+.5)/1024) for f,_ in segments[:number])>=theta
                     for k in range(16*1024))/1024
        assert abs(observed-exact)<2/1024 and (observed>.2)==(number==2)
    # Check exactly clipped windows and both conventions for equalities.
    assert flags([.2,.1],(.2,.1),True)==3
    assert flags([.2,.1],(.2,.1),False)==0
    assert above(lambda x:.25,0,-8,8,.25)==16
    assert above(lambda x:.25,0,-8,8,.25,False)==0
    return dict(width_ps=width,a_ps=a,theta=theta,one_ps=round(one,10),two_ps=round(two,10))


def protocol():
    epoch=(1,'checking')
    lines=e.old.lines(1,[(35,0)],[5])
    lanes=normal_w(w.nominal(lines),1)
    packet=seal_w(epoch,lanes)
    stored=e.acquire(1,lines)[6]
    def read(p):
        return read_w(epoch,p,stored,1)
    assert read(packet)=='allow'
    assert actions(False,'allow')==dict.fromkeys(('Rs','Cs','W','RCW'),'veto')
    assert actions(True,'frame')==dict(Rs='allow',Cs='allow',W='veto',RCW='veto')
    original=packet[0]
    count=0
    for i,f in enumerate(original):
        def new(fr):
            return (original[:i]+(fr,)+original[i+1:],)*3
        def fail(p):
            nonlocal count
            assert read(p)!='allow'
            count+=1
        for fields in [dict(epoch='old'),dict(lane=9),dict(origin=1),dict(sensor='V'),
                       dict(alarm=True),dict(codes=f.codes[:-1]),dict(codes=f.codes+b'X')]:
            fail(new(f._replace(**fields)))
        fail((original[:i]+original[i+1:],)*3)
        fail((original+(f,),)*3)
        fail((original,original,original[:-1]))
        for j,code in enumerate(f.codes):
            for other in (0,1,2,3,255):
                if code!=other:
                    fail(new(f._replace(codes=f.codes[:j]+bytes([other])+f.codes[j+1:])))
        for k,sign in itertools.product(range(4),(-1,1)):
            times=list(f.times)
            times[k]+=sign*10
            assert read(new(f._replace(times=tuple(times))))=='allow'
            times[k]+=sign
            fail(new(f._replace(times=tuple(times))))
    # Re-test all inherited intact C threshold and timing samples.
    old=json.loads((P.parent/'sw111_sw120_v1_0/vergleich114.json').read_bytes())
    for c,_,sign,_ in old['intact']:
        observed=e.acquire(1,lines,cq=c,delta=sign*.027)[6]
        stream=seal_w(epoch,normal_w(w.nominal(lines,c),1))
        assert read_w(epoch,stream,observed,1)=='allow'
    return dict(vetoes=count,intact=len(old['intact']))


if __name__=='__main__':
    print(json.dumps(dict(grid=controls(),roots=cpu_check(),dwell=multiple(),
                          frames=protocol()),sort_keys=True,indent=2))
