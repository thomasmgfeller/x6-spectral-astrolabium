# SPDX-License-Identifier: Apache-2.0
"""N856–857. Conditional extension test and auxiliary balance after N853."""
from pathlib import Path
import sys
import json
import copy
from fractions import Fraction as Q
from collections import Counter
from itertools import combinations

sys.path.insert(0,str(Path(__file__).resolve().parent))
import zeit as t
import kern as k

zero=k.iv(0)
x=k.iv('0.55')


def box(pair):
    return k.I(k.iv(pair[0]).a,k.iv(pair[1]).b)


def probe(ns,h,d):
    # Shift every old Z layer by one. Only Z is a direct parent of W.
    a,b,c=t.polynomial([n+1 for n in ns])
    gap=x-Q(1,2)-d
    assert gap.a>0
    m=c+2*b*x+(a-3)*x*x+gap*gap-27*(x-h)**2
    f=b+(a-3)*x+gap-27*(x-h)
    assert m.inside(0,k.L)
    return m,-m*f,m*gap,m+2*gap*f


def added(m):
    return m*m*Q(1,4)-k.iv(k.L**2/256)


def balance(ns):
    abc=t.polynomial(ns)
    data,(H,_,D)=t.enclose(ns)
    dt=Q(1,1000)
    m0=t.forces(abc,zero,zero)[3]
    v=u=zero
    result={}
    for i,step in enumerate(data['steps']):
        h,d=box(step['h']),box(step['delta'])
        ax,az,mx,m=t.forces(abc,h,d)
        tau=k.I(0,k.iv(dt).b)
        V,U=v+tau*ax,u+tau*az
        v,u=v+dt*ax,u+dt*az
        kinetic=(3*V**2+U**2)*Q(1,2)
        delta_potential=(3*(mx**2-t.M**2)+m**2-m0**2)*Q(1,4)
        assert (kinetic+delta_potential).zero()
        if i>=5:
            assert kinetic.a>0
            for name,r in [('kinetic',kinetic),('support_impulse',3*V+U),
                           ('support_force',3*ax+az)]:
                result[name]=t.hull(result.get(name,r),r)
    mw,aw,kick,slope=probe(ns,H,t.hull(zero,D))
    assert slope.a>0
    _,reference,_,_=probe(ns,zero,zero)
    mw,aw,kick,_=probe(ns,H,D)
    result.update(RW=aw,mW=mw,dRZ=kick,dRW_dtZ=slope,add_W=added(mw))
    return dict(window={name:t.limits(v,6) for name,v in result.items()},
                RW_at_unmoved_start=reference.dec(6),
                add_Z=added(m0).dec(6),kinetic_end=t.limits((3*v**2+u**2)*Q(1,2),6)), (H,D,mw,aw,kick)


def graph(m,sel,tube):
    H,D,mw,aw,kick=tube
    o=copy.copy(t.template)
    for name in ('t','past','R','names','w','warn'):
        setattr(o,name,getattr(t.template,name).copy())
    p=[i for side in o.pins for i in side[1:]]
    for j,(l,r) in enumerate(m):
        o.add('X',t.T+H if j in sel else t.T,[p[l],p[r]],late=True,bridge=True)
    z=o.add('Z',t.T+Q(1,2)+D,[198+i for i in sel]+[p[i] for i in t.extra],late=True,bridge=True)
    old=o.R[z]
    w=o.add('W',t.T+x,[z],late=True,bridge=True)
    assert w==208 and (o.w[w]*k.L-mw).zero()
    assert (o.R[w]-aw).zero() and (o.R[z]-old-kick).zero()
    assert all(o.R[i] is t.template.R[i] for i in (98,197))
    o.check()
    assert o.peak()[1].mag()<25000*k.D
    return (o.peak()[1].mag()+k.D-1)//k.D


def run():
    result,tubes,counts={},{},Counter()
    for m in sorted(t.tables()):
        for sel in combinations(range(9),3):
            mult=Counter(i for j in sel for i in m[j])
            if any(mult[i] for i in t.extra):
                continue
            ns=tuple(sorted(mult.values()))+(0,0)
            s=str(ns.count(3))
            if ns not in tubes:
                result[s],tubes[ns]=balance(ns)
            r=result[s]
            r['peak_upper']=max(r.get('peak_upper',0),graph(m,sel,tubes[ns]))
            counts[s]+=1
    assert counts=={'0':232,'1':48,'2':16}
    for i,j in [('0','1'),('1','2')]:
        assert Q(result[i]['window']['RW'][1])<Q(result[j]['window']['RW'][0])
        assert Q(result[i]['RW_at_unmoved_start'])<Q(result[j]['RW_at_unmoved_start'])
    return dict(profiles=result,counts=dict(counts))


if __name__=='__main__':
    print(json.dumps(run(),sort_keys=True,indent=2))
