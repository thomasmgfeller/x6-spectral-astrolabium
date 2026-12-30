# SPDX-License-Identifier: Apache-2.0
"""N915. Six single-pulse probes with back reaction. Bounded rotor loads and ideal pulse switches."""
from pathlib import Path
from fractions import Fraction as Q
from math import factorial
from itertools import product,permutations,combinations
from collections import Counter
import json,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from integral import (iv,I,B,S,step,span,N,band,fmt,join,contrast,same_time,seed,
                      H,dt,eta,eps,signal,reference,profiles,sensors,ref_sensors,BASE,ZERO)
from norm import scale
import spalten as graph

m,gamma,tau=Q("1e-10"),3,Q("1e-9")
P,F=4,566
contact=gamma*2*P
kick=contact*tau
rate=gamma*(1+1/m)
den=sum((rate*tau)**k/factorial(k) for k in range(51))
slip=(P+eta)/den+F/rate
heat=gamma/rate*((P+eta)**2/2+2*P*F*tau)
extra=2*slip+contact*Q("3e-7")


def solve(rhs,x,radii,rotors,measured):
    hist=[]
    total=None
    perturb=[band(0,kick) if j in measured else ZERO for j in range(len(x))]
    if measured==sensors:
        for j,r in [(23,'2e-5'),(26,'1e-5')]:
            perturb[j]=I(-iv(r).hi,0)*step
    for i in range(N):
        # Independently allow a full contact impulse in every step,
        # both at intermediate times and for the end state.
        w=list(map(I.__add__,x,perturb))
        box=[u+r for u,r in zip(x,radii,strict=True)]
        assert all(box[j].mag()<P*S for j in measured)
        field,loads=rhs(box)
        assert all((step*f).mag()+p.mag()<r.hi for f,p,r in zip(field,perturb,radii,strict=True))
        for _ in range(2):
            box=[u+span*f for u,f in zip(w,field,strict=True)]
            field,loads=rhs(box)
        assert all(y.mag()<(25000-contact)*S for y in loads)
        assert all(field[j].mag()<F*S for j in measured)
        for j in rotors:
            assert box[j].inside("9.94","10.001") and box[j+1].mag()<S
        tube=box+loads
        total=list(map(join,total,tube)) if total else tube
        hist.append((w,field,box))
        chords=[B(u,u+step*f) for u,f in zip(w,field,strict=True)]
        G,_=rhs(chords)
        x=[u+step*(g.mean() if isinstance(g,B) else g) for u,g in zip(w,G,strict=True)]
    return hist,total


def check_graph(tubes):
    cells=list(product(range(3),range(3,6)))
    mats={tuple(sum(p[i]+3==j for p in rounds) for i,j in cells)
          for rounds in product(permutations(range(3)),repeat=3)}
    keys={}
    counts=Counter()
    assert len(mats)==55
    for mat in sorted(mats):
        edges=[p for p,n in zip(cells,mat) for _ in range(n)]
        for idx in combinations(range(9),3):
            triple=tuple(edges[i] for i in idx)
            degree=Counter(u for pair in triple for u in pair)
            if degree[2] or degree[5]:
                continue
            key=tuple(degree[i] for i in range(6))
            ns=tuple(sorted(degree.values()))+(0,0)
            if key not in keys:
                ordered=list(triple)+[e for j,e in enumerate(edges) if j not in idx]
                keys[key]=graph.whole(ordered,tubes[ns])
            counts[len(set.intersection(*map(set,triple)))]+=1
    assert counts=={0:232,1:48,2:16} and len(keys)==16
    peak=max(Q(v['peak']) for v in keys.values())
    assert peak+contact<25000
    return dict(peak_plus_contact=fmt(iv(peak+contact))[1],counts=dict(counts),
                signatures=len(keys),matrices=len(mats))


