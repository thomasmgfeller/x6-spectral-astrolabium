"""Validated flow for relative clock coordinates and the receiver oscillator."""
from intervall import I, ZERO, box

# State: driven minus freely coasting d=tau_b-tau_21 and a=tau_c-(tau_b+tau_21)/2,
# and the physical pointer q. Every position is followed by its velocity.
def feld(t, z, ursprung, puls, masse, mit_ruck=False):
    D,v,A,w,q,p=z
    if not puls:
        if mit_ruck:
            return ZERO,ZERO,-p
        return v,ZERO,w,ZERO,p,-q
    d0,vd0,a0,va0=ursprung
    d=d0+vd0*t+D
    a=a0+va0*t+A
    b=(a*d).scale(-2)
    rest=q-b
    if mit_ruck:
        dtempo=vd0+v
        atempo=va0+w
        btempo=(atempo*d+a*dtempo).scale(-2)
        rp=p-btempo
        return ((atempo*rest+a*rp).scale(-4,masse),
                (dtempo*rest+d*rp).scale(-3,masse),btempo-p.scale(2))
    return v,(a*rest).scale(-4,masse),w,(d*rest).scale(-3,masse),p,b-q.scale(2)


def schritt(t, z, h, ursprung, ein, m):
    zeit=t.hull(t+h)
    intervall=ZERO.hull(h)
    start=feld(t,z,ursprung,ein,m)
    tube=list(z)
    # Verify a Picard box for all intermediate times before using Taylor bounds.
    for _ in range(14):
        werte=feld(zeit,tube,ursprung,ein,m)
        bild=[alt+intervall*rate for alt,rate in zip(z,werte)]
        if all(a.contains(b) for a,b in zip(tube,bild)):
            break
        tube=[]
        for alt,b in zip(z,bild):
            band=alt.hull(b)
            rand=(band.hi-band.lo)//8+4
            tube.append(I(band.lo-rand,band.hi+rand))
    else:
        raise ArithmeticError("Keine validierte Schritteinschliessung")
    halb_h2=(h*h).scale(1,2)
    ruck=feld(zeit,tube,ursprung,ein,m,mit_ruck=True)
    neu=[]
    for i,j in zip((0,2,4),ruck):
        neu.extend((z[i]+h*z[i+1]+halb_h2*werte[i+1],
                    z[i+1]+h*start[i+1]+halb_h2*j))
    return tuple(neu),tuple(tube)


def rechnen(uhr21,delta,plan,masse,aktiv):
    from fractions import Fraction as F
    h=F(plan["schrittweite"])
    start_lesen=F(plan["puls_ende"])
    ende=F(plan["letzte_auslese"])
    n=int(ende/h)
    assert n*h==ende and int(start_lesen/h)*h==start_lesen
    # Both relative initial velocities have error at most 2*eps for arbitrary
    # individual errors of size eps. Their correlation is safely discarded.
    du=2*F(plan["initialfehler_tempo_je_uhr"])
    dq=F(plan["initialfehler_q_und_qtempo"])
    dv=box(-du,du)
    d0=box(delta)
    a0=box(1)-uhr21-d0.scale(1,2)
    basis=(d0,dv,a0,dv)
    z=(ZERO,ZERO,ZERO,ZERO,box(-dq,dq),box(-dq,dq))
    band=None
    maximum=[0]*5
    grenze_arm=None
    record=None
    for step in range(n):
        s=step*h
        z,tube=schritt(box(s),z,box(h),basis,aktiv and s<start_lesen,masse)
        D,_,A,_,q,_=tube
        zeit=box(s,s+h)
        d=d0+dv*zeit+D
        a=a0+dv*zeit+A
        arme=(a-d.scale(1,2)).hull(a+d.scale(1,2))
        grenze_arm=arme if grenze_arm is None else grenze_arm.hull(arme)
        abweichungen=[D,d-d0,(-A).scale(1,3)+D.scale(1,2),
                      (-A).scale(1,3)-D.scale(1,2),A.scale(2,3)]
        maximum=[max(m,v.magnitude()) for m,v in zip(maximum,abweichungen)]
        if s+h==start_lesen:
            record=z[4]
        if s>=start_lesen:
            band=q if band is None else band.hull(q)
    assert grenze_arm.lo>0
    return dict(q_start=record,q_ende=z[4],q_fenster=band,d_ende=z[0],
                maxima=maximum,arme=grenze_arm)
