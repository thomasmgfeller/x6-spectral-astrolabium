"""Zusatzkontrolle: Klassischer positiver Materiekanal mit eigenständiger Eichung."""
from fractions import Fraction as F
from aussenmessung import anzeigen, rohmasse
from intervalle import box, band


def stationen(m,n,profil):
    """Präpariert rohe positive Dichteanzeigen und unabhängig vorgegebene Anfangszellen."""
    # m'(u)/u² im marginal gebundenen Modell, u=a/R0.
    # Die unbekannte Stoffverstärkung ist für alle Fälle konstant.
    sens=F(11,7)
    rows=[]
    for i in range(n):
        l,r=F(i,n),F(i+1,n)
        u=(l+r)/2
        shape=3 if profil=='homogen' else F(15,2)*(1-u*u)
        rows.append(((r**3-l**3)/3,sens*m*shape))
    return rows


def ladung(rows):
    return sum(volume*density for volume,density in rows)


def messen():
    mref=F(1,4)
    grav_gain=box(mref)/rohmasse(*anzeigen(mref,16,32))
    mref_aussen=grav_gain*rohmasse(*anzeigen(mref,20,36))
    q0=ladung(stationen(F(0),8,'homogen'))
    qref=ladung(stationen(mref,8,'homogen'))
    faktor=mref_aussen/(qref-q0)
    out={}
    for n in (4,8,16):
        for m in (1,4):
            grav=grav_gain*rohmasse(*anzeigen(m,20,36))
            for profile in ('homogen','glatt'):
                q=ladung(stationen(F(m),n,profile))
                mass=faktor*(q-q0)
                assert grav==box(m)
                if profile=='homogen': assert mass==grav
                out[f'{m}/{profile}/{n}']={'M_aus_Staub':mass.data(),'M_aus_Vakuumgeometrie':grav.data(),
                           'relativer_Fehler':(mass/grav-1).data(),'Band':band(mass,m)}
    return dict(Staubfaktor=faktor.data(),Vakuum=str(q0),Transfer=out)
