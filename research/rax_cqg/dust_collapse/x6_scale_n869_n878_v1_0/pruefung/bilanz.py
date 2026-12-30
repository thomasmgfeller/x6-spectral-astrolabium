# SPDX-License-Identifier: Apache-2.0
"""N877. Mechanical balance for the split first stage, using N872 and adapting N867."""
import sys
from pathlib import Path
from fractions import Fraction as Q
import json
sys.path.insert(0, str(Path(__file__).resolve().parent))
import schieber as t
import kern as k

PROFILES = ((1,1,2,2,0,0),(1,2,3,0,0),(3,3,0,0))
STEPS = 80
DT = Q(1,100*STEPS)
SPAN = k.I(0,k.iv(DT).b)
R = list(map(Q,('.002','.001','.0002','.0002','.00001','.00002','.00002','.00002','.00001')))
M = 1000


def mass_terms(ns, pos):
    h,d,y,_,_,j,l,_,_ = pos
    z,w,v,u = t.Z+d,t.W+y,t.U+j,t.U+l
    a,b,c = t.polynomial(ns)
    _,_,mx,mz = t.forces((a,b,c),h,d)
    av,bv,cv = t.polynomial([i+1 for i in ns])
    mv = cv + 2*bv*v + (av-3)*v*v + (v-z)**2 - 27*(v-h)**2
    mw = k.A + 3*(w-u)**2 - 8*(w-z)**2
    # Net external stem force from the slopes of all stem-to-new interactions.
    gs = -48*mx*h - mz*(b+(a-3)*z) - 3*mv*(bv+(av-3)*v)
    return (mx,mz,mv,mw),gs


def sq(x):
    return k.I(0,(x*x).b) if x.zero() else x*x


def trace(ns, drive):
    pos = vel = [t.zero]*9
    m0,_ = mass_terms(ns,pos)
    work = iz = ist = iv = iu = t.zero
    data = {}
    for i in range(STEPS):
        box = [x+k.band(0,r) for x,r in zip(pos,R)]
        if drive==0:
            box[1] = box[4] = box[8] = t.zero
        acc,_ = t.field(ns,box,drive)
        assert all(v.mag()*DT + a.mag()*DT**2/2 < k.D*r for v,a,r in zip(vel,acc,R))
        def step(s):
            return [x+v*s+a*s*s*Q(1,2) for x,v,a in zip(pos,vel,acc)]
        for _ in range(2):
            tube = step(SPAN)
            acc,loads = t.field(ns,tube,drive)
        _,gs = mass_terms(ns,tube)
        rv,ru,gz,rz,_ = loads
        assert (gs-3*acc[0]-rz-3*rv-3*ru-acc[2]).zero()
        work += DT*gz*(vel[1]+SPAN*acc[1])
        iz += DT*gz
        ist += DT*gs
        iv += DT*3*rv
        iu += DT*3*ru
        pos = step(DT)
        vel = [v+a*DT for v,a in zip(vel,acc)]
        h,z,y,_,_,v,u,_,_ = vel
        m,_ = mass_terms(ns,pos)
        delta = sum(n*(x*x-x0*x0) for n,x,x0 in zip((3,1,3,1),m,m0))*Q(1,4)
        energy = (3*sq(h)+sq(z)+sq(y)+3*M*sq(v)+3*sq(u))*Q(1,2)
        momentum = 3*h+z+y+3*M*v+3*u
        assert (energy+delta-work).zero() and (momentum-iz-ist).zero()
        assert (3*M*v-iv).zero() and (3*u-iu).zero()
        if i+1 in (STEPS//2,STEPS):
            vals = dict(K=energy,delta_V=delta,work_Z=work,P=momentum,
                        imp_stems=ist,imp_Z=iz,imp_sliders=iv,imp_outputs=iu,
                        K_sliders=3*M*sq(v)*Q(1,2))
            data['start_window' if i+1==STEPS//2 else 'end'] = {key:t.limits(x) for key,x in vals.items()}
    setup = (3*m0[2]**2+m0[3]**2)*Q(1,4)-4*k.L*k.L/256
    assert energy.a>0 and iv.a>0 and ist.a>0
    return data,t.limits(setup)


def run():
    profiles = {}
    for i,ns in enumerate(PROFILES):
        out = {}
        for drive in t.cases:
            row,setup = trace(ns,drive)
            out['C' if drive is None else str(drive)] = row
            assert setup==out.setdefault('setup_208_to_212',setup)
        profiles[str(i)] = out
    return dict(steps=STEPS,profiles=profiles)


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Run without -O')
    print(json.dumps(run(),indent=2,sort_keys=True))
