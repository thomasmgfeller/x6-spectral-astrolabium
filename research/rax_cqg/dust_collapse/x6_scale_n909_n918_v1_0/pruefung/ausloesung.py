# SPDX-License-Identifier: Apache-2.0
"""N914. Compliant cam contacts with feedback on the two signal rotors."""
from fractions import Fraction as Q
from itertools import combinations
from collections import Counter
from pathlib import Path
import sys,json
sys.path.insert(0,str(Path(__file__).resolve().parent))
import integral as it
import graph as g
from norm import scale,lower,upper
from integral import I,iv,band,eps,eta,H,S,fmt

kappa=Q('1e-4')
ratio=Q('.05')
tau=Q('5e-6')
lag=Q('5e-8')
window=I(iv('.00749').lo,iv('.00755').hi)
minspeed,maxspeed=Q('9.94'),Q('10.01')

def contact():
    # Bootstrap, per follower of unit inertia.
    speed=eta+ratio*tau*H
    angle=eps+H*speed
    assert speed<Q('.000011') and angle<Q('1.11e-6')
    hmax=eps+12*H-Q('.075')+eps+ratio*angle
    assert hmax<Q('.046') and kappa*hmax<tau
    stroke=Q('1e-7')
    ds=Q('5e-8')
    delta=2*eps+ratio*angle+ds
    assert 2*eps+ratio*angle<Q('.075')
    assert minspeed-ratio*speed>9
    lo=(Q('.075')+stroke-delta)/maxspeed
    hi=(Q('.075')+stroke+delta)/minspeed+lag
    skew=(2*(eps+ratio*angle+ds))/minspeed+lag
    assert iv(lo).lo>window.lo and iv(hi).hi<window.hi and skew<Q('3e-7')
    # Lower and upper bounds on extracted rotor impulse at H.
    hmin=minspeed*H-2*eps-Q('.075')-ratio*angle
    assert hmin>Q('.024')
    elapsed=H-hi
    impulse_lo=kappa*(minspeed-ratio*speed)*elapsed**2/2
    impulse_hi=tau*H
    assert 0<impulse_lo<impulse_hi
    energy_hi=kappa*hmax**2/2+speed**2/2
    return dict(angle_upper=str(angle),speed_upper=str(speed),stroke_max=str(hmax),
                time=[lower(lo),upper(hi)],offset_max=upper(skew),
                rotor_impulse=[lower(impulse_lo),upper(impulse_hi)],
                follower_plus_spring_energy_max=upper(energy_hi),
                six_energy_max=upper(6*energy_hi),six_work_max=upper(6*maxspeed*impulse_hi))

def loaded(ns,d):
    field=it.signal(ns,d)
    def rhs(x):
        f,loads=field(x)
        for j,q,n in ((23,5,4),(26,9,2)):
            drag=I(-iv(n*tau).hi,0)
            f[j]=f[j]+drag
            loads[q]=loads[q]+drag
        return f,loads
    return rhs

def graphs(tubes):
    ms=set(g.tables())
    assert len(ms)==55
    counts=Counter()
    peak=Q(0)
    low,high=g.k.D,0
    for m in sorted(ms):
        for sel in combinations(range(9),3):
            mult=Counter(j for i in sel for j in m[i])
            if any(mult[u] for u in g.extra):continue
            ns=tuple(sorted(mult.values()))+(0,0)
            code,tube=tubes[ns]
            assert code==len(set.intersection(*(set(m[j]) for j in sel)))
            _,force,a,b=g.replay(m,sel,(tube,None))
            counts[code]+=1
            peak=max(peak,*map(lambda x:abs(Q(x)),force))
            low,high=min(low,a),max(high,b)
    assert counts=={0:232,1:48,2:16} and 0<low<=high<g.k.D and peak<25000
    return dict(peak=upper(peak),weights=g.limits(g.k.I(low,high),13),counts=dict(counts))

def run():
    if not __debug__:raise RuntimeError('Assertions required')
    budget=contact()
    from dritte import rad as radius
    rad=[band(0,r) for r in radius]
    pair=[band(0,eps),band(0,eta)]+(it.seed[3:11]+it.seed[14:])*2
    rr=[band(0,'.0001'),band(0,'.001')]+(rad[3:11]+rad[14:])*2
    other,ref=it.solve(it.reference,pair,rr,(19,22,41,44))
    profiles=[]
    tubes={}
    margins=[Q(1)]*3
    for code,ns in enumerate(it.profiles()):
        modes={}
        total=None
        for d in (0,-50,50,100,None):
            x=it.seed[:]
            if d is not None:
                x[1],x[12]=it.BASE[1],it.ZERO
            hist,tube=it.solve(loaded(ns,d),x,rad,(23,26))
            assert all(tube[j].inside(minspeed,maxspeed) for j in (23,26))
            total=list(map(it.join,total,tube)) if total else tube
            sign=(-1 if (d is None and code==0) or d==-50 else 1)
            if d!=0:
                assert all(((box[1]-it.BASE[1])*sign).lo>iv('.0005').hi
                           for _,_,box in hist[it.N//2:])
            read=[]
            for i,(j,k,o) in enumerate(zip(it.sensors,it.ref_sensors,(-1,1,-1),strict=True)):
                _,v,_=it.contrast(hist,other,j,k,window)
                read.append(fmt(v))
                _,a,b=scale(i)
                margin=(Q(199,10**6)*a-Q(v.mag(),S) if d==0 else
                        Q((v*(sign*o)).lo,S)-Q(201,10**6)*b)
                assert margin>eps
                margins[i]=min(margins[i],margin)
            modes['C' if d is None else str(d)]=read
            if d==50:small=hist
            if d==100:gap=it.same_time(hist,small,other)
        tubes[ns]=(code,[g.k.I(t.lo*(g.k.D//S),t.hi*(g.k.D//S)) for t in total])
        assert g.k.D%S==0
        profiles.append(dict(ns=ns,tube=list(map(fmt,total)),read=modes,gap_lower=gap))
    return dict(contact=budget,profiles=profiles,margin_min=list(map(lower,margins)),
                graph=graphs(tubes),reference=list(map(fmt,ref)))

if __name__=='__main__':
    print(json.dumps(run(),indent=2,sort_keys=True))
