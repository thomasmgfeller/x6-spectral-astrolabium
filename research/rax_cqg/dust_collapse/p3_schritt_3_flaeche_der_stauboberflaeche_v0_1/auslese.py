"""Leser ohne Kenntnis von M, Stationsradien, Staubgesetz oder Sollradius."""
from intervall import I, iv


def optischer_weg(q,x):
    delta=q-1
    return delta+x*(1+delta/(1-x)).log()


def echo_weg(y,x):
    return 1-y+x*((1-x)/(y-x)).log()


def inverse_ecke(x,w):
    # Bei festem x streng fallend in y. y=x ist eine offene, divergente Untergrenze.
    left,right=x,iv(1).lo
    for _ in range(113):
        m=(left+right)/2
        s=echo_weg(iv(m),iv(x))
        if s.lo>w:left=m
        elif s.hi<w:right=m
        else:break
    return I(left,right)


def lesen(geraet):
    a,b,z,B,E,F=[geraet[k] for k in ('a1_quad','a2_quad','z_quad','Basis','Echo1','Echo2')]
    if min(a.lo,b.lo,z.lo,B.lo,E.lo,F.lo)<=0 or z.hi>=1:
        return {'Status':'MESSBEREICH_OFFEN'}
    # Beide zurückgesandten Kennungen müssen am selben getaggten Ereignis reflektiert werden.
    if not (z.sqrt()*F).trifft(B+E):
        return {'Status':'ECHOS_UNVEREINBAR'}
    q=(z*a/b).sqrt().sqrt()
    if q.lo<=1:return {'Status':'STATIONEN_NICHT_GETRENNT'}
    # x steigt mit u=1-Z und fällt mit delta=q-1. Auswertung an den äusseren Ecken.
    u,delta=1-z,q-1
    def kompakt(u0,d0):return (1+d0)*u0/(d0+u0)
    x=I(kompakt(iv(u.lo),iv(delta.hi)).lo,kompakt(iv(u.hi),iv(delta.lo)).hi)
    if x.lo<=0 or x.hi>=1:return {'Status':'KOMPAKTHEIT_OFFEN'}
    d=optischer_weg(q,x)
    if d.lo<=0:return {'Status':'BASIS_OFFEN'}
    r1=B/((1-x).sqrt()*d)
    optic=E*d/B
    # Integral von y bis 1 steigt in x. y steigt in x und sinkt in optic.
    y=I(inverse_ecke(x.lo,optic.hi).lo,inverse_ecke(x.hi,optic.lo).hi)
    R=r1*y
    return {'Status':'INTERVALL','R':R,'A_durch_pi':4*R**2,'M':x*r1/2,'r1':r1}
