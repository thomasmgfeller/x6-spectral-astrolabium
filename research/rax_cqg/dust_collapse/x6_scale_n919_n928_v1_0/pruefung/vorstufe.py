# SPDX-License-Identifier: Apache-2.0
"""N922. Interval Taylor steps plus first-exit bounds on load perturbations."""
import sys,json
from pathlib import Path
from fractions import Fraction as Q
from math import factorial
from collections import Counter
from itertools import combinations
sys.path.insert(0,str(Path(__file__).resolve().parent))
from dritte import series, rad, I, k, zero, ev, add, limits, tables, extra, cases
from taylor import prep, jets, profiles, fmt, join
from norm import scale
from graph import replay

H=Q('.01')
N=16
dt=H/N
span=k.I(0,I(dt).b)
eps,eta=Q('1e-6'),Q('1e-5')
pulse=Q('1e-9')
lower,upper=Q('.00749'),Q('.00755')
eta_r=Q('2e-5'),Q('1e-5')
speed_min,speed_max=Q('9.94'),Q('10.001')
D=k.D
def sym(i):
    return k.I(-i,i)

class Dual(k.I):
    """Separate value and directional derivative intervals. Subclass for right dispatch."""
    def __init__(self,v,d):
        super().__init__(v.a,v.b)
        self.v,self.d=v,d
    @staticmethod
    def lift(x):
        return x if isinstance(x,Dual) else Dual(I(x),zero)
    def __add__(self,x):
        y=Dual.lift(x)
        return Dual(self.v+y.v,self.d+y.d)
    __radd__=__add__
    def __neg__(self):
        return Dual(-self.v,-self.d)
    def __sub__(self,x):
        return self+(-x)
    def __rsub__(self,x):
        return (-self)+x
    def __mul__(self,x):
        y=Dual.lift(x)
        return Dual(self.v*y.v,self.d*y.v+self.v*y.d)
    __rmul__=__mul__

