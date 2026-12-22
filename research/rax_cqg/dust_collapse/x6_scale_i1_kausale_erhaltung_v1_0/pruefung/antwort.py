# SPDX-License-Identifier: Apache-2.0
"""I1.10. Zwei Wirkungsantworten aus den jeweils schon vorliegenden Daten."""
from fractions import Fraction as Q
from pathlib import Path
from math import gcd
import sys

if not __debug__:raise SystemExit('Ohne -O ausführen.')
H=Q(1,32)
LAMBDA=Q(23,128)
B=2+Q(32,2**21)
P3=(0,1,2,3)
P19=(0,1,2,15,16,19)
KERN=(1,-9,16,-8,0)

def kopplung(ort,i,j):
    r=ort.index(j)-ort.index(i)-1
    assert r>=0
    return Q(KERN[min(r,4)])-(Q('1e-11') if (i,j)==(15,16) else 0)

def arbeit(kette,felder,u):
    """Nur die Spalten ausserhalb des gemeinsamen Anfangs {0,1,2}."""
    assert set(kette)==set(felder)
    t={i:felder[i][0]+u*{1:3,2:4}.get(i,0) for i in kette}
    total=0
    for k in range(3,len(kette)):
        j=kette[k]
        F=19+sum(kopplung(kette,i,j)*(t[j]-t[i])*(t[j]-t[i]) for i in kette[:k])
        total-=felder[j][1]*F/2
    return total

def antwort3(f):
    return arbeit(P3,f,H)-arbeit(P3,f,-H)

def antwort19(f):
    return arbeit(P19,f,H)+arbeit(P19,f,-H)-2*arbeit(P19,f,Q())

def rueckweg(a,b):
    return (27-4*B)/23-a/LAMBDA, -b/LAMBDA

def identitaet():
    # Exakte Identität in sechs freien Variablen, einschliesslich beider späteren Uhren.
    sys.path.insert(0,str(Path(__file__).resolve().parent/'ref'))
    from einzel import sym,Poly,daten
    from starre import alt,spalten
    from entscheidung import FEST
    for n in (25,26):
        _,P,_,_=daten(n)
        c=spalten(n,alt(n))
        for ort in (P3,P19):
            for k,j in enumerate(ort):
                assert P[j]==set(ort[:k])
                for i in ort[:k]:
                    assert c[i,j]+FEST.get((i,j),0)==kopplung(ort,i,j)
        assert 3 not in P[19] and 19 not in P[3]
    t,x,y,T,U=[sym(i)for i in range(5)]
    p={0:(Q(),Q(1,8)),1:(Q(1),Q(1,8)),2:(B,Q(1,8))}
    r=antwort3(p | {3:(t,Q(1,8))})
    # Unabhängig von t15, t16, t19 und w16.
    # Die Wirkung ist linear in x und y. Erst die beiden Basisantworten
    # auswerten, damit die Referenzarithmetik nur Grad zwei benötigt.
    def basis(a,b):
        return antwort19(p | {15:(sym(5),Q()),16:(T,Q(a)),19:(U,Q(b))})
    assert basis(1,0)==Poly() and basis(0,1)==Poly(-LAMBDA)
    s=x*basis(1,0)+y*basis(0,1)
    assert r==LAMBDA*((27-4*B)/23-t) and s==-LAMBDA*y
    assert rueckweg(r,s)==(t,y)
    assert gcd(3,4)==1 and 16*3**2-9*4**2==0 and -8*3**2+16*4**2==184
    assert 23*H/4==184*H**2==LAMBDA
    print('PASS | Ketten N25/N26 und zwei Polynomidentitäten in sechs freien Variablen.')
    print('ΔR3 = −23/128 Δt3. ΔR19 = −23/128 Δw19. Beitrag von w16 exakt null.')

def fehler():
    # Vergleich mit den berechneten und nicht den unbekannten exakten Antworten.
    for e,r,d in [('1.71e-24','1.7e-23','1e-22'),('4.6e-25','1.79e-18','1e-17')]:
        assert Q(r)/LAMBDA+Q(e)<Q(d)
    # Antwort aus einzeln auf p Stellen gerundeten A-Werten vs. exaktem Polynom.
    for p,k,tol in ((23,2,Q('1.7e-23')),(19,4,Q('1.79e-18'))):
        assert Q(k,2*10**p)<tol
    print('PASS | Hinreichende Antwortgrenzen zur Rechnung I1.6 sind 1,7e-23 und 1,79e-18.')

def statistik():
    # Zwei je in einer Komponente unveränderte Gegenzeugen aus I1.9 und die richtige Verdopplung.
    # Test aller Mischungen mit Nenner 32. Allgemeiner Beweis in kausal.md.
    n=0
    for i in range(33):
        for j in range(33-i):
            a,b=Q(i,32),Q(j,32)
            p=[1-a-b,a,b]
            assert min(p)>=0 and sum(p)==1
            assert (abs(p[0]-1)+sum(p[1:]))/2==a+b
            assert max(a,b)<=a+b<=2*max(a,b)
            n+=1
    assert n==561
    print('PASS | 561 Mischungen, Abstand zur Punktverteilung und scharfe Summe der Einzelfehler.')

if __name__=='__main__':
    identitaet()
    fehler()
    statistik()
