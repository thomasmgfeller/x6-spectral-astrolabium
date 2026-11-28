"""Radiusuntergrenze aus zwei Innenkugeln und Ausschluss einer frühen Gegensonde."""
from fractions import Fraction as F
from math import isqrt
from schranken import round_up_sqrt


def sqrt_lower(x):
    scale=10**12
    return F(isqrt(int(x*scale**2)),scale)


def linse(t,c,D,rel,side,basic,I,square):
    a,d,b=1,18,15
    assert {(a,b),(b,d),(17,d)}<=rel and not {(a,17),(17,a)}&rel
    f=F(45,100) if side=='heavy' else F(46,100)
    g=1-f
    span=t[17].l-t[1].h-D[17][18]
    assert span>0
    sub=f*g*span**2
    h=round_up_sqrt(f*D[1][15]**2+g*D[15][18]**2-sub)
    z=c[15]+h
    assert z.h<basic
    # ||A-C|| >= R-z. Quadrieren ist hier zulässig.
    numerator=square(z)-f*square(c[1])-g*square(c[18])+sub
    denominator=2*(z-f*c[1]-g*c[18])
    assert numerator.l>0 and denominator.l>0
    limit=numerator.l/denominator.h
    assert limit>F(123,100)
    return limit,{'alpha':str(f),'Abstand_1_18_unten':str(span),'Abstand_15_zum_Sehnenpunkt_oben':str(h),'Radius_unten':str(limit)}


def gegenort(t,c,D,L,rel):
    low,high=F(15,32),F(17,32)
    cmax=(high-F(1,2))/8
    assert {(0,i) for i in range(1,23)}<=rel
    rho15=L-c[15].h
    q=D[15][17]**2/(4*rho15*(L-c[17].h))
    g=sqrt_lower(1-q)
    assert g>0
    required=(2*L-c[15].h-cmax)*g
    available=D[0][15]+high-t[0].l
    first=(g*(2*L-c[15].h+F(1,16))-D[0][15]+t[0].l)/(1+g/8)
    assert required>available and first>F(85,100)
    # Für eine über 0 erreichbare Aussenmarke: theta_(15,neu) aus der Sehnenlänge.
    q2=available**2/(4*rho15*(L-cmax))
    assert 0<q2<1
    halfcos=sqrt_lower((1-q)*(1-q2))-round_up_sqrt(q*q2)
    assert halfcos>F(3,8)
    return {'zwingender_Abstand_zur_15_unten':str(required),'bei_Empfang_von_0_Abstand_15_oben':str(available),
            'fruehestmoegliche_Uhr_bei_Antipodalitaet_unten':str(first),
            'cos_halber_Winkel_unten_bei_Empfang_im_Fenster':str(halfcos),
            'alte_Vorgaenger_einer_antipodalen_Aussenmarke_im_Fenster':[]}
