"""Stichproben für eine unabhängige Kettenuhr im radialen 1+1-Diamanten."""
from bisect import bisect_left
from hashlib import sha256
from math import sqrt
from random import Random
from statistics import median

from arithmetik import STAR
from kettenlesen import forecast_from_heights
from referenz import MASSES,OFFSETS

DENSITIES=(25000,100000,400000)
RUNS=32

def seed(*identifiers):
    text='CST-DUST-Radialuhr-v1|'+','.join(map(str,identifiers))
    return int.from_bytes(sha256(text.encode()).digest()[:16],'big')

def height(density,start,k,length,generator):
    # Poisson-Kandidaten im Nullquadrat. Exponentielle Zwischenzeiten liefern
    # einen homogenen Poisson-Prozess entlang u, unabhängig zufälliges v dazu.
    # Filter a(eta)^2 / a(eta_start)^2 liefert die radiale Volumenintensität.
    A=(1-k*start)**(1/3)
    intensity=.5*density*length*A**4
    u=generator.expovariate(intensity)
    tails=[]
    count=0
    while u<length:
        v=generator.random()*length
        factor=(1-k*(u+v)/(6*A))**4
        if generator.random()<=factor:
            j=bisect_left(tails,v)
            if j<len(tails):tails[j]=v
            else:tails.append(v)
            count+=1
        u+=generator.expovariate(intensity)
    # Längste Kette in Links mit beiden Stationsendpunkten und markiertem
    # Nullreflektor an einer Ecke, unvergleichbar mit allen inneren Zufallspunkten.
    return max(2,1+len(tails)),count

def benchmark():
    result={}
    for rho in DENSITIES:
        calibration=[height(rho,0,0,.2,Random(seed('flat',rho,j)))[0] for j in range(RUNS)]
        scale=.2/median(calibration)
        rows=[]
        early_rows=[]
        late_errors=[]
        radius_errors=[]
        persistence=[]
        at_limit=0
        raw_errors=[]
        cal_errors=[]
        for m in MASSES:
            for offset in OFFSETS:
                k=1.5*sqrt(2*float(m)/1000)
                t=float(sum(STAR)/2)
                L=2*float(offset)
                A=(1-k*t)**(1/3)
                truth=L*(A*A-L*k*A/3+(k*L)**2/27)
                for j in range(RUNS):
                    h,n=height(rho,t,k,L,Random(seed('target',rho,m,offset,j)))
                    raw_errors.append(abs(h/(sqrt(2*rho)*truth)-1))
                    cal_errors.append(abs(scale*h/truth-1))
                    rows.append([str(m),str(offset),j,n,h])
                    early=[height(rho,s,k,L,Random(seed('early',rho,m,offset,j,i)))[0]
                           for i,s in enumerate((0.,.5,1.))]
                    est,rad,grid=forecast_from_heights(early,scale)
                    late_errors.append(abs(est/truth-1))
                    radius_errors.append(abs(rad/(10*A*A)-1))
                    persistence.append(abs(early[-1]*scale/truth-1))
                    at_limit+=int(grid in (0,200))
                    early_rows.append([str(m),str(offset),j,*early,grid])
        def scores(errors):
            return {'innerhalb_5_Prozent':sum(e<=.05 for e in errors),'N':len(errors),
                    'Median_abs_rel':round(median(errors),8),'Maximum_abs_rel':round(max(errors),8)}
        result[str(rho)]={'flache_Kalibrierhoehen':calibration,'Kalibrierfaktor':round(scale,12),
                          'asymptotisch':scores(raw_errors),'flach_kalibriert':scores(cal_errors),
                          'Rohdaten_M_D_Lauf_Punkte_Links':rows,
                          'fruehe_Ketten':{'Zielzeit':scores(late_errors),'Zielradius':scores(radius_errors),
                              'beide_innerhalb_5_Prozent':sum(max(x,y)<=.05 for x,y in zip(late_errors,radius_errors,strict=True)),
                              'letzte_fruehe_Dauer_als_Zielzeit':scores(persistence),'k_am_Gitterrand':at_limit,
                              'Rohdaten_M_D_Lauf_drei_Hoehen_k_Index':early_rows}}
    return result
