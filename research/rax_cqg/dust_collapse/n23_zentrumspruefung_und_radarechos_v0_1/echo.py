"""Zwei getrennte Bausteine: geometrischer Sender und Auswertung allein aus Laufzeiten."""
from fractions import Fraction as F
from math import isqrt

SPEED=F(1,8)
TIMES=(F(1,2),F(3,2))
RAYS=((F(3,5),0,-F(4,5)),(0,F(5,13),-F(12,13)))


def sqrt_box(x,I):
    assert x>0
    scale=10**14
    lo=F(isqrt(int(x*scale**2)),scale)
    return I(lo,lo+F(1,scale))


def readings(station,centre,R,I,times=TIMES,rays=RAYS,v=SPEED):
    """Zwei ideale, sofortige Rücksignale auf jeder Bahn. Alle Eingaben exakt."""
    d=[b-a for a,b in zip(station,centre,strict=True)]
    d2=sum(x*x for x in d)
    raw=[]
    for s,n in zip(times,rays,strict=True):
        assert sum(x*x for x in n)==1
        A=R-v*(s-F(1,2))
        P=d2-A*A
        B=sum(x*z for x,z in zip(d,n,strict=True))-v*A
        assert P>0 and B>0
        disc=B*B-(1-v*v)*P
        root=sqrt_box(disc,I)
        near=(B-root)/(1-v*v)
        far=(B+root)/(1-v*v)
        assert 0<near.l<=near.h<far.l and A-v*far.h>0
        for ell in (near,far):
            where=[z*ell-a for z,a in zip(n,d,strict=True)]
            residual=sum((a*a for a in where),I())-(A-v*ell)*(A-v*ell)
            assert residual.l<=0<=residual.h
        raw.append(((s+2*near).data(),(s+2*far).data()))
    return raw


def invert(emissions,arrivals,v,I,noise=F(0)):
    """Keine Ortskoordinaten, Strahlrichtungen oder Sollradien in dieser Schnittstelle."""
    products=[]
    for s,row in zip(emissions,arrivals,strict=True):
        legs=[(I(*interval)+I(-noise,noise)-s)/2 for interval in row]
        assert 0<legs[0].l<=legs[0].h<legs[1].l
        products.append((1-v*v)*legs[0]*legs[1])
    dt=emissions[1]-emissions[0]
    assert dt>0 and 0<v<1
    A1=(products[1]-products[0]+(v*dt)**2)/(2*v*dt)
    return A1+v*(emissions[0]-F(1,2))


def tests(station,I):
    cases={}
    for R in [10,1024,2048]:
        arr=readings(station,[0,0,-R],F(R),I)
        exact=invert(TIMES,arr,SPEED,I)
        noisy=invert(TIMES,arr,SPEED,I,F(1,1000))
        # Bei verrauschten tatsächlichen Messungen liegen die Eingaben höchstens um
        # epsilon neben den exakten Zeiten. Die gesamte resultierende Schätzwertmenge
        # ist dann in diesem vorwärts propagierten Intervall enthalten.
        assert exact.l<=R<=exact.h and exact.h-exact.l<F(1,10**8)
        error=max(R-noisy.l,noisy.h-R)/R
        assert error<F(59,10000)
        # Dieselben zwei Zeiten des ersten Pulses erlauben auch den doppelten Radius.
        ell0,ell1=[(I(*x)-TIMES[0])/2 for x in arr[0]]
        alt=2*R
        d2=alt**2+(1-SPEED**2)*ell0*ell1
        projection=(1-SPEED**2)*(ell0+ell1)/2+SPEED*alt
        perpendicular=d2-projection*projection
        assert perpendicular.l>0
        cases[str(R)]={'Ein_Puls_alternativer_Radius':alt,'Quadrat_des_senkrechten_Zentrumsabstands':perpendicular.data(),
                       'Empfangsuhren':arr,'Rekonstruktion':exact.data(),'Maximalfehler_relativ_bei_1_1000':str(error),
                       'Schaetzerbereich_bei_1_1000':noisy.data()}
    return cases


