"""Getrennter Erzeuger der früh gelieferten Echoaufnahmen und der zurückgehaltenen Referenz."""
from fractions import Fraction as F
from math import ceil
from arithmetik import root,STAR,pack

MASSES=(F(1,4),F(1),F(4))
OFFSETS=(F(1,16),F(1,10),F(1,8))
RATES=(1024,4096,16384)
SEND=(F(0),F(1,2),F(1))

def k_bounds(mass):
    return tuple(3*x/2 for x in root(2*mass/1000,2))

def null_leg(s,k,d):
    # In konformer Wegkoordinate x ist dT/dx=(A-kx/3)^2; Simpson ist hier exakt.
    a,b=root(1-k*s,3)
    def integrate(A):
        assert A-k*d/3>0
        return d*(A**2+4*(A-k*d/6)**2+(A-k*d/3)**2)/6
    return integrate(a),integrate(b)

def flight(s,k,d):
    # Positivität und Monotonie der Laufdauer in Startzeit und Kollapsrate.
    sl,sh=s
    kl,kh=k
    a,b=null_leg(sh,kh,d)[0],null_leg(sl,kl,d)[1]
    backlo=null_leg(sh+b,kh,d)[0]
    backhi=null_leg(sl+a,kl,d)[1]
    return a+backlo,b+backhi

def clock_check(k,s,L,interval):
    # Unabhängiges Integral in der Stationszeit, ohne konforme Polynomformel.
    lo,hi=interval
    rate=F(1,10**7)
    assert lo>rate
    n=128
    def conformal_integral(start,kr,duration):
        step=duration/n
        low=high=F(0)
        grid=10**15
        for j in range(n):
            T=start+(j+F(1,2))*step
            a,b=root(1-kr*T,3)
            low+=F((grid/b**2).__floor__(),grid)
            high+=F((grid/a**2).__ceil__(),grid)
        # Auf dem gesamten Intervall ist f''=10 k²/9 (1−kT)^(-8/3).
        # Für 1−kT>1/2 ist (1−kT)^(-8/3)<8.
        assert 1-kr*(start+duration)>F(1,2)
        err=duration*step**2*10*kr**2*8/(24*9)
        return low*step-err,high*step+err
    assert conformal_integral(s[1],k[1],lo-rate)[1]<L
    assert conformal_integral(s[0],k[0],hi+rate)[0]>L

def build(m,d,rate,station,tag):
    k=k_bounds(m)
    packet={'Station':station,'Oberflaeche':tag,'Takte_je_Einheit':rate,'Posteingang':[]}
    if not m:
        return packet,{'Vakuum':'KEINE_MATERIELLE_STUETZE'}
    truth=flight(STAR,k,d)
    for s in SEND:
        f=flight((s,s),k,d)
        ticks=[ceil(rate*(s+x)) for x in f]
        assert ticks[0]==ticks[1]
        packet['Posteingang'].append({'Sendung':str(s),'Eingang':str(s+F(3,8)),
            'Absender':station,'Empfangsort':station,'Reflektor':tag,
            'Pulskennung':str(s),'Antwortkennung':str(s),'Taktbereich':ticks})
    radius=(10*root(1-k[1]*STAR[1],3)[0]**2,10*root(1-k[0]*STAR[0],3)[1]**2)
    return packet,{'M':str(m),'D':str(d),'Dauer':pack(truth),'Radius':pack(radius)}
