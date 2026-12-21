# SPDX-License-Identifier: Apache-2.0
"""Zusätzliches lokales Übergangsgesetz. Keine späteren Daten oder Ordnungsnummern."""
from fractions import Fraction as Q
from typing import NamedTuple
if not __debug__: raise RuntimeError('Ohne Optimierung starten.')
E=Q('0.001')
class Ausgang(NamedTuple):
    nach3: Q
    nach15: Q
    rest: Q
    wahrscheinlichkeit: Q

def zustand(typ,d=None):
    """L und B verwenden das zusätzlich am Anfang bereitgestellte d, U keine Eingabe."""
    if typ=='U':
        if d is not None: raise ValueError('U liest kein d.')
        return Q('.3585245'),Q('.0298695')
    if type(d) is not Q: raise ValueError('Exaktes d erforderlich.')
    k=10**6*d
    if typ=='L' and Q('1938.81')<=k<=Q('1948.07'):
        u=k-1941
        return Q('.3585245')+Q('.00635995')*u,Q('.0298695')+Q('.00004045')*u
    if typ=='B' and 1901<=k<=2050:
        h=(k-1901)/149
        return Q('.13682104')-Q('.40090710')*h,Q('.02987304')+Q('.00038926')*h
    raise ValueError('Regel oder Bereich ungültig.')

def kern(typ,d=None):
    """Exakte Verteilung. Genau ein gemeinsames Ereignis pro Lauf."""
    mu,delta=zustand(typ,d)
    return tuple(Ausgang(mu+r,mu-r,E-r*r,Q(1,2)) for r in (-delta,delta))

def empfang(ziel,signal,mu):
    if ziel not in (3,15):raise ValueError('Unbekannter Kanal')
    return (1 if ziel==3 else -1)*((signal>mu)-(signal<mu))

def prognose(typ,d,s):
    """Retrospektiv kalibrierte affine Näherungen für w16 und w19. U hat keine."""
    endwerte={
        ('L',-1):((50880853246,6719124259),(42635140488,6515508538)),
        ('L',+1):((42927186855,6584465670),(34581684173,6379160519)),
        ('B',-1):((39668633953,6437168645),(63019614698,7031470396)),
        ('B',+1):((31690405283,6302094296),(54937668158,6894640100))}
    l,r=(Q('1938.81'),Q('1948.07')) if typ=='L' else (Q(1901),Q(2050))
    h=(10**6*d-l)/(r-l)
    v,w=endwerte[typ,s]
    return tuple((a+(b-a)*h)/10**12 for a,b in zip(v,w,strict=True))

def pruefe_uebergang():
    for typ,l,r in [('L',Q('1938.81'),Q('1948.07')),('B',Q(1901),Q(2050)),('U',None,None)]:
        steigung=[]
        for k in (l,r):
            d=k/10**6 if k is not None else None
            mu,delta=zustand(typ,d)
            assert Q('.02978')<delta<Q('.03027')
            steigung.append(delta)
            aus=kern(typ,d)
            assert len(set(a.nach3 for a in aus))==2
            assert sum(a.wahrscheinlichkeit for a in aus)==1
            for a in aus:
                assert a.wahrscheinlichkeit==Q(1,2)
                assert a.nach3+a.nach15==2*mu
                assert (a.nach3**2+a.nach15**2)/2+a.rest==mu**2+E
                assert a.rest>Q('0.000084')
                s=empfang(3,a.nach3,mu)
                assert s==empfang(15,a.nach15,mu) and s in (-1,1)
                assert (1 if s<0 else 2) in (1,2)
        assert steigung[0]<=steigung[1]
        print('PASS',typ,'zwei Kanäle, E und Gesamtimpuls erhalten. Kleinste Restreserve',E-steigung[1]**2)
if __name__=='__main__':
    pruefe_uebergang()
    for typ,d in [('L',Q(1941,10**6)),('B',Q(1941,10**6)),('U',None)]:
        for a in kern(typ,d):
            mu,delta=zustand(typ,d)
            print(typ,'P3, P15, Kinderzahl',a.nach3,a.nach15,1+int(empfang(3,a.nach3,mu)>0))