def run():
    if not __debug__: raise SystemExit('Run without -O')
    assert slip<Q("2e-8") and heat<Q("8.01e-10")
    assert m*P<eta
    assert eps+P*H<Q(".041")
    assert eps+heat<1
    lag=Q('5e-8')
    omega_min,omega_max=Q("9.94"),Q("10.001")
    a=Q('0.05')
    psi=eps+H*eta+H**2*Q('1e-6')/2
    vpsi=eta+H*Q('1e-6')
    spring=Q('1e-4')*(eps+omega_max*H-Q('.075')+eps+a*psi)
    assert spring<Q('5e-6') and a*spring<Q('1e-6')
    assert omega_min-a*vpsi>0
    dmax=Q('1.5e-7')
    early=(Q('.075')-2*eps-a*psi)/omega_max
    late=(Q('.075')+2*eps+a*psi+dmax)/omega_min+lag
    shift=(2*eps+2*a*psi+Q('1e-7'))/omega_min+lag
    assert shift<Q('3e-7')
    assert Q('.00749')<early and late+tau<Q('.00755')
    margins=[1]*3
    tubes={}
    rad=[band(0,r) for r in [
        '.005','.003','.0003','.002','.001','.0003','.002','.001','.0003','.0003','.004',
        '.4','.25','.003','.15','.06','.001','.15','.30','.001','.005','1.5',
        '.001','.02','.001','.002','.30','.001']]
    pair=[band(0,eps),band(0,eta)]+(seed[3:11]+seed[14:])*2
    rr=[band(0,'.0001'),band(0,'.001')]+(rad[3:11]+rad[14:])*2
    other,ref=solve(reference,pair,rr,(19,22,41,44),ref_sensors)
    groups=[]
    for n,ns in enumerate(profiles()):
        total=None
        modes={}
        for drive in (0,-50,50,100,None):
            x=seed[:]
            if drive is not None:
                x[1],x[12]=BASE[1],ZERO
            hist,tube=solve(signal(ns,drive),x,rad,(23,26),sensors)
            assert len(tube)==41
            total=list(map(join,total,tube)) if total else tube
            windows=[I(iv('.00749').lo,iv('.00755').hi)]*2
            assert all(v.inside('.006818','.008334') for v in windows)
            raw,read,acc=zip(*(contrast(hist,other,j,k,windows[i//2])
                               for i,(j,k) in enumerate(zip(sensors,ref_sensors))))
            read=[v+band(0,extra) for v in read]
            for j,v in enumerate(read):
                _,a,b=scale(j)
                if drive==0:
                    margin=Q('0.995')*a*20*eta-Q(v.mag(),S)
                else:
                    polarity=(-1,1,-1)[j]*(-1 if drive==-50 or (drive is None and n==0) else 1)
                    margin=Q((polarity*v).lo,S)-Q('1.005')*b*20*eta
                assert margin>eps
                margins[j]=min(margins[j],margin)
            if drive!=0:
                sign=(1 if n else -1) if drive is None else (1 if drive>0 else -1)
                for i,(_,_,box) in enumerate(hist):
                    if i*dt>=H/2:
                        assert ((box[1]-BASE[1])*sign).lo>iv('.0005').hi
            if drive==50:
                prior=hist
            if drive==100:
                lower=[fmt(iv(Q(a)-2*extra))[0] for a in same_time(hist,prior,other)]
                assert all(Q(a)>0 for a in lower)

            tag='C' if drive is None else str(drive)
            modes[tag]=dict(read=list(map(fmt,read)),
                            end=list(map(fmt,windows)))
        tubes[ns]=[graph.I(*fmt(v)) for v in total]
        groups.append(dict(ns=ns,modes=modes,gap_lower=lower))
    return dict(contacts=6,profiles=groups,shift_upper=fmt(iv(shift))[1],
                spring_upper=fmt(iv(spring))[1],order=['W','Y','L'],
                margins=[fmt(iv(u))[0] for u in margins],graph=check_graph(tubes),
                speed_slip=fmt(iv(slip))[1],extra=fmt(iv(extra))[1],
                heat_per_probe=fmt(iv(heat))[1],max_six_heat=fmt(iv(6*heat))[1],
                max_six_K=fmt(iv(3*m*P**2))[1],momentum_bound=str(m*P),
                absolute_error=str(eta),velocity_equivalent_error=str(m*eta),
                direct_momentum_all_zero_possible=True)


if __name__=='__main__':
    print(json.dumps(run(),indent=2,sort_keys=True))
