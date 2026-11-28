"""Kurzer N25-Versuch im kalibrierten Tangentialkugelmodell; rein rationale Intervallrechnung."""
from fractions import Fraction as F
from itertools import combinations
from math import isqrt

V=F(1,8)
A0=F(321,5000)
DA=F(1,5_000_000)
DT=F(1,1000)


def up(x):
    grid=10**12
    return F(-(-x*grid//1),grid)


def down(x):
    return -up(-x)


def box(x):
    return [str(down(x.l)),str(up(x.h))]


def dot(a,b):
    return sum(x*y for x,y in zip(a,b,strict=True))


def direction(a):
    # Alle drei Komponenten bilden für jedes einzelne a einen exakten Einheitsvektor.
    return [(1-a*a)/(1+a*a),a*0,-2*a/(1+a*a)]


def leg(p,s,n,r,g,offset=0):
    """Frühere Nullstelle der Kugelgleichung, ohne Subtraktion fast gleicher Quadratwurzeln."""
    I=g.I
    origin=[p[0],p[1],p[2]+offset]
    c0=V*(s-F(1,2))
    m=dot(origin,n)-V*c0
    b=dot(origin,origin)-g.square(c0)
    z=origin[2]+c0
    # F(x)/(2R) = z+(n_z+v)x + [(1-v²)x²+2mx+b]/(2R), x=Lichtlaufzeit.
    def value(x):
        return z+(n[2]+V)*x+((1-V*V)*x*x+2*m*x+b)/(2*r)
    assert value(F(0)).l>0 and value(F(1)).h<0
    assert ((n[2]+V)+((1-V*V)+m)/r).h<0
    def extreme(lower):
        l,h=F(0),F(1)
        for _ in range(38):
            mid=(l+h)/2
            v=value(mid)
            if (v.l if lower else v.h)>0:
                l=mid
            else:
                h=mid
        return l if lower else h
    return I(extreme(True),extreme(False))


def shot_order(t,p,s,ell,n,old,g):
    I=g.I
    station=p[17]
    extended=t+[s+ell,s+2*ell]
    r=set(old)
    for i in range(23):
        d=g.diff(station,p[i])
        dt=s-t[i]
        base=g.square(dt)-g.norm2(d)
        # Lichtlauf: die quadratischen Terme in ell heben sich exakt auf.
        q=base+2*ell*(dt-dot(d,n))
        for target,interval in [(23,q),(24,g.square(s+2*ell-t[i])-g.norm2(d))]:
            if (i,target)==(17,23):
                r.add((17,23))
                continue
            if interval.l>0:
                delta=extended[target]-t[i]
                assert delta.l*delta.h>0
                r.add((i,target) if delta.l>0 else (target,i))
            else:
                assert interval.h<0,('Kegel offen',i,target,float(interval.l),float(interval.h))
    r.add((23,24))
    assert (17,24) in r and not any(i>=23 and j<23 for i,j in r)
    assert all((a,d) in r for a,b in r for c,d in r if b==c)
    return r


def relative_error(p,s,n,ell,r,g):
    # Der Leser benutzt den nominalen Strahl und die Mitte der archivierten Sendeuhr.
    # Der wahre Strahl, die wahre Sendeuhr und der Empfangsstempel dürfen abweichen.
    ds=(s.h-s.l)/2
    dl=(DT+ds)/2
    de_n=2*DA   # Norm der Ableitung des Einheitsvektors ist 2/(1+a²) ≤ 2.
    c=V*(s+ell-F(1,2))
    dc=V*(ds+dl)
    pos0=g.norm2(p)
    H=pos0+2*ell*dot(p,n)+g.square(ell)-g.square(c)
    assert H.l>0
    pnorm=F(isqrt(int(pos0.h*10**24))+1,10**12)
    dH=2*(dot(p,n).mag()+ell.h+dl)*dl+2*(ell.h+dl)*pnorm*de_n+(2*c.mag()+dc)*dc
    dd=V*ds+abs(direction(A0)[2]+V)*dl+de_n*ell.h
    den=H.l/(2*r.h)-dd
    assert den>0
    return (dH/(2*r.l)+dd)/den


def inverse_nominal(p,s,arrival):
    n=direction(A0)
    ell=(arrival-s)/2
    c=V*(s+ell-F(1,2))
    v=[x+ell*d for x,d in zip(p,n,strict=True)]
    H=dot(v,v)-c*c
    den=p[2]+V*(s-F(1,2))+(n[2]+V)*ell
    return -H/(2*den)


def full_band(t,p,old,g):
    I=g.I
    s=t[17]
    station=p[17]
    n=direction(I(A0-DA,A0+DA))
    reference=None;worst=F(0);min_return=F(10);max_return=F(0)
    cells=32
    for i in range(cells):
        r=I(1024+i*1024//cells,1024+(i+1)*1024//cells)
        e=leg(station,s,n,r,g)
        rel=shot_order(t,p,s,e,n,old,g)
        if reference is None:
            reference=rel
        assert rel==reference
        w=relative_error(station,s,n,e,r,g)
        worst=max(worst,w)
        min_return=min(min_return,s.l+2*e.l-DT)
        max_return=max(max_return,s.h+2*e.h+DT)
    assert worst<F(5,100) and max_return<t[10].l
    ends={}
    for r in (1024,2048):
        e=leg(station,s,n,I(r),g)
        real=s+2*e
        measured=real+I(-DT,DT)
        nominal=leg(station,I(s.mid()),direction(I(A0)),I(r),g)
        T=s.mid()+2*nominal.mid()
        estimate=inverse_nominal([v.mid() for v in station],s.mid(),T)
        assert abs(estimate/r-1)<F(1,10**6)
        ends[str(r)]={'Echozeit':box(real),'mit_Uhrfehler':box(measured)}
    assert F(ends['2048']['mit_Uhrfehler'][1])<F(ends['1024']['mit_Uhrfehler'][0])
    return reference,{'Zellen':cells,'relativer_Radiusfehler_oben':str(up(worst)),
                      'alle_Empfangszeiten_mit_Fehler':[str(down(min_return)),str(up(max_return))],
                      'Endpunkte':ends,'Ordnung_neue_Paare':sorted(reference-old)}
