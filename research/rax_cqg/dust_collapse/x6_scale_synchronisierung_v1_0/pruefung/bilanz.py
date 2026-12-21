# SPDX-License-Identifier: Apache-2.0
"""Rationale Tests der Speichergrenze, des Lesers und der Energiereserven."""
from fractions import Fraction as F
from itertools import product
import json

def rank(m):
    a=[list(map(F,row)) for row in m]
    d=0
    for j in range(len(a[0])):
        k=next((k for k in range(d,len(a)) if a[k][j]),None)
        if k is None:continue
        a[k],a[d]=a[d],a[k]
        p=a[d][j]
        a[d]=[x/p for x in a[d]]
        for k in range(len(a)):
            if k!=d:
                a[k]=[x-a[k][j]*y for x,y in zip(a[k],a[d])]
        d+=1
    return d

def eingeschraenkt(cols):
    # Reihenfolge (q1,p1,q2,p2,...). Spalten sind Tangentialrichtungen.
    def omega(v,w):
        return sum(v[i]*w[i+1]-w[i]*v[i+1] for i in range(0,len(v),2))
    r=rank([[omega(v,w) for v in cols] for w in cols])
    n=rank(cols)
    return n,r,n-r,2*n-r

def einheit(n,j,f=1):
    return [f*int(i==j) for i in range(n)]

def run(old):
    # Multiplikation mit symplektischen Nutzlastflüssen ändert die Ränge nicht.
    zeilen={}
    for modus,m,idx in [('ein_Versatz',8,[6]),('zwei_Versaetze',10,[6,8])]:
        cols=[einheit(m,j) for j in range(6)]+[einheit(m,j,4 if m==8 else 1) for j in idx]
        n,r,k,dim=eingeschraenkt(cols)
        assert (n,r,k,dim)==(6+len(idx),6,len(idx),m)
        zeilen[modus]=dict(Eingangsparameter=n,Rang=r,Nullitaet=k,Ausgangsdimension_mindestens=dim)
    assert eingeschraenkt([einheit(8,j) for j in range(8)])[:2]==(8,8)
    # Wirkung entlang der A-Familie legt den Übertragungsfaktor fest.
    assert 4*F(1,64)==F(1,16)
    grenze=F(35,4)*F(1,16)
    reserve=3-4*grenze
    faktor=F(7,12)+F(105,32)**2/(64*reserve)+(F(35,16)*F(1,4)*F(26,25))**2/256
    assert reserve==F(13,16) and faktor<F('0.793')
    potential=F(69,25)-2*grenze
    assert potential==F(1333,800)
    # Schalterzeiten relativ zum Einsetzen des Kontakts. Phasen aus exakten Messwerten.
    rows=['Modell;delta;epsilon;z_Versatz;Speicher_b;Eintritt;Austritt;Leser;delta_dekodiert;epsilon_dekodiert']
    for v in ['A*','A','B','C']:
        used=set()
        grid={'A*':1024,'A':1024,'B':2,'C':512}[v]
        offsets=[F(i,128) for i in range(-8,9)] if v in ('B','C') else [F(0)]
        for delta,e in product([F(i,grid) for i in range(-16,17)],offsets):
            eta,b=(4*delta,F(0)) if v.startswith('A') else (e,delta)
            tin=F(1,8)-eta
            tout=F(5,8)-eta
            tles=F(3,4)-eta
            assert F(1,16)<=tin<tout<=F(11,16) and tles-tout==F(1,8)
            assert F(11,16)<=tles<=F(13,16)
            assert (tles,b) not in used
            used.add((tles,b))
            dd,ee=((F(3,4)-tles)/4,F(0)) if v.startswith('A') else (b,F(3,4)-tles)
            assert (dd,ee)==(delta,e)
            rows.append(';'.join(map(str,(v,delta,e,eta,b,tin,tout,tles,dd,ee))))
        assert len(used)==33*len(offsets)
        # Exakte Abstände der endlich vielen Messwerte für die Rundungsgrenzen.
        times=sorted({t for t,_ in used})
        shifts=sorted({b for _,b in used})
        assert len(used)==len(times)*len(shifts)
        assert {b-a for a,b in zip(times,times[1:])}=={F(1,256) if v.startswith('A') else F(1,128)}
        if v in ('B','C'):
            assert {b-a for a,b in zip(shifts,shifts[1:])}=={F(1,grid)}
            assert 2**9<len(used)<=2**10
    count=len(rows)-1
    assert count==1188
    # Fehlender Zeitstempel, verspäteter Anflug und unvollständiges Löschen.
    eps=F(1,128)
    assert F(3,4)-4*F(1,512)==F(3,4)-eps
    assert 4*F(17,1024)>F(1,16)
    assert F(1,8)-4*F(17,1024)<F(1,16)
    assert rank([[1,0],[0,0]])==1 and rank([[1,0],[0,1]])==2
    # Der Vierstossnachweis bleibt unverändert im alten Protokoll.
    vor=json.loads((old/'daten'/'Vierstoesse.json').read_text())
    wlo,whi=map(F,vor['Arbeit'])
    assert wlo<whi<-F(7,2000)
    el,eh=F(5,2)+wlo,F(5,2)+whi
    assert F('2.496486831604')==el and F('2.496486831621')==eh
    return dict(Speicherrang=zeilen,Leserfaelle=count,Leserintervall=['11/16','13/16'],
                Reserve_C=str(reserve),Cauchy_C=str(faktor),Potentialreserve_C=str(potential),
                Arbeit_W4=vor['Arbeit'],Auslauf_W4=['2.496486831604','2.496486831621'],
                Fehler_A_bei_unbekanntem_epsilon=str(-eps/4),
                Fehler_A_Stern_bei_unbekanntem_epsilon=str(eps),
                Ausserhalb_der_Freigabe='delta=17/1024'),('\n'.join(rows)+'\n').encode()

