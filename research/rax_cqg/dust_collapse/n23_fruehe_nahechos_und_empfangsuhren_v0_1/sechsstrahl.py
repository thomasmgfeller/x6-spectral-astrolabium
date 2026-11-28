"""Sechs nahe Rückläufe, zwei Neigungen. Leser ohne Zentrum, Radiusprior oder Stationskoordinaten."""
from fractions import Fraction as F
from math import isqrt
from nahecho import V, direction, leg, down, up, box

TILTS=(F(6427,100000), F(6515,100000))
AZ=((1,0),(-1,0),(0,1),(0,-1))
SETS=(AZ,AZ[:2])
DAQ=F(1,100_000_000)


def sqrt_range(x,I):
    assert x.l>0
    grid=10**15
    return I(F(isqrt(int(x.l*grid**2)),grid),F(isqrt(int(x.h*grid**2))+1,grid))


def trim(a,b,I):
    return I(max(a.l,b.l),min(a.h,b.h))


def emitter(station,s,r,tilts,g):
    rows=[]
    for a,azimuths in zip(tilts,SETS,strict=True):
        d=direction(a)
        rows.append([s+2*leg(station,s,[u*d[0],v*d[0],d[2]],r,g) for u,v in azimuths])
    return rows


class OpenRadius(Exception):
    pass


def infer(s,arrivals,tilts,eps,I,details=False):
    """Jeder Messwert darf um eps von seiner tatsächlichen Empfangsuhr abweichen."""
    lengths=[[(x+I(-eps,eps)-s)/2 for x in row] for row in arrivals]
    assert all(e.l>0 for row in lengths for e in row)
    av=[sum(row,I())/len(row) for row in lengths]
    inv=[sum((I(1)/q for q in row),I())/len(row) for row in lengths]
    ns=[direction(a) for a in tilts]
    k=[-n[2] for n in ns]
    # q=2 sqrt(K gamma). AM-GM und -g_z <= sqrt(1+q²/(1-v²)).
    # sqrt(1+x²) <= 1+x; der Nenner wird mit einer unteren Wurzel begrenzt.
    pmax=(k[0].h-V)/(1-k[0].h/sqrt_range(I(1-V*V),I).l)
    zmax=sqrt_range(I(1+pmax*pmax/(1-V*V)),I).h
    z=I(V/k[0].h,zmax)
    K=I(0,(k[0].h*z.h-V)/inv[0].l)
    gamma=I(0,(k[0].h*z.h-V)/av[0].l)
    for _ in range(5):
        h2=I()
        for plus,minus in (lengths[0][:2],lengths[0][2:]):
            # Aus der Differenz von Gegenrichtungen; der Faktor vermeidet Intervallauslöschung.
            gh=(plus-minus)*(gamma-K/(plus*minus))/(2*ns[0][0])
            h2+=I(0,gh.mag()**2)
        zn=sqrt_range(1+4*K*gamma/(1-V*V)-h2,I)
        z=trim(z,zn,I)
        # Für Azimutmittel gilt K H_j+gamma L_j=k_j z-v.
        # z ist nahe 1. Diese Form vermeidet, dass der grosse Term v zweimal eingeht.
        coeff=(k[0]*inv[1]-k[1]*inv[0])
        num=(k[0]-V)*inv[1]-(k[1]-V)*inv[0]+(z-1)*coeff
        den=av[0]*inv[1]-av[1]*inv[0]
        assert den.l>0
        gamma=trim(gamma,num/den,I)
        K=trim(K,(k[0]*z-V-gamma*av[0])/inv[0],I)
    if gamma.l<=0:
        raise OpenRadius
    radius=I(1-V*V)/(2*gamma)+V*(s-F(1,2))
    if not details:
        return radius
    horiz=[(a-b)*(gamma-K/(a*b))/(2*ns[0][0]) for a,b in (lengths[0][:2],lengths[0][2:])]
    return radius,K,gamma,[*horiz,-z]