def leg_products(emissions,arrivals,noise,I):
    products=[]
    for t,row in zip(emissions,arrivals,strict=True):
        a,b=[(I(*interval)+I(-noise,noise)-t)/2 for interval in row]
        assert 0<a.l<=a.h<b.l
        products.append(a*b)
    return products


def three_plus_one(times,arrivals,I,noise):
    """Drei Paare bestimmen Betrag der Schrumpfrate und Radius. Das vierte prüft die Vorhersage."""
    p=leg_products(times,arrivals,noise,I)
    h=times[1]-times[0]
    assert h>0 and times==tuple(times[0]+j*h for j in range(4))
    pred=3*p[2]-3*p[1]+p[0]
    residual=p[3]-pred
    k=(2*p[1]-p[0]-p[2])/(2*h*h)
    out={'vierte_Produktabweichung':residual.data(),'k_intervall':k.data()}
    out['vierte_Probe_vertraeglich']=residual.l<=0<=residual.h
    if k.l<=0:
        out['Status']='KRÜMMUNG_UNAUFGELÖST'
        return out
    # k/(1+k) wächst auf k>0. Alle Quadratwurzeln nach aussen gerundet.
    a=sqrt_box(k.l/(1+k.l),I)
    b=sqrt_box(k.h/(1+k.h),I)
    v=I(a.l,b.h)
    A=((p[1]-p[0])/(1+k)+v*v*h*h)/(2*v*h)
    R=A+v*(times[0]-F(1,2))
    out.update({'Status':'EINGESCHLOSSEN','R':R.data(),'v':v.data()})
    return out


def blind_tests(station,I):
    rays=(*RAYS,(-F(5,13),0,-F(12,13)),(0,-F(7,25),-F(24,25)))
    result=[]
    for R,step in [(10,6),(1024,64),(2048,64)]:
        for true_v in [F(1,10),F(1,8),F(1,6)]:
            times=tuple(F(1,2)+j*step for j in range(4))
            arr=readings(station,[0,0,-R],F(R),I,times,rays,true_v)
            clean=three_plus_one(times,arr,I,F(0))
            noisy=three_plus_one(times,arr,I,F(1,1000))
            for test in [clean,noisy]:
                assert test['Status']=='EINGESCHLOSSEN' and test['vierte_Probe_vertraeglich']
                lo,hi=map(F,test['R'])
                assert lo<=R<=hi
                vmin,vmax=map(F,test['v'])
                assert vmin<=true_v<=vmax
                test['relative_Radiusfehlerschranke']=str(max(R-lo,hi-R)/R)
            assert F(clean['relative_Radiusfehlerschranke'])<F(1,10**8)
            assert F(noisy['relative_Radiusfehlerschranke'])<F(4282,100000)
            perturbed=list(arr)
            a,b=perturbed[3]
            perturbed[3]=((I(*a)+F(1,2)).data(),b)
            negative=three_plus_one(times,perturbed,I,F(1,1000))
            assert not negative['vierte_Probe_vertraeglich'] and negative['R']==noisy['R']
            result.append({'Stoerkontrolle_4_Nahecho_plus_halbe_Einheit':negative['vierte_Produktabweichung'],
                           'Sollradius':R,'Sollrate':str(true_v),'Sendeabstand':step,'Zeiten':arr,
                           'ohne_Uhrfehler':clean,'mit_Uhrfehler_1_1000':noisy})
    near_times=tuple(F(1,2)+j for j in range(4))
    row=readings(station,[0,0,-1024],F(1024),I,near_times,rays,SPEED)
    short=three_plus_one(near_times,row,I,F(1,1000))
    assert short['Status']=='KRÜMMUNG_UNAUFGELÖST'
    return {'drei_Pulse_und_eine_Vorhersage':result,'kurze_Abstaende_bei_R_1024':short}
