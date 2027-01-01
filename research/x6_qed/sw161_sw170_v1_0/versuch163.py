"""Local waveforms, monitored ports, faults and independent protocol checks."""
import itertools
import json
import math
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from schutz163 import CAP,TAU,NAMES,profile,pack,reader
from waechter153 import response


def integrate(name,sign,bins=16384):
    pulse=profile(name)
    h,d,n=(pulse[k] for k in ('height','d_ps','shape'))
    step=2*d/bins
    idle=(1-sign)/2
    def voltage(x):
        return idle+sign*h*(1-abs(x)**(1 if n==1 else 2))**n
    net=port=local=area=peak=dwell=0.
    for j in range(bins):
        lo=voltage(-1+2*j/bins)
        hi=voltage(-1+2*(j+1)/bins)
        m=(lo+hi)/2
        i=CAP*(hi-lo)/step
        p=(idle-m)*40
        assert abs(p)<50
        port+=abs(p)*step/CAP
        local+=abs(i-p)*step/CAP
        net+=abs(i)*step/CAP
        if abs(i)>=55:
            dwell+=step
        area+=abs(m-idle)*step
        peak=max(peak,abs(i))
    assert abs(net-2*h)<1e-10 and abs(area-pulse['area_ps'])<1e-8
    q=port+local
    l,u=pulse['throughput_bounds']
    assert l-1e-10<=q<=u and port<1.10
    for lim,quota in itertools.product((.2,.25,.3),(1.1,1.15,1.2)):
        assert dict(A=dwell>=lim,B=False,C=q>=quota)==pulse['alarms']
    return dict(name=name,sign=sign,net=round(net,10),sum_abs=round(q,10),
                dwell55_ps=round(dwell,12),peak_mA_V=round(peak,6),
                port=round(port,10),area_ps=round(area,12))


def budget(duration,tau=TAU):
    # From rest to opposite rail and back. Stop the port when its quota is spent.
    y=-math.expm1(-duration/tau)
    q=1.15
    if 2*y<q:
        return dict(alarm=False,throughput=round(2*y,10))
    return dict(alarm=True,stop_ps=round(duration-tau*math.log((2*y-q)/y),12),
                residual=round(2*y-q,10))


def port_tests():
    rows=[]
    for sign in (-1,1):
        for limit in (50,52,55):
            # Source short before ideal limiter, then discharge via the limiter.
            t=.75*CAP/limit
            assert limit<=55
            for aperture in (.4,.5,.6):
                # Symmetric linear ramps, saturated in both directions.
                peak_mean=.75-aperture/4*limit/CAP
                assert peak_mean>.25 and t>aperture/2+.11
                assert peak_mean-.11**2/aperture*limit/CAP>.25
            rows.append(dict(sign=sign,limit=limit,ramp_ps=round(t,10),
                             W_veto=True,charge=1.5))
    # Old short through .15 ohm, .012 ps opposing drive and .048 ps reset.
    tau=.15*CAP/1000
    peak=-math.expm1(-.012/tau)
    assert abs(peak-.75)<1e-14
    assert .012*55/CAP<.5
    assert 55*.012/CAP<.1
    assert 2*peak-peak/256>1.20
    # Truncated single RC pulses relative to the overlap window
    # and time-translated optical link. All signs, both clock errors.
    optical=[]
    for sign,delta,duration in itertools.product((0,1),(-.01,0,.01),(.10,.25,.40)):
        arrival=25+delta
        assert abs(arrival-25)<.01001
        optical.append(dict(plateau=sign,delta=delta,loss=duration,
                            veto=duration>=.25))
    # Capacitive transient from an adjacent unit ramp at maximum coupling.
    tau_min=20*21.3/1000
    rises=[]
    for d in (.0001,.01,.1,1.):
        x=.1/21.3*tau_min/d*(-math.expm1(-d/tau_min))
        assert 0<x<.1/21.3
        rises.append(dict(ps=d,excursion=round(x,12),peak_mA_V=.1/d))
    # Limit in the two directions, applied to a whole clock interval.
    both=[budget(d) for d in (.01,.9,1.,1.5,2.891,4.)]
    assert not both[2]['alarm'] and both[-1]['alarm']
    # Strictly local double pulse and former regression pulses.
    detector=[]
    for w in (20,2,1,.5,.000001):
        for b in (0,1):
            r,times=response(b,'RC',w)
            assert r & (1<<b)
            detector.append(dict(width=w,stored=b,W_times=times))
    # Two .52 triangular excursions in one quota interval, separation 1 ps.
    assert 4*.52>1.2 and 2*.52*.06/.4<.2
    assert 4*.06>.2 and 4*.06<.3
    return dict(A=rows,B=optical,C=both,coupling=rises,RC=detector,
                short_peak=round(peak,10),A_short_bound=.012*55/CAP,
                double=dict(A_veto_at_020=True,A_veto_at_030=False,
                            W_veto=False,C_veto=True))


def faults():
    # Complete bound alarm frames. A trip suppresses the whole block.
    epoch=(17,'test')
    def ok(records):
        return reader(epoch,k,1,records)
    counts={}
    for k in NAMES:
        good=pack(epoch,k,1)
        assert ok(good)
        bad=[good[:-1],good+(good[0],),pack(epoch,k,1,end_alarm=True),
             pack((16,'test'),k,1),pack(epoch,k,2),
             (good[0],good[1],good[2][:-1])]
        for lane in range(5):
            for addr in (0,23,26,139):
                for code in (0,2,3,255):
                    bad.append(pack(epoch,k,1,(lane,addr,code)))
            for field in [dict(lane=8),dict(sensor='other'),dict(origin=1),dict(alarm=True)]:
                row=list(good[0])
                row[lane]=row[lane]._replace(**field)
                bad.append((tuple(row),)*3)
            for j,sign in itertools.product(range(4),(-1,1)):
                row=list(good[0])
                times=list(row[lane].times)
                times[j]+=10*sign
                row[lane]=row[lane]._replace(times=tuple(times))
                assert ok((tuple(row),)*3)
                times[j]+=sign
                row[lane]=row[lane]._replace(times=tuple(times))
                bad.append((tuple(row),)*3)
        assert all(not ok(rec) for rec in bad)
        counts[k]=len(bad)
    return counts


if __name__=='__main__':
    profiles=[integrate(n,s) for n in ('SW155','SW155_short','smooth155','small','smooth','narrow')
              for s in (-1,1)]
    print(json.dumps(dict(profiles=profiles,ports=port_tests(),blocked=faults()),
                     sort_keys=True,indent=2))
