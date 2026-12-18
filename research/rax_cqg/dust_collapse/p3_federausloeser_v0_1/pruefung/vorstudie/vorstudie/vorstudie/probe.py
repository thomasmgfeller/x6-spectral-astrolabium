# SPDX-License-Identifier: Apache-2.0
"""Separate Gleitkommaprobe für zwei Übergaben im selben offenen Kontakt.

Ausschliesslich frühere Eingangsdaten aus #556. Die Intervallmitten sind
Rechenpunkte, keine Behauptung über eine bestimmte frühere Lastfolge.
Der Vorrat folgt aus dem Drehmoment. Die Energiebilanz wird nur geprüft.
"""
from pathlib import Path
from math import sqrt,fsum,pi
from importlib.util import spec_from_file_location,module_from_spec
import sys

V=Path(__file__).resolve().parent/'vorstudie'
if not (V/'lauf.py').is_file():
    V=V.parent/'X6_Schaltung'
sys.path.insert(0,str(V))
spec=spec_from_file_location('vorlauf556',V/'lauf.py')
alt=module_from_spec(spec)
spec.loader.exec_module(alt)
B=alt.B
S=alt.S.mid()/B

def mid(x):
    return x.mid()/B

def punkt(c):
    # Dieselbe Wahl jeder elementaren Eingangsgrösse für beide Zyklen.
    t={a:alt.pt(c.time.mid()-r.mid()) for a,r in zip(c.labels,c.r,strict=True)}
    coeff={i:round(mid(v)) for i,v in zip(c.labels,c.c,strict=True)}
    bank={a:alt.pt(v.mid()) for a,v in c.P.items()}
    z=alt.Zelle(t,alt.pt(c.u.mid()),alt.pt(c.k.mid()),alt.pt(c.H.mid()),bank,coeff)
    for x,y in ((z.A,c.A),(z.D,c.D)):
        assert x.meet(y) is not None
    return z

def profil(phase,x):
    # s, h, g und ihre Ableitungen nach dem Vorratswinkel.
    b=64*(x*(1-x))**3
    db=192*(x*(1-x))**2*(1-2*x)
    if phase==1:
        return 1.,0.,b,0.,0.,db
    y=x if phase==0 else 1-x
    s=y**3*(10+y*(-15+6*y))
    ds=30*(y*(1-y))**2
    return s,b,0.,ds if phase==0 else -ds,db,0.

