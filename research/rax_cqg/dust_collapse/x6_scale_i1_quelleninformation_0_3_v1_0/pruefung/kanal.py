# SPDX-License-Identifier: Apache-2.0
"""Frühe Auswertung in L. Keine Modell- oder Dateizugriffe."""
from fractions import Fraction as Q
from typing import NamedTuple

S=2**21
A=Q('1.5e-9')
N=10**22
# Vorab festgelegte Koeffizienten von x**i u**j in Einheiten 1/N.
C={
    -1: {(0, 0): 2147938478958825261286, (0, 1): 48498700874519543, (0, 2): 22538686, (1, 0): -75730999618600546434, (1, 1): -966461686470, (1, 2): -6374, (2, 0): 259892673170711, (2, 1): 3572685, (3, 0): -933115676, (3, 1): -14, (4, 0): 3477},
    1: {(0, 0): 1333761375860010198103, (0, 1): 51055310940668306, (0, 2): 3862919, (1, 0): -76681874504881732543, (1, 1): 47857111591, (1, 2): 1800, (2, 0): 268392799940336, (2, 1): -114793, (3, 0): -982595926, (4, 0): 3732},
}

class Meldung(NamedTuple):
    D:Q
    inhalt:object
    stufen:int|None

class Plan(NamedTuple):
    s:int
    j2:Q
    inhalt:object
    stufen:int|None

def rational(y):
    if type(y) not in (int,str,Q):raise ValueError('Bruch oder Dezimalzeichenfolge erforderlich.')
    return Q(y)

def pruefe_d(D):
    if not 1941<=D<=Q('1942.75'):raise ValueError('D ausserhalb von L für I1.21.')

def sende0(D,a,stufen=None):
    """Die Wahl des Schalters ist hier nicht bekannt. None steht für die ideale Meldung."""
    D,a=map(rational,(D,a))
    pruefe_d(D)
    if abs(a)>A:raise ValueError('Unzulässige Quelle.')
    if stufen is None:return Meldung(D,a,None)
    if type(stufen)!=int or stufen<1:raise ValueError('Mindestens eine Stufe.')
    k=min(stufen-1,(a+A)*stufen//(2*A))
    return Meldung(D,k,stufen)

def relais1(nachricht):
    return nachricht

def schalter2(nachricht,s):
    if type(s)!=int or s not in (-1,1):raise ValueError('Schalter muss −1 oder +1 sein.')
    D,m,K=nachricht
    pruefe_d(D)
    mu=Q('.3585245')+Q('.00635995')*(D-1941)
    d=Q('.0298695')+Q('.00004045')*(D-1941)
    return Plan(s,mu+s*d,m,K)

def vorhersage3(plan):
    """Nur bei 3 verfügbare Angaben. Rekonstruktion von D aus dem Sollwert, nie aus dem Istwert."""
    s,j2,m,K=plan
    if type(s)!=int or s not in (-1,1):raise ValueError('Schalter muss −1 oder +1 sein.')
    D=1941+(rational(j2)-Q('.3585245')-s*Q('.0298695'))/(Q('.00635995')+s*Q('.00004045'))
    pruefe_d(D)
    if K is None:
        u=rational(m)/A
        if abs(u)>1:raise ValueError('Unzulässige Quelle.')
    else:
        if type(K)!=int or type(m)!=int or not 0<=m<K:raise ValueError('Ungültige Zellnummer.')
        u=Q(2*m+1-K,K)
    x=(D-Q('1941.875'))/Q('.875')
    aus=sum(c*x**i*u**j for (i,j),c in C[s].items())/N
    t=Q(19,6)+(aus+1-Q(19,6)-(9-2-Q(32,S))/8)/(S+1)
    fehler=Q('1e-18')
    if K is not None:
        fehler+=Q(sum(j*abs(c) for (i,j),c in C[s].items()),N*K)
    return aus,t,fehler

if __name__=='__main__':
    import sys
    if len(sys.argv) not in (4,5):raise SystemExit('kanal.py D a s [Anzahl_Stufen]')
    p=relais1(sende0(sys.argv[1],sys.argv[2],int(sys.argv[4]) if len(sys.argv)==5 else None))
    plan=schalter2(p,int(sys.argv[3]))
    aus,t,E=vorhersage3(plan)
    print('Meldung an 3',plan)
    print('A3',aus,'≈',format(float(aus),'.15f'),'Fehler <',E)
    print('t3',t,'≈',format(float(t),'.15f'),'Fehler <',E/(S+1))
