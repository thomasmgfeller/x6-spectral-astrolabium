"""Validated matched-port measurement on the three-clock effective preparation."""
from fractions import Fraction as F
from intervall import I, ZERO, GRID, box


def betrag(x):
    return F(x.magnitude(), GRID)


def raten(s,z,initial,an,m,port,einfall):
    D,v,A,w,q,p=z
    d0,vd,a0,va=initial
    d=d0+vd*s+D
    a=a0+va*s+A
    B=(a*d).scale(-2)
    zug=q-B if an else ZERO
    return (v,(a*zug).scale(-4,m),w,(d*zug).scale(-3,m),p,
            -q-zug+(einfall-p.scale(1,2) if port else ZERO))


def schritt(z,s,h,initial,an,m,port,einfall):
    t=s.hull(s+h)
    tau=ZERO.hull(h)
    tube=z
    for _ in range(16):
        rates=raten(t,tube,initial,an,m,port,einfall)
        proposal=tuple(x+tau*f for x,f in zip(z,rates))
        if all(o.contains(n) for o,n in zip(tube,proposal)):
            break
        ext=[]
        for x,y in zip(z,proposal):
            hull=x.hull(y)
            margin=(hull.hi-hull.lo)//8+4
            ext.append(I(hull.lo-margin,hull.hi+margin))
        tube=tuple(ext)
    else:
        raise ArithmeticError("Picard-Einschliessung fehlt")
    # Intervals for the integral of a bounded RHS, including varying port input.
    # Use second-order position bounds and first-order velocity bounds.
    neu=[]
    for i in (0,2,4):
        neu.extend([z[i]+h*z[i+1]+(h*h).scale(1,2)*rates[i+1],
                    z[i+1]+h*rates[i+1]])
    return tuple(neu),tube


def puls(uhr,delta,m,plan):
    h=F(plan["h"]); grenze=F(plan["pulsende"]); ende=F(plan["beobachtungsende"])
    assert grenze/h==int(grenze/h) and ende/h==int(ende/h)
    qfehler=F(plan["fehler_q0_v0"]); temp=2*F(plan["fehler_tempo_je_uhr"])
    u=F(plan["eingang_max"])
    q0=box(-qfehler,qfehler); drift=box(-temp,temp)
    basis=(box(delta),drift,box(1)-uhr-box(delta).scale(1,2),drift)
    mit=ohne=(ZERO,ZERO,ZERO,ZERO,q0,q0)
    grenzen={"gesamt_gegen_freie_uhren":F(0),"port_gegen_selben_puls_ohne_port":F(0),
             "b_gegen_freie_uhr":F(0),"21_gegen_freie_uhr":F(0),"c_gegen_freie_uhr":F(0)}
    for j in range(int(ende/h)):
        s=j*h
        mit,tm=schritt(mit,box(s),box(h),basis,s<grenze,m,True,box(-u,u))
        ohne,to=schritt(ohne,box(s),box(h),basis,s<grenze,m,False,ZERO)
        D,v,A,w,q,p=tm
        zeit=box(s,s+h)
        a=basis[2]+drift*zeit+A
        d=basis[0]+drift*zeit+D
        assert (a+d.scale(1,2)).lo>0 and (a-d.scale(1,2)).lo>0
        werte=(D,D-to[0],(-A).scale(1,3)+D.scale(1,2),
               (-A).scale(1,3)-D.scale(1,2),A.scale(2,3))
        for key,wert in zip(grenzen,werte):
            grenzen[key]=max(grenzen[key],betrag(wert))
        if s+h==grenze:
            zeiger=mit[4]
            paket=zeiger-q0-box(-u*grenze,u*grenze)
    return paket,zeiger,mit[0],grenzen


def nominal(uhr,delta,m):
    """Independent three-clock integration, wave quadrature and dissipated energy."""
    import numpy as np
    from scipy.integrate import solve_ivp
    def energie(y,g):
        a,b,c,q,pa,pb,pc,p=y[:8]
        B=(c-b)**2-(c-a)**2
        return (m*(pa**2+pb**2+pc**2)+p*p+q*q+g*(q-B)**2)/2
    y=np.array([uhr,uhr+delta,1.,0.,0.,0.,0.,0.,0.,0.])
    drift=0.
    for von,bis,g in [(0.,1.,1),(1.,1.25,0)]:
        def rhs(s,y):
            a,b,c,q,va,vb,vc,p=y[:8]
            rb,ra=c-b,c-a
            B=rb**2-ra**2
            f=g*(q-B)
            return [va,vb,vc,p,2*f*ra/m,-2*f*rb/m,2*f*(rb-ra)/m,
                    -q-f-p/2,p,p*p/2]
        e0=energie(y,g)+y[9]
        z=solve_ivp(rhs,(von,bis),y,method="DOP853",atol=1e-15,rtol=1e-12,max_step=1/32)
        assert z.success
        for yz in z.y.T:
            drift=max(drift,abs(energie(yz,g)+yz[9]-e0))
            assert abs(sum(yz[4:7]))<1e-12
        y=z.y[:,-1]
        if g==1:
            paket=y[8]
            assert abs(paket-y[3])<1e-14
    assert drift<1e-16
    return float(paket),float(y[1]-y[0]-delta),float(drift)
