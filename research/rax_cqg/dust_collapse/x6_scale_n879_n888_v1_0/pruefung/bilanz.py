# SPDX-License-Identifier: Apache-2.0
"""N887. Energy, power, displacements and impulses in the nominal N883 system."""
import sys
from fractions import Fraction as Q
import json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import motor as m
import kern as k
import dritte as d3

PROFILES = ((1,1,2,2,0,0),(1,2,3,0,0),(3,3,0,0))
MASS = (3,1,3000,3,1,3000,3,1,1000)
COUNTS = (3,1,3,1,3,1)
SPLIT = 8
DT = m.dt/SPLIT


def square(x):
    return k.I(0,(x*x).b) if x.zero() else x*x


def columns(ns, row):
    h,z,v,u,w,s,r,y = row[:8]
    a,b,d = m.polynomial(ns)
    f,g,j = m.polynomial([n+1 for n in ns])
    mx = m.M+16*square(h)
    mz = d+2*b*z+a*square(z)-6*z*h+3*square(h)
    mv = j+2*g*v+(f-3)*square(v)+square(v-z)-27*square(v-h)
    mw = k.A+3*square(w-u)-8*square(w-z)
    ms = k.A+square(s-w)-27*square(s-u)
    my = k.A+3*square(y-r)-8*square(y-w)
    gs = -48*mx*h-mz*(b+(a-3)*z)-3*mv*(g+(f-3)*v)
    rz = -mz*(b+a*z-3*h)+3*mv*(v-z)-8*mw*(w-z)
    return (mx,mz,mv,mw,ms,my),gs,rz


def rates(ns, drive, x):
    _,gs,rz = columns(ns,x)
    gz = 2*drive-rz if drive is not None else m.zero
    pz,pw,py,c,om = (x[i] for i in (9,12,15,16,17))
    a,b = pw-c,py-c
    gw,gy = -a,-160*a*om
    gc = -gw-gy
    d = dict(imp_stems=gs,imp_Z=gz,imp_GW=gw,imp_GY=gy,imp_counter=gc,
             spin=160*a*b,work_Z=gz*pz,work_GW=gw*pw,work_GY=gy*py,
             work_counter=gc*c,work_rotor=160*a*b*om,heat=square(a),
             displacement=c,angle=om)
    assert sum(d[n] for n in ('work_GW','work_GY','work_counter','work_rotor','heat')).zero()
    return d


def fmt(d):
    return {key:m.limits(x,12) for key,x in d.items()}


def trace(ns, drive):
    tubes,_,end = m.solve(ns,drive)
    base,_,_ = columns(ns,m.starts)
    sums,extrema,out = {},{},{}
    for i,rows in enumerate(tubes,1):
        for j in range(SPLIT):
            t = k.I(k.iv(j*DT).a,k.iv((j+1)*DT).b)
            box = [m.ev(p,t) for p in rows]
            for key,bound in rates(ns,drive,box).items():
                extrema[key] = m.hull(extrema.get(key,bound),bound)
                sums[key] = sums.get(key,m.zero)+DT*bound
        x = [m.ev(p,k.iv(m.dt)) for p in rows]
        mass,_,_ = columns(ns,x)
        dv = sum(n*(square(u)-square(v)) for n,u,v in zip(COUNTS,mass,base,strict=True))*Q(1,4)
        velocities = x[8:17]
        kinetic = [n*square(v)*Q(1,2) for n,v in zip(MASS,velocities,strict=True)]
        moments = [n*v for n,v in zip(MASS,velocities,strict=True)]
        K,P = sum(kinetic),sum(moments)
        rotor = square(x[17])*Q(1,2)-50
        heat = x[18]
        checks = (K+dv+rotor+heat-sums['work_Z'],P-sums['imp_stems']-sums['imp_Z'],
                  moments[8]-sums['imp_counter'],x[17]-10-sums['spin'],
                  kinetic[8]-sums['work_counter'],rotor-sums['work_rotor'],heat-sums['heat'],
                  sums['imp_GW']+sums['imp_GY']+moments[8],
                  sums['work_GW']+sums['work_GY']+kinetic[8]+rotor+heat)
        assert all(b.zero() for b in checks)
        if i in (m.N//2,m.N):
            assert K.a>0 and P.a>0 and heat.a>0 and rotor.a>0
            if drive is None or drive==0:
                assert sums['work_Z'].zero()
            if drive is None:
                assert sums['work_GY'].b<0
            status = dict(K=K,P=P,delta_V=dv,delta_Erot=rotor,Q=heat,
                          P_sliders=moments[2]+moments[5],P_counter=moments[8],
                          K_sliders=kinetic[2]+kinetic[5],K_counter=kinetic[8],
                          reset_work_ideal=-dv-K-rotor,
                          **sums)
            out['end' if i==m.N else 'start_window'] = fmt(status)
    assert all((a-b).zero() for a,b in zip(x,end,strict=True))
    out['rate_ranges'] = fmt(extrema)
    return out


def third(ns,drive):
    # Separate end balance for N886. No external Z-work in either mode.
    assert drive in (None,0)
    tubes,_,x = d3.solve(ns,drive)
    assert d3.dt==m.dt and d3.N==m.N
    impulses = m.zero
    for rows in tubes:
        t = [d3.ev(a) for a in rows]
        _,gs,rz = columns(ns,t)
        impulses += d3.dt*(gs if drive is None else gs-rz)
    def potential(row):
        y,r = row[7],row[6]
        g,f,l = row[8:11]
        mg = k.A+square(g-y)-27*square(g-r)
        ml = k.A+3*square(l-f)-8*square(l-y)
        all_m = columns(ns,row)[0]+(mg,ml)
        return sum(n*square(t) for n,t in zip(COUNTS+(3,1),all_m,strict=True))*Q(1,4)
    dv = potential(x)-potential(d3.starts)
    velocities = x[11:22]+[x[22],x[25]]
    masses = MASS[:8]+(3000,3,1,1000,1000)
    kinetic = sum(n*square(v) for n,v in zip(masses,velocities,strict=True))*Q(1,2)
    impulse = sum(n*v for n,v in zip(masses,velocities,strict=True))
    r1,r2 = (square(x[i])*Q(1,2)-50 for i in (23,26))
    q1,q2 = x[24],x[27]
    assert (impulse-impulses).zero()
    assert (kinetic+dv+r1+r2+q1+q2).zero()
    assert q1.a>0 and q2.a>0
    return fmt(dict(P=impulse,external_impulse=impulses,K=kinetic,delta_V=dv,
                    delta_Erot1=r1,delta_Erot2=r2,Q1=q1,Q2=q2))


def run():
    data = {}
    for i,ns in enumerate(PROFILES):
        data[str(i)] = {('C' if beta is None else str(beta)):trace(ns,beta) for beta in m.cases}
    s,y = columns(PROFILES[0],m.starts)[0][-2:]
    setup = (3*s*s+y*y)*Q(1,4)-4*k.L*k.L/256
    assert len({tuple(d['0']['end']['Q']) for d in data.values()})==1
    third_end = {str(i):{'C':third(ns,None),'0':third(ns,0)} for i,ns in enumerate(PROFILES)}
    return dict(profiles=data,third_end=third_end,steps=m.N,substeps=SPLIT,
                setup_212_to_216_potential=m.limits(setup,12),
                setup_216_to_active_rotor=50)


if __name__=='__main__':
    print(json.dumps(run(),indent=2,sort_keys=True))
