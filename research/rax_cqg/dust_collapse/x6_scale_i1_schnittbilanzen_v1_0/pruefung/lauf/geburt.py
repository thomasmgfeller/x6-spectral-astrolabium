# SPDX-License-Identifier: Apache-2.0
"""Nur lokale Operationen. Keine Dateien, keine Tabellen, keine Grösse der Endordnung."""
from fractions import Fraction as Q
from math import isqrt

S=2**21
H=Q(1,2**20)
U=frozenset((0,1,2,3,15,16,19))
TAU=Q(19,6)

def layer(r):
    return (1,-9,16,-8,0)[min(r,4)]

def basis(past):
    """Kopplungen zum eben entstehenden Ereignis ohne Sonderkorrekturen."""
    return {k:layer(sum(k in p for p in past.values())) for k in past}

def kind(past,zeit,w21,s):
    """Wurzel des Hauptkinds und Gewicht aus dem Vertrag bei 21."""
    assert set(past)==set(zeit) and 21 in past and s in (-1,1)
    assert set(past)-set().union(*past.values())=={4,5,6,21}
    m=(3+s)//2
    b=layer(m)
    z=basis({i:past[i] for i in past[21]})
    z[22]+=Q(19969,256)
    G21=sum(c*(zeit[21]-zeit[i]) for i,c in z.items())
    c=basis(past)
    A=sum(c.values())
    B=sum(a*zeit[i] for i,a in c.items())
    C=19+sum(a*zeit[i]*zeit[i] for i,a in c.items())
    assert A>0 and C*A<B*B
    r=10**68
    g=Q(isqrt((B*B-A*C)*r*r//1),r)
    t=(B+g)/A
    assert t>max(zeit.values()) and A*t-B==g and g>19
    x=t-zeit[21]
    w=(w21*G21-b*H*x)/(m*x+b*g)
    assert 0<w<1
    return t,w,w*g

def ausgang(t,impuls,eta):
    if not -1<eta<1: raise ValueError('Endzeit ausserhalb der strikten Ordnung.')
    return t+(1+eta)*impuls/H,H/2

def cwert(i,k,past):
    c=layer(sum(i in p for p in past.values()))
    return c-Q(int((i,k) in ((15,16),(16,18))),10**11)

def nachricht(k,past,felder,reaktion):
    """Lokale Meldung am Ziel k. Nur Beiträge aus U sind relevant."""
    assert set(felder)==set(past)|{k}
    t,w=felder[k]
    innen=[i for i in past if i in U]
    eingang={i:cwert(i,k,past)*w*(t-felder[i][0]) for i in innen}
    if k in U:
        assert set(innen)==set(past)
        return (t,reaktion+sum(eingang.values())),eingang
    return None,eingang

def zusammen(*pakete):
    """Jede Zielmeldung einmal zählen, auch bei mehreren Wegen."""
    erg={}
    for p in pakete:
        for k,v in p.items():
            if k in erg and erg[k]!=v:raise ValueError('Verschiedene Angaben für ein Ziel.')
            erg[k]=v
    return erg

def moment(paket):
    """Drei Basisfunktionen bis zur Zusammenführung. Gewichtung erst dort."""
    soll=[Q(0)]*3
    ist=[Q(0)]*3
    rest={}
    for i,(start,_) in paket.items():
        if start is not None:rest[i]=start[1]
    for j,(_,eingang) in paket.items():
        for i,v in eingang.items():
            rest[i]-=v
            if j not in U:
                ti=paket[i][0][0]
                for d in range(3):ist[d]+=ti**d*v
    for i,ri in rest.items():
        ti=paket[i][0][0]
        for d in range(3):soll[d]+=ti**d*ri
    return tuple(ist),tuple(a+b for a,b in zip(ist,soll)),rest

def gamma16(past,zeit):
    """Am Ort 16 mit eigener Zeit und seiner Vergangenheit verfügbar."""
    return -sum(cwert(i,16,past)*(zeit[16]-zeit[i])*(zeit[16]**2-zeit[i]**2)
                for i in past)/19

def projiziere(m,gamma):
    return m[0],m[2]-gamma*m[1]-TAU*(TAU-gamma)*m[0]

def uhr16(t):
    # Grössere zulässige Uhr als einzige Nullstelle nach 15.
    p={0:-8,1:16,2:-9,15:1-Q(1,10**11)}
    def f(v):
        return 19+sum(c*(v-t[i])**2 for i,c in p.items())
    l,h=t[15],Q(6)
    assert f(l)>0 and f(h)<0 and sum(c*(l-t[i]) for i,c in p.items())<0
    for _ in range(240):
        z=(l+h)/2
        if f(z)>0:l=z
        else:h=z
    return (l+h)/2

def uhr19(t):
    p={1:-8,2:16,15:-9,16:1}
    gap=19+sum(c*(t[16]-t[i])**2 for i,c in p.items())
    steigung=2*sum(c*(t[16]-t[i]) for i,c in p.items())
    assert sum(p.values())==0 and steigung<0 and gap>0
    return t[16]-gap/steigung

def frueh(start,W,t3,w19):
    """Drei Anfangsreaktionen, Stellwert und zwei lokale Entscheidungen.
    Mathematisch exakte Form mit exakten Wurzeln. Hier rationale Einschliessung von t16.
    Diese Auswertung entspricht einer Zusammenführung nach 3 und 19."""
    j0,j1,j2=start
    t={0:Q(),1:Q(1),2:2+Q(32,S),3:t3,15:Q(196609,65536)}
    t[16]=uhr16(t)
    t[19]=uhr19(t)
    c={0:{},1:{0:1},2:{0:-9,1:1},3:{0:16,1:-9,2:1},
       16:{0:-8,1:16,2:-9,15:1-Q(1,10**11)},19:{1:-8,2:16,15:-9,16:1}}
    def innere(j,f):
        return sum(v*(t[j]-t[i])*(f(t[j])-f(t[i])) for i,v in c[j].items())
    quad=lambda x:x*x
    g16=-innere(16,quad)/19
    beta=innere(19,quad)+19*g16
    def g(x):return (x-TAU)*(x+TAU-g16)
    start4=[j0,j1,j2,S*(t3-TAU)-(W-2048)]
    q=sum(start4)
    k=sum(g(t[i])*s+Q(1,8)*innere(i,g) for i,s in enumerate(start4))+beta*w19
    return q,k
