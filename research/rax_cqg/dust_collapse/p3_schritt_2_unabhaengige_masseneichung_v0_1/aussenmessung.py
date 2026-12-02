"""Einheitenfreier Decoder für zwei statische Stationen im Schwarzschild-Aussenraum."""
from fractions import Fraction as F
from intervalle import box, band


def rohmasse(a1quadrat, a2quadrat, zquadrat):
    """Die Anzeige beider Beschleunigungen hat dieselbe unbekannte Verstärkung."""
    u,v,z=map(box,(a1quadrat,a2quadrat,zquadrat))
    if u==v==box(0) and z==box(1):
        return box(0)
    if min(u.lo,v.lo,z.lo)<=0 or z.hi>=1:
        raise ValueError("Positiver Zweig aus Messgrenzen nicht auflösbar")
    ratio=(z*u/v).sqrt().sqrt()
    if ratio.lo<=1:
        raise ValueError("Äussere und innere Station nicht trennbar")
    x=(1-z)/(1-z/ratio)
    if x.lo<=0 or x.hi>=1:
        raise ValueError("Kompaktheit ausserhalb des statischen Zweigs")
    return x*x/(4*(u*(1-x)).sqrt())


def anzeigen(m,r,s):
    """Vorwärtsmodell im Vakuum. Verborgene Quellmasse und Stationsradien."""
    m,r,s=map(F,(m,r,s))
    assert 2*m < r < s
    f1,f2=1-2*m/r,1-2*m/s
    gain=F(7,5)
    return gain**2*m**2/(r**4*f1), gain**2*m**2/(s**4*f2), f1/f2


def fehlerbox(signal,err_z):
    a,b,z=signal
    if not err_z:
        return tuple(map(box,signal))
    eps=F(1,10000)
    return (box((a*(1-eps),a*(1+eps))),box((b*(1-eps),b*(1+eps))),
            box((z-err_z,z+err_z)))


def pruefen():
    assert rohmasse(*anzeigen(0,16,32))==box(0)
    out={}
    for dz in (F(0),F(1,10**6),F(1,10**4),F(1,10**3)):
        standard=rohmasse(*fehlerbox(anzeigen(F(1,4),16,32),dz))
        gain=box(F(1,4))/standard
        rows={}
        for m in (1,4):
            for r,s in ((16,32),(20,36)):
                obs=anzeigen(m,r,s)
                estimate=gain*rohmasse(*fehlerbox(obs,dz))
                assert estimate.lo<=m<=estimate.hi
                if not dz:
                    assert estimate==box(m)
                rows[f'{m}@{r},{s}']={'Signale_quadratisch':list(map(str,obs)),
                                      'M':estimate.data(),'Band':band(estimate,m)}
        out[str(dz)]={'Eichfaktor':gain.data(),'Transfers':rows}
    # Reskalierte Welten mit gleichem Uhrenverhältnis und geänderten Beschleunigungen.
    v,w=anzeigen(1,16,32),anzeigen(2,32,64)
    assert v[2]==w[2] and v[0]==4*w[0] and v[1]==4*w[1]
    try:
        rohmasse(0,0,F(9,10))
    except ValueError:pass
    else:raise AssertionError("Unzulässiges Nullsignal akzeptiert")
    return out