def shoulder(model,box,kicks):
    # Both trajectories stay in box. For |dx|<=r the vector J(box) dx
    # encloses F(x_loaded)-F(x_unloaded) by the mean value theorem.
    if not any(kicks):
        return [zero]*len(box)
    pad=D//10**26
    r=[u+pad for u in kicks]
    for _ in range(32):
        inp=[Dual(x,sym(d)) for x,d in zip(box,r,strict=True)]
        rows,_=model(inp,1)
        corrected=[]
        for i,(row,v) in enumerate(zip(rows,kicks,strict=True)):
            f=row[1]
            if not isinstance(f,Dual):
                # Only prescribed Z acceleration can be independent of state.
                assert len(rows)==28 and i==12
                derivative=0
            else:
                derivative=f.d.mag()
            corrected.append(v-(-derivative*dt.numerator//dt.denominator))
        if all(a<b for a,b in zip(corrected,r,strict=True)):
            return list(map(sym,r))
        r=[x+x//20+pad for x in corrected]
    raise AssertionError("perturbation cap")

def solve(ns=None,drive=0):
    signal=ns is not None
    if signal:
        state=prep(drive)
        radius=rad
        def model(box,n):
            return series(box,ns,drive,n)
        measured=(15,18,21)
        rotors=(23,26)
    else:
        state=[k.band(0,eps),k.band(0,eta)]+(prep(0)[3:11]+prep(0)[14:])*2
        radius=[Q('.0001'),Q('.001')]+(rad[3:11]+rad[14:])*2
        model=jets
        measured=(11,14,17)
        rotors=(19,22,41,44)
    history=[]
    total=None
    for i in range(N):
        kicks=[0]*len(state)
        if signal:
            for j,u in zip(rotors,eta_r,strict=True):
                kicks[j]=I(u*dt).b
        # Overestimate every subinterval by a full pulse, independently.
        for j in measured:kicks[j]=I(24*pulse).b
        box=[x+k.band(0,t) for x,t in zip(state,radius,strict=True)]
        broad,_=model(box,8)
        assert all(box[j].mag()<4*D for j in measured)
        assert all(a[1].mag()*dt+u<t*D for a,u,t in zip(broad,kicks,radius,strict=True))
        R=shoulder(model,box,kicks)
        fine,_=model(state,7)
        # Taylor expansion of the unforced reference trajectory ONLY.
        # The non-smooth load error r encloses the full step and all prefixes.
        rows=[[a[0]+r]+a[1:]+[b[8]] for a,b,r in zip(fine,broad,R,strict=True)]
        tube=[ev(row,span) for row in rows]
        f,loads=model(tube,1)
        assert all(f[j][1].mag()<566*D and tube[j].mag()<4*D for j in measured)
        assert all(tube[j].inside(speed_min,speed_max) and tube[j+1].mag()<D for j in rotors)
        assert all(y.mag()<(25000-25)*D for y in loads)
        if not signal:
            assert (loads[0]-loads[32]).mag()<25000*D
            for j,h in ((2,0),(24,32)):
                assert all(x.inside(68,69) for x in loads[h+19:h+24])
                assert all(x.a>0 for x in loads[h+24:h+32])
                assert (tube[j+4]-tube[j+2]).a>0 and (tube[j+7]-tube[j+5]).a>0
        total=join(total,tube+loads)
        state=[ev(row,I(dt)) for row in rows]
        history.append(rows)
    return history,total

def geometry(tubes):
    counts=Counter()
    lo,hi,peak=D,0,Q(0)
    ms=set(tables())
    assert len(ms)==55
    for m in sorted(ms):
        for sel in combinations(range(9),3):
            mult=Counter(j for i in sel for j in m[i])
            if any(mult[u] for u in extra):continue
            ns=tuple(sorted(mult.values()))+(0,0)
            code,tube=tubes[ns]
            assert code==len(set.intersection(*(set(m[j]) for j in sel)))
            _,force,a,b=replay(m,sel,(tube,None))
            counts[code]+=1
            peak=max(peak,*map(lambda x:abs(Q(x)),force))
            lo,hi=min(lo,a),max(hi,b)
    assert counts=={0:232,1:48,2:16} and 0<lo<=hi<D and peak+24<25000
    return dict(weights=limits(k.I(lo,hi),15),counts=dict(counts),
                peak_plus_contact=limits(I(peak+24),8)[1],matrices=len(ms))

def localwindow():
    for i in range(N):
        left=max(0,lower-i*dt)
        right=min(dt,upper-i*dt)
        if left<=right:
            yield i,k.I(I(left).a,I(right).b)

def budget():
    tilt=Q('.05')
    motion=eps+H*(eta+Q('1e-6')*H)
    spring=Q('1e-4')*(speed_max*H-Q('.075')+2*eps+tilt*motion)
    assert tilt*spring<Q('1e-6')
    assert 4*spring<eta_r[0] and 2*spring<eta_r[1]
    assert speed_min-tilt*(eta+Q('1e-6')*H)>0
    earliest=(Q('.075')-2*eps-tilt*motion)/speed_max
    latest=(Q('.075')+2*eps+tilt*motion+Q('1.5e-7'))/speed_min+Q('5e-8')+pulse
    delta=(2*eps+2*tilt*motion+Q('1e-7'))/speed_min+Q('5e-8')
    assert lower<earliest<latest<upper and delta<Q('3e-7')
    rate=3*(10**10+1)
    slip=(4+eta)/sum((rate*pulse)**j/factorial(j) for j in range(40))+Q(566,rate)
    assert slip<Q('2e-8')
    heat=Q(3,rate)*((4+eta)**2/2+8*566*pulse)
    assert heat<Q('8.01e-10') and heat+eps<1
    assert eps+4*H<Q('.041') and 4*Q('1e-10')<eta
    assert Q('.006818')<lower and upper<Q('.008334')
    # Y probes before arming, freely drifting after their own pulses.
    position=2*(eps+H*eta)+8*pulse+4*Q('3e-7')+Q('.025')*Q('5e-8')
    assert position<=Q('3.40925e-6')
    return dict(Y_position_max=limits(I(position),15)[1],shift_max=limits(I(delta),15)[1],spring_max=limits(I(spring),15)[1],
                window=limits(k.I(I(earliest).a,I(latest).b),15),
                slip_max=limits(I(slip),15)[1],heat_max=limits(I(heat),15)[1])

def run():
    if not __debug__:raise SystemExit('Assertions required')
    timing=budget()
    base,ref=solve()
    # Indices 52,55,58 are plus-arm accelerations without probe forces.
    errors=[Q('2.003e-5')+2*Q('2e-8')+Q('3e-7')*(24+Q(ref[j].mag(),D)) for j in (52,55,58)]
    data=[]
    tubes={}
    margins=[Q(1)]*3
    for code,ns in enumerate(profiles):
        total=None
        modes={}
        for d in cases:
            rows,tube=solve(ns,d)
            total=join(total,tube)
            polarity=(-1 if d==-50 or (d is None and code==0) else 1)
            if d!=0:
                for step in rows[N//2:]:
                    assert ((ev(step[1],span)-I('.5'))*polarity).a>I('.0005').b
            read=[]
            gap=[]
            for j,(x,y,s) in enumerate(zip((15,18,21),(11,14,17),(-1,1,-1),strict=True)):
                values=[]
                dist=[]
                for i,t in localwindow():
                    v=add(rows[i][x],base[i][y],-1)
                    values.append(ev(v,t))
                    if d==100:
                        comp=add(small[i][x],base[i][y],-1)
                        dist.append((s*ev(add(v,comp,-1),t)).a)
                v=k.I(min(u.a for u in values),max(u.b for u in values))+k.band(0,errors[j])
                read.append(v)
                _,lo,hi=scale(j)
                margin=199*eps*lo-Q(v.mag(),D) if d==0 else Q((v*s*polarity).a,D)-201*eps*hi
                assert margin>eps,(code,d,j,limits(v,15))
                margins[j]=min(margins[j],margin)
                if d==100:
                    gap.append(limits(I(Q(min(dist),D)-2*errors[j]),15)[0])
                    assert Q(gap[-1])>0
            if d==50:small=rows
            if d==100:distances=gap
            v=read[1]
            if d==0:assert v.mag()<I('.00096').a,limits(v,15)
            else:assert (polarity*v).inside('.0093','.025'),limits(v,15)
            modes['C' if d is None else str(d)]=dict(read=fmt(read))
        data.append(dict(ns=ns,modes=modes,gap_lower=distances,tube=fmt(total)))
        tubes[ns]=(code,total)
    return dict(profiles=data,reference=fmt(ref),graph=geometry(tubes),
                margins=[limits(I(u),15)[0] for u in margins],timing=timing)

if __name__=='__main__':
    print(json.dumps(run(),indent=2,sort_keys=True))