def hub(c,doc,factor,n):
    k,H,u=map(mid,(c.k,c.H,c.u))
    L=factor*H
    P={a:mid(x) for a,x in c.P.items()}
    p0=P['u10']
    qalt=fsum(mid(alt.read(r['C'])) for r in doc['Reihe'])/16
    e0=fsum(x*x for x in P.values())/2
    V0=64-qalt-e0
    x0,free,_=c.frei()
    assert free['abstand'].a>0
    box,_=c.kontraktion(factor)
    end=c.fest(alt.ONE,alt.ZERO,factor,box,14)
    xstart=tuple(map(mid,x0))
    A,D,a=map(mid,(c.A,c.D,c.a))
    edges=[(mid(b),mid(y),mid(z),j==10)
           for b,y,z,j in zip(c.c,c.r,c.Pt,c.labels,strict=True)]
    # Momente für die wiederholte Auswertung der drei stationären Zeilen
    # aus #556. Die Zeitrotoren ändern ihre kanonischen Impulse nicht.
    c10=mid(c.c[c.i])
    P10=mid(c.Pt[c.i])
    rmin=min(r for C,r,t,o in edges)
    cp=fsum(C*t for C,r,t,o in edges)
    crp=fsum(C*r*t for C,r,t,o in edges)
    cc=fsum(C*C for C,r,t,o in edges)
    ccr=fsum(C*C*r for C,r,t,o in edges)
    ccrr=fsum((C*r)**2 for C,r,t,o in edges)

    def feld(s,h,Pm):
        ss=s*s
        z=ss+h/(2*H)
        invp=1/(1-k*(ss+z)/L)
        invm=1/(1+(2*ss*H+h/2)/L)
        p,b,m=xstart
        for _ in range(18):
            U=u+m/H
            d=1+U-p/k
            v=U-b/k
            w=S*(1+v)
            P1=A+a*d
            P2=D+d*(2*A+a*d)
            e=p-w*P1
            t0=s*cp+ss*(c10*p+a*e)-z*w*(cc*d+ccr)
            t1=s*(cp*d+crp)+ss*(c10*p*d+P1*e)-z*w*(ccrr+d*(cc*d+2*ccr))
            base=w*(P1+t0/L)
            pn=(base+k*(s*P10-ss*w*(c10*d+P1))/L)*invp
            bn=S*((19+P2)/2+t1/L)
            mn=(base+bn-s*H*(Pm-P['u*'])/L)*invm
            if max(abs(pn-p),abs(bn-b),abs(mn-m))<2.e-14:
                break
            p,b,m=pn,bn,mn
        else:
            raise ArithmeticError('Felditeration')
        assert d+rmin>0 and 0<w<1
        # Die zeitlichen Einzelkontakte und der Zeitgegenrotor.
        C=(w*w*(ccrr+d*(cc*d+2*ccr))+p*p+m*m)/(4*H)
        proj=-w*(cp*d+crp)+p*P10+m*(Pm-P['u*'])
        norm=4*H*C-2*c10*w*d*p+e*e+m*m
        return p,b,m,d,v,U,w,C,proj+s*norm

    # Die Lösung am Ende des ersten Anstiegs muss im unabhängigen
    # Festpunktintervall bei noch unverändertem Materialimpuls liegen.
    for y,x in zip(feld(1.,0.,p0)[:3],end,strict=True):
        assert x.a/B-2.e-12<=y<=x.b/B+2.e-12

    def rhs(phase,x,state):
        Pm,r,Vorrat,Q,t=state
        s,h,g,ds,dh,dg=profil(phase,x)
        p,b,m,d,v,U,w,C,proj=feld(s,h,Pm)
        assert Vorrat>1
        dt=1/sqrt(2*Vorrat)
        diff=r-(Pm+s*m)
        if phase==1:
            assert diff>0
        dP=4*g*max(0.,diff)*dt
        loss=(abs(ds)+C*max(-dh,0.)+abs(dg))/16
        # d(q²/2)/dphi = qdot. Die viskose Arbeit kommt von den beiden
        # Rotoren und darf dem Schwungrad nicht nochmals entzogen werden.
        dV=-ds*proj-(1+C)*dh-dg-loss
        return dP,-dP,dV,loss+diff*dP,dt

    def wirkung(d,v,U):
        return (-S*(1+v)*(19+fsum(z*(d+r)**2 for z,r,t,o in edges))
                +H*(U-u)**2-k*((U+1-d)**2+(U-v)**2))/2
    G0=wirkung(*map(mid,(free['d'],free['v'],free['U'])))

    def pruefe(phase,x,state):
        Pm,r,Vorrat,Q,t=state
        s,h,g,ds,dh,dg=profil(phase,x)
        p,b,m,d,v,U,w,C,proj=feld(s,h,Pm)
        assert abs(Pm+r-p0)<2.e-12
        # Unabhängige mechanische Energien aus Einzeltermen der Wirkung.
        j=[-z*w*(d+l)+(p if direct else 0.) for z,l,a0,direct in edges]
        jg=-fsum(j)
        et=fsum(s*i*(a0+P['t*']+s*i/2) for i,(_,_,a0,_) in zip(j,edges,strict=True))
        et+=s*jg*(P['t*']+s*jg/2)
        em=((Pm+s*m)**2-p0*p0+(P['u*']-s*m)**2-P['u*']**2+r*r)/2
        barrier=h*(1+C)+g
        diff=Vorrat-V0+Q+em+et+L*(wirkung(d,v,U)-G0)+barrier
        return abs(diff)

    # Klassische RK4-Schritte. Alle Profilgrenzen und beide Seiten jeder
    # Flanke liegen auf Gitterpunkten, einschliesslich der halben Hübe.
    dz=1/n
    state=(p0,0.,V0,0.,0.)
    def versatz(v,r,a):
        return tuple(x+a*h for x,h in zip(v,r,strict=True))
    err=0.
    for cycle in (1,2):
        for phase in range(3):
            for i in range(n):
                x=i/n
                h1=rhs(phase,x,state)
                h2=rhs(phase,x+dz/2,versatz(state,h1,dz/2))
                h3=rhs(phase,x+dz/2,versatz(state,h2,dz/2))
                h4=rhs(phase,(i+1)/n,versatz(state,h3,dz))
                prev=state
                state=tuple(y+dz*(e+2*f+2*g+h)/6 for y,e,f,g,h in
                            zip(state,h1,h2,h3,h4,strict=True))
                assert state[3]>=prev[3] and state[4]>prev[4]
                err=max(err,pruefe(phase,(i+1)/n,state))
        Pm,r,Vorrat,Q,t=state
        assert err<1.e-6,err
        # Drehmomentfreier Auslauf bis zum nächsten halben Umlauf.
        t+=(pi-3)/sqrt(2*Vorrat)
        state=(Pm,r,Vorrat,Q,t)
        yield cycle,dict(I=-r,V=Vorrat,Q=Q,Zeit=t,Rest=Pm)

def probe(n=128):
    """Dict mit Schlüsseln (Fall, Faktor als Zeichenkette, Zyklus 1 oder 2)."""
    assert type(n)==int and n%2==0 and n>0
    out={}
    for tag,mode,el,c,doc in alt.start():
        if tag not in ('25_2042','26_2042') or mode!='Quelle':
            continue
        key=alt.gruppe(tag+'/'+mode,el)
        z=punkt(c)
        for factor in (1,4):
            for cycle,row in hub(z,doc,factor,n):
                out[key,str(factor),cycle]=row
    assert len(out)==40
    return out

if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Assertions erforderlich')
    print('PASS',len(probe()),'RK4-Zyklusenden, Drehmoment und Energiebilanz im Verlauf')
