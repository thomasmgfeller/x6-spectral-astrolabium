"""SW194. Extra observations, normalized units, time in ps. No randomness."""
from fractions import Fraction as Q
from pathlib import Path
import json
import sys

HERE = Path(__file__).resolve().parent
OLD = HERE.parent / 'sw181_sw190_v1_0'
sys.path.insert(0, str(OLD))
from ladung183 import pulses, NAMES, integrate


def rect(parts, tau):
    # Integrate |g(t)-g(t-tau)| exactly. Disjoint smooth pulses or
    # piecewise affine difference with possible internal sign change.
    p = [(Q(str(c)),Q(str(h)),Q(str(d)),shape) for c,h,d,shape in parts]
    area = sum(h*d*(1 if shape==1 else Q(32,35)) for c,h,d,shape in p)
    if len(p)==1:
        assert 2*p[0][2] <= tau
        return 2*area/tau, p[0][1]/tau, area
    assert all(shape==1 for c,h,d,shape in p)
    def value(t):
        return sum(h*max(0,1-abs(t-c)/d) for c,h,d,shape in p)
    knots=sorted({c+u+z for c,h,d,shape in p for u in (0,tau) for z in (-d,0,d)})
    y=[(value(t)-value(t-tau))/tau for t in knots]
    mass=Q(0)
    for i,(l,r) in enumerate(zip(knots,knots[1:])):
        a,b=y[i:i+2]
        edge=abs(a)+abs(b)
        mass+=(r-l)/2*(edge if a*b>=0 else (a*a+b*b)/edge)
    return mass,max(map(abs,y)),area


def measurements(name):
    parts=pulses(name)
    norm,peak,area=rect(parts,Q(1,5))
    assert all(abs(c)+d<.49 for c,h,d,shape in parts)
    # The unit triangle kernel has slope 1 on [0,1].
    # At s=.5 the full profile is in this region. Hence exact sup = area.
    sign=integrate(parts,steps=1024)[0]
    assert 0<=float(norm)-sum(sign)<.008
    values=[norm,area]
    # Rounding, plateau tails and worst individual errors do not affect the bits.
    assert min(abs(v-Q(1,10000)) for v in values)>Q(11,1000000)
    bits=sum((v>=Q(1,10000))<<i for i,v in enumerate(values))
    return dict(rectified_L1=str(norm),box_sup=str(peak),triangle_sup=str(area),code=bits)


def packet(epoch, size, edit=None):
    quiet = bytes(size)
    lanes=[quiet]*5
    if edit is not None:
        i,code=edit
        lanes[0]=quiet[:i]+bytes([code])+quiet[i+1:]
    frame=(epoch,'F2',(-100,200,350,600),True,False,tuple(lanes))
    return frame,frame,frame


def release(epoch,n,frames):
    if len(frames)!=3 or not frames[0]==frames[1]==frames[2]:
        return False
    key,kind,times,ready,alarm,rows=frames[0]
    return (key==epoch and kind=='F2' and times==(-100,200,350,600)
            and ready and not alarm and len(rows)==5
            and all(len(row)==80*n+60 and row.count(0)==len(row) for row in rows))


def compare():
    series=json.loads((OLD/'serien184.json').read_bytes())
    values={name:measurements(name) for name in NAMES}
    outputs=[]
    for run in series:
        n=run['ids']
        epoch=(run['run'],run['all5'])
        size=80*n+60
        clean=packet(epoch,size)
        assert release(epoch,n,clean)
        assert not release(epoch,n,clean[:2])
        assert not release(('other',),n,clean)
        assert not release(epoch,n+1,clean)
        for idx,val in [(0,1),(size//2,2),(size-1,3)]:
            bad=packet(epoch,size,(idx,val))
            assert not release(epoch,n,bad)
            assert not release(epoch,n,(clean[0],bad[1],clean[2]))
        cases=[]
        for row in run.get('cases',[]):
            code=values[row['name']]['code']
            extra=packet(epoch,size,(row['index'],code))
            open_gate=release(epoch,n,extra)
            same=extra==clean
            results={}
            for k,old in row['results'].items():
                allow=bool(old['released_ids']) and open_gate
                overlap=old['visible_equal'] and same
                assert allow==overlap==(row['name'] in ('SW155_short','narrow'))
                assert row['D']!=row['stored']
                results[k]=dict(visible_equal=overlap,ids=n if allow else 0,
                                SW16=old['SW16'] if allow else None)
            cases.append(dict(index=row['index'],name=row['name'],results=results))
        outputs.append(dict(epoch=epoch,ids=n,SW16=run['decision'],cases=cases))
    return dict(profiles=values,series=outputs)


if __name__=='__main__':
    assert __debug__
    print(json.dumps(compare(),sort_keys=True,indent=2))
