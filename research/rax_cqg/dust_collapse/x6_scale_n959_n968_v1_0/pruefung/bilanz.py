# SPDX-License-Identifier: Apache-2.0
"""N917. Energy and momentum checks for three-stage nominal trials.
Heat lower bound for independently prepared comparison arms."""
import sys,json
from fractions import Fraction as Q
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from dritte import k,I,ev,solve,dt,polynomial,M,cases,starts,limits,zero
from taylor import pair,profiles

masses=[3,1,3000,3,1,3000,3,1,3000,3,1,1000,1000]
multiplicity=[3,1,3,1,3,1,3,1]
def sq(x):
    return k.I(0,x.mag()**2//k.D+1) if x.zero() else x*x

def evaluate(ns,x):
    h,z,v,u,w,s,r,y,g,f,l=x[:11]
    a,b,d=polynomial(ns)
    e,j,q=polynomial([i+1 for i in ns])
    mx=M+16*sq(h)
    mz=d+2*b*z+a*sq(z)-6*z*h+3*sq(h)
    mv=q+2*j*v+(e-3)*sq(v)+sq(v-z)-27*sq(v-h)
    mw=k.A+3*sq(w-u)-8*sq(w-z)
    ms=k.A+sq(s-w)-27*sq(s-u)
    my=k.A+3*sq(y-r)-8*sq(y-w)
    mg=k.A+sq(g-y)-27*sq(g-r)
    ml=k.A+3*sq(l-f)-8*sq(l-y)
    stem=-48*mx*h-mz*(b+(a-3)*z)-3*mv*(j+(e-3)*v)
    fz=-mz*(b+a*z-3*h)+3*mv*(v-z)-8*mw*(w-z)
    return [mx,mz,mv,mw,ms,my,mg,ml],stem,fz

def trial(ns,drive):
    rows,_,end=solve(ns,drive)
    base=evaluate(ns,starts)[0]
    J=G=W=loss=zero
    for row in rows:
        for n in range(4):
            t=k.I(I(n*dt/4).a,I((n+1)*dt/4).b)
            X=[ev(p,t) for p in row]
            _,stem,fz=evaluate(ns,X)
            control=zero if drive is None else 2*drive-fz
            J+=stem*(dt/4)
            G+=control*(dt/4)
            W+=control*X[12]*(dt/4)
            for i,j,o in [(15,18,22),(18,21,25)]:
                c,omega=X[o:o+2]
                a,b=X[i]-c,X[j]-c
                F=-160*a*omega
                assert (-a*X[i]+F*X[j]+(a-F)*c+160*a*b*omega+sq(a)).zero()
                loss+=sq(a)*(dt/4)
    cols=evaluate(ns,end)[0]
    dv=sum(n*(sq(x)-sq(y))*Q(1,4) for n,x,y in zip(multiplicity,cols,base,strict=True))
    v=end[11:22]+[end[22],end[25]]
    K=sum(m*sq(x)*Q(1,2) for m,x in zip(masses,v,strict=True))
    P=sum(m*x for m,x in zip(masses,v,strict=True))
    dr=(sq(end[23])+sq(end[26]))*Q(1,2)-100
    heat=end[24]+end[27]
    assert heat.a>0 and (loss-heat).zero() and (K+dr+dv+heat-W).zero() and (P-J-G).zero()
    if drive in (0,None):assert W.zero()
    return dict(heat=heat,kinetic=K,delta_rotor=dr,delta_potential=dv,work_control=W,
                momentum=P,impulse_stems=J,impulse_control=G)

def run():
    if not __debug__:raise SystemExit('Run without -O')
    B,_=pair()
    total=zero
    for row in B:
        for i,j in ((11,18),(14,21),(33,40),(36,43)):
            total+=sq(ev(row[i])-ev(row[j]))*dt
    assert total.a>0
    ref=trial(profiles[0],0)['heat']*2
    assert (total-ref).zero()
    out=[]
    for ns in profiles:
        line={}
        for mode in cases:
            x=trial(ns,mode)
            x['total_heat']=x['heat']+ref
            line['C' if mode is None else str(mode)]={n:limits(v,14) for n,v in x.items()}
        out.append(line)
    return dict(comparison_increment_all=limits(total,14),nominal=out)

if __name__=='__main__':print(json.dumps(run(),sort_keys=True,indent=2))
