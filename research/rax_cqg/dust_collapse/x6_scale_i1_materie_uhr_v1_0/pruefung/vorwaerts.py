# SPDX-License-Identifier: Apache-2.0
"""Lokale Vorschrift ohne Datei-, Archiv-, Grössen- oder Zukunftseingabe.
Die Konstanten wurden vor dieser Prüfung an den beiden Zielordnungen kalibriert.
Die Dezimalausgabe dient der Illustration. Der Beweis steht in zertifikat.py.
"""
from fractions import Fraction as Q
from decimal import Decimal as D, localcontext
import json

def gesetz(d,s,e=0,f=0,fest=False):
    """Rational oder als Polynom auswertbar. Gültigkeitsbereich siehe vorwaerts()."""
    if s not in (-1,1): raise ValueError('Zustand')
    if fest:
        u=(10**6*d-1981)/Q(40)
        x=(192586609+1103765*s+(153547+12007*s)*u)/Q(4*10**9) + e
        return x,Q(5,36)*x+f
    x=140*d-Q('0.23')+e
    v=(x-Q('0.03614'))/Q('0.02772')
    a,b=((634963410,705726256) if s==-1 else (641214051,712109274))
    return x,(a+(b-a)*v)/Q(10**11)+f

def signal(x,y):
    return y-Q('.0252')*x-Q('.005476')

TAU={15:Q(196609,65536),17:Q(39,8),20:Q(39,8),
     22:Q(3103509814784168160466873,604462909807314587353088)}
EPS=Q('1e-11')
ZEILEN={16:{0:-8,1:16,2:-9,15:1-EPS},19:{1:-8,2:16,15:-9,16:1},
        21:{2:-8,15:16,16:-9,17:-9,19:1,20:-9,22:Q(20225,256)}}

def dez(x):
    return D(x.numerator)/D(x.denominator)

def uhr(t,j,zeichen):
    c={k:dez(v) for k,v in ZEILEN[j].items()}
    a=sum(c.values())
    b=sum(v*t[i] for i,v in c.items())
    l=19+sum(v*t[i]**2 for i,v in c.items())
    v=l/(2*b) if not a else (b+zeichen*(b*b-a*l).sqrt())/a
    assert v>max(t[i] for i in c) and zeichen*(a*v-b)>0
    assert abs(19+sum(k*(v-t[i])**2 for i,k in c.items()))<D('1e-53')
    return v

def strom(x,y):
    # Durchsatz nur an 16 und 19 als Gewicht interpretiert. Alle anderen
    # Kanten und alle nicht aufgeführten externen Beiträge sind null.
    m=Q(1,8)
    assert 0<y<x<m
    fluss={(0,1):m,(1,2):m,(2,15):x,(15,16):x,(16,18):x-y,(16,19):y,(19,21):y}
    depot={2:m-x,18:x-y,21:y}
    for v in {i for ij in fluss for i in ij}:
        ein=sum(w for (_,j),w in fluss.items() if j==v)
        aus=sum(w for (i,_),w in fluss.items() if i==v)
        assert ein+(m if v==0 else 0)==aus+depot.get(v,0)
    assert sum(depot.values())==m
    return fluss,depot

def vorwaerts(d,s,e=0,f=0,fest=False):
    d,e,f=map(Q,(d,e,f))
    l,h=(1941,2021) if fest else (1901,2099)
    if not (l<=10**6*d<=h and abs(e)<=Q('1e-10') and abs(f)<=Q('1e-11')):
        raise ValueError('Ausserhalb des Prüfbereichs')
    x,y=gesetz(d,s,e,f,fest)
    fluss,depot=strom(x,y)
    r=signal(x,y)
    assert s*r>Q('1e-5')
    p={15:Q(0),17:-EPS*d/2,20:EPS*d/2,22:Q(0)}
    with localcontext() as ctx:
        ctx.prec=80
        t={0:D(0),1:D(1),2:dez(2+Q(32,2**21))}
        t.update({j:dez(TAU[j]+p[j]/2**22) for j in TAU})
        t[16]=uhr(t,16,-1)
        t[19]=uhr(t,19,-1)
        t[21]=uhr(t,21,1 if r>0 else -1)
        return dict(d=str(d),s=s,e=str(e),f=str(f),feste_Vorgabe=fest,
                    w16=str(x),w19=str(y),R=str(r),Kinder=1+int(r>0),
                    x_dez=str(dez(x)),y_dez=str(dez(y)),
                    Speicher={str(i):str(v) for i,v in depot.items()},
                    Uhr={str(i):format(t[i],'.30f') for i in (16,19,21)})

def fortsetzen(anfang,eltern,zahl):
    """Gegebene Antikette und ihr Vorbereich, genau ein gemeinsamer Schritt.
    Die Namen 23 ff. dienen nur der Ausgabe im Nummernschema der Referenz.
    """
    assert zahl in (1,2)
    past={i:{a for a,b in anfang if b==i} for i in eltern}
    assert sorted(map(len,past.values()))==[4,4,4,9]
    assert not any(eltern & r for r in past.values())
    gebiet=eltern.union(*past.values())
    kinder=set(range(23,23+zahl))
    ende=23+zahl
    return anfang|{(i,j) for i in gebiet for j in kinder}|{(i,ende) for i in gebiet|kinder}

def beispiele():
    return [vorwaerts(Q(k,10**6),s,fest=fest)
            for fest in [False,True] for s in (-1,1)
            for k in ([1901,2099] if not fest else [])+list(range(1941,2022,10))+[2000]]

if __name__=='__main__':
    print(json.dumps(beispiele(),indent=2,ensure_ascii=False))