def run(station,s,last,g,shift):
    I=g.I
    allowed=[I(a-DAQ,a+DAQ) for a in TILTS]
    full=[]
    for r,delta in [(1024,(0,0,0)),(2048,(0,0,0)),(2048,shift)]:
        p=[v-d for v,d in zip(station,delta,strict=True)]
        # Vollständige Vorwärtsboxen für die wahre, innerhalb eines Rings gemeinsame Neigung.
        arr=emitter(p,s,I(r),allowed,g)
        latest=max(q.h for row in arr for q in row)
        assert latest+F(1,1000)<last.l
        statuses={}
        for epsilon in (F(1,1000),F(1,20000)):
            # Ein Messfehler zum wahren Stempel und ein zweiter fürs Unsicherheitsintervall des Lesers.
            # Jede Auswertung eines konkreten Messvektors mit ±epsilon liegt in dieser äusseren Box.
            # Falls gamma dabei bis null reicht, liefert diese Überdeckung keine Obergrenze.
            try:
                estimate=infer(s,arr,allowed,2*epsilon,I)
            except OpenRadius:
                statuses[str(epsilon)]={'Status':'OBERGRENZE_OFFEN'}
                continue
            assert estimate.l<=r<=estimate.h
            worst=(estimate.h-estimate.l)/(estimate.h+estimate.l)
            statuses[str(epsilon)]={'Status':'EINGESCHLOSSEN','moegliches_R':box(estimate),
                                    'Minimax_Relativfehler':str(up(worst))}
        # Beispiel am Nennpunkt. Der Leser erhält nur die zu einem festen Raster gerundeten Stempel.
        nominal=emitter(p,I(s.mid()),I(r),[I(a) for a in TILTS],g)
        stamps=[[I(F(round(q.mid()*100_000),100_000)) for q in row] for row in nominal]
        for observed,clean in zip(stamps,nominal,strict=True):
            assert all((x-y).mag()<F(1,20000) for x,y in zip(observed,clean,strict=True))
        sample=infer(s,stamps,allowed,F(1,20000),I)
        harmonic=2*sample.l*sample.h/(sample.l+sample.h)
        fine=statuses['1/20000']
        assert fine['Status']=='EINGESCHLOSSEN' and F(fine['Minimax_Relativfehler'])<F(5,100)
        assert abs(harmonic/r-1)<=F(fine['Minimax_Relativfehler'])
        # Separater siebter Strahl, der in der Rekonstruktion nicht verwendet wird.
        off=I(F(67,1000)-DAQ,F(67,1000)+DAQ)
        n=direction(off)
        probe=[n[0]*F(3,5),n[0]*F(4,5),n[2]]
        _,K,gamma,axis=infer(s,arr,allowed,F(1,10000),I,details=True)
        B=sum(a*b for a,b in zip(probe,axis,strict=True))-V
        predicted=s+4*K/(B+sqrt_range(B*B-4*gamma*K,I))
        measured=s+2*leg(p,s,probe,I(r),g)
        assert predicted.l<=measured.l<=measured.h<=predicted.h
        assert measured.l+F(1,20)-F(1,20000)>predicted.h and measured.h<last.l
        full.append({'siebter_Strahl_Prognose':box(predicted),'siebter_Strahl_Kontrolle':box(measured),
                     'Stoerung_plus_0_05_ausgeschlossen':True,'Radius_Soll':r,'verschoben':any(delta),'letzter_Empfang':str(up(latest)),
                     'innerhalb_Archivzeit':latest<last.l,'Kontrollen':statuses,
                      'Nennmessung':{'Stempel':[[str(x.l) for x in row] for row in stamps],
                        'Radiusintervall':box(sample),'harmonischer_Schaetzwert':box(I(harmonic))},
                     'Empfangsuhren':[[box(val) for val in row] for row in arr]})
    return full
