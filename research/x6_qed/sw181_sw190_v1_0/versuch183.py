"""Charge windows, reference aperture and directional controls. Units ps."""
from pathlib import Path
import sys
import json
from math import exp,log,expm1
sys.path.insert(0,str(Path(__file__).resolve().parent))
from ladung183 import (KINDS, NAMES, reader, pack, pulses, sample, integrate,
                       permits, window, digit)


def ideal(parts,t):
    # Actual positive and negative variation before t for disjoint pulses.
    pos=neg=0.
    for c,h,d,p in parts:
        if t>=c+d:
            pos+=h
            neg+=h
        elif t>c-d:
            r=abs(t-c)/d
            y=h*(1-r if p==1 else (1-r*r)**3)
            if t<c:
                pos+=y
            else:
                pos+=h
                neg+=h-y
    return pos,neg


def post(parts,t,tau):
    # Ideal sign separation followed by moving-average transport.
    # Integrate the cumulative functions by 4-point Gauss on each polynomial.
    cuts=sorted({t-tau,t}|{x for c,h,d,p in parts for x in (c-d,c,c+d) if t-tau<x<t})
    result=[0.,0.]
    for a,b in zip(cuts,cuts[1:]):
        for x,w in ((.8611363115940526,.34785484513745385),(.3399810435848563,.6521451548625461)):
            for sign in (-1,1):
                pair=ideal(parts,(a+b+sign*x*(b-a))/2)
                for k in (0,1):
                    result[k]+=pair[k]*w*(b-a)/(2*tau)
    return result


def controls():
    epoch=(6901,'control')
    ref=tuple(bytes([j%2])*140 for j in range(5))
    checks={}
    for k in KINDS:
        clean=pack(epoch,k,ref)
        ok=lambda pkt:reader(epoch,k,1,pkt,ref)
        assert ok(clean) and not ok(clean[:-1])
        bads=[dict(ready=False),dict(tail_alarm=True),dict(epoch=(0,'old')),dict(sensor='foreign'),
              dict(rows=clean[0].rows[:-1]),dict(rows=clean[0].rows[::-1])]
        for i in range(4):
            for sign in (-1,1):
                times=list(clean[0].times)
                times[i]+=sign*10
                assert ok((clean[0]._replace(times=tuple(times)),)*3)
                times[i]+=sign
                bads.append(dict(times=tuple(times)))
        for item in bads:
            bad=clean[0]._replace(**item)
            assert not ok((bad,)*3) and not ok((bad,*clean[1:]))
        # Each side of the fixed thresholds, and equality.
        limit={'A':5,'B':3,'C':45}[k]
        for v in (limit-1,limit,limit+1):
            codes=(v,v) if k=='A' else (v,v,0,0)
            assert ok(pack(epoch,k,ref,(0,23,(codes,False))))==(v<limit)
        for read in (sample(k,(0.,)*4,5,(0,0)),sample(k,(2,0,0,0),1,(0,0))):
            assert not ok(pack(epoch,k,ref,(0,23,read)))
        checks[k]=dict(veto_frame_tests=2*len(bads)+1,threshold=limit,
                       stuck_quiet_detected_on_quiet=not ok(clean))
    return checks


def experiment():
    data={}
    for name in NAMES:
        parts=pulses(name)
        q,peak=integrate(parts,steps=4096)
        p0,n0=ideal(parts,0)
        total=ideal(parts,4)
        later=post(parts,4,.2)
        assert max(abs(x-y) for x,y in zip(later,total))<1e-10
        codes={k:sample(k,q,peak,(0,0)) for k in KINDS}
        rows=[]
        for tau in (.18,.20,.22):
            for shift in (-.02,0,.02):
                split,m=integrate(parts,tau,shift,1024)
                rows.append([round(tau,2),shift,*[round(x,9) for x in split]])
        data[name]=dict(ideal_each=total[0],ideal_before=[p0,n0],
                        sign_first_before=[round(x,9) for x in post(parts,0,.2)],
                        prefiltered=[round(x,9) for x in q], peak=round(peak,9),
                        codes=codes,grid=rows,C_low=window(codes['C'][0]),
                        charge_only={k:permits(k,codes[k],0) for k in KINDS})
    narrow=pulses('narrow')
    # Timing permutation. Only local measurements are compared here.
    ordering=[]
    for centre in (-.01,0,.01):
        parts=[(centre,*narrow[0][1:])]
        ordering.append(dict(centre=centre,D=int(centre==0),whole=ideal(parts,4),
                             at_request=ideal(parts,0),split_late=ideal(parts,.02)))
    assert len({tuple(x['split_late']) for x in ordering})==1
    # Opposite directions separated before averaging versus prefilter.
    sat=integrate([(0,1.,.03,1)],.18)[1]
    assert sat>5
    # One regular transition with an RC driver. Integrate dead-zone clipped
    # current on a dense local time grid, including both edges of the gates.
    edges=[]
    for tau_rc in (.427,1/log(2),4.2):
        for edge in (-4,-.02,0,.02,4):
            start=edge-tau_rc*log(2)
            def voltage(s):
                return 0. if s<=start else -expm1((start-s)/tau_rc)
            def reference(s):
                def area(x):
                    return max(x-start,0.)-tau_rc*voltage(x)
                return (area(s)-area(s-.2))/.2
            refs=(reference(-4),reference(4))
            step=.0005
            parts=[0.]*4
            for i in range(16000):
                t=-4+(i+.5)*step
                parts[2*int(t>=0)]+=max(0,(voltage(t)-voltage(t-.2))/.2-.001)*step
            obs=sample('C',parts,1,refs)
            edges.append(dict(tau_rc=round(tau_rc,9),crossing=edge,
                              v=round(voltage(0),9),C=obs[0],interval=window(obs[0])))
    return dict(profiles=data,local_order=ordering,saturation=round(sat,9),
                regular_edges=edges,frames=controls())


if __name__=='__main__':
    assert __debug__
    print(json.dumps(experiment(),indent=2,sort_keys=True))
