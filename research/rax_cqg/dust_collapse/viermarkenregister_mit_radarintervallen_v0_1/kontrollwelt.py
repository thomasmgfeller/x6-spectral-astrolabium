"""Vorwärtsversuch in flacher 3+1-Raumzeit. Der Leser erhält keine Orts- oder Geschwindigkeitsdaten."""
from fractions import Fraction as F
from itertools import combinations
from intervall import I

MARKEN=("A","B","C","D")
KAPPE=F(6404996091208457,10**16)
EPOCHEN=(0,2)
SLOTS=(("vorbereitet",F(-1)),("radar0",F(0)),("radar2",F(2)),("ausloesung",F(10)),
       *(("abfrage"+str(j),F(10)+F(j,8)) for j in range(1,8)),("abschluss",F(11)))


def dot(a,b):
    return sum(x*y for x,y in zip(a,b,strict=True))


def diff(a,b):
    return [x-y for x,y in zip(a,b,strict=True)]


def cross(a,b):
    return [a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]]


def ecken(t):
    c,s=(1-t*t)/(1+t*t),2*t/(1+t*t)
    return [(c-s,c+s,F(1)),(1,-1,-1),(-1,1,-1),(-1,-1,1)]


def bewegung(z):
    return 2*z/(1+3*z*z),(1-3*z*z)/(1+3*z*z)


def position(p,t,eta):
    return [(1-eta*t)*x for x in p]


def flug(p,q,start,eta):
    abstand=diff(position(q,start,eta),position(p,start,eta))
    v=[-eta*x for x in q]
    a=1-dot(v,v)
    b=dot(abstand,v)
    d2=sum(I.of(x).square() for x in abstand)
    zeit=(b+(I.of(b).square()+a*d2).sqrt())/a
    if zeit.lo<=0:
        raise ValueError("kein positiver Lichtweg")
    return zeit


def kegelachse(points):
    values=[]
    for i,j,k in combinations(range(4),3):
        a,b,c=(points[l] for l in (i,j,k))
        n=cross(diff(b,a),diff(c,a))
        # Von der Facette in Richtung des Ursprungs: die sichtbare Kappe öffnet sich nach innen.
        if dot(n,a)>0:
            n=[-x for x in n]
        d=F(dot(n,a)**2,3*dot(n,n))
        values.append((d,n))
    return min(values,key=lambda item:item[0])


def akzeptiert(point,axis):
    if axis is None:
        return True
    value=dot(point,axis)
    return value>=0 or value**2<=(1-2*KAPPE)**2*dot(point,point)*dot(axis,axis)


def ordnung(points,eta,g):
    """Markierte endliche Kontrollordnung der Stationsuhren samt Synchronisation und Sammlung."""
    events={}
    for ident,x in zip(MARKEN,points):
        for phase,tau in SLOTS:
            t=tau/g
            events[ident+"."+phase]=(t,position(x,t,eta))
    events["Z"]=(F(14),[0,0,0])
    rel=set()
    for a,(ta,xa) in events.items():
        for b,(tb,xb) in events.items():
            dt=tb-ta
            if dt>0 and dot(diff(xa,xb),diff(xa,xb))<=dt**2:
                rel.add((a,b))
    # Synchronisationsblitz im Zentrum zur Laborzeit -sqrt(3).
    # Jede Weltlinie ist zeitartig und geht beim eigenen Nulltakt genau durch dessen Lichtfront.
    assert all(dot(x,x)==3 and 3*eta*eta<1 and g*g==1-3*eta*eta for x in points)
    rel.update(("S",ident+"."+phase) for ident in MARKEN for phase,tau in SLOTS if tau>=0)
    rel.add(("S","Z"))
    assert all((a,d) in rel for a,b in rel for c,d in rel if c==b)
    assert all((x+".ausloesung","Z") in rel and (x+".abschluss","Z") in rel for x in MARKEN)
    for ident,x in zip(MARKEN,points):
        for tau in [F(10),F(11)]:
            t=tau/g
            r2=dot(position(x,t,eta),position(x,t,eta))
            assert 14>t and (14-t)**2>r2  # direkter Lichtweg und positive Wartezeit beim Sammler
    return sorted([list(pair) for pair in rel])


def modell(t,z,breite,axis):
    points=ecken(t)
    eta,g=bewegung(z)
    radio=[]
    for tau in EPOCHEN:
        start=I.of(F(tau)/g)
        for i,j in combinations(range(4),2):
            out=flug(points[i],points[j],start,eta)
            back=flug(points[j],points[i],start+out,eta)
            duration=g*(out+back)
            tick=duration.lo//breite
            assert tick==duration.hi//breite and tau+duration.hi<10
            radio.append(dict(sender=MARKEN[i],spiegel=MARKEN[j],rueckkehr=MARKEN[i],
                              epoche=str(tau),schale="Schale-S",kanal="reziproker_Lichtweg",
                              dauer=[str(tick*breite),str((tick+1)*breite)]))
    audit=ordnung(points,eta,g)
    bits=[akzeptiert(point,axis) for point in points]
    messages=[]
    for ident,hit in zip(MARKEN,bits,strict=True):
        common=dict(marke=ident,puls="P-"+ident,schale="Schale-S",kanal="gleicher_Winkelkanal",
                    ziel="Z",sammlung="nach_Fensterschluss")
        messages.append(dict(**common,art="ausgeloest",tau="10"))
        # Acht fortlaufende lokale Integrationsfenster, einschliesslich leerer Zeilen.
        slots=[dict(n=j,tau=str(10+F(j,8)),pulse=["P-"+ident] if hit and j==1 else [])
               for j in range(1,9)]
        messages.append(dict(**common,art="geschlossen",tau="11",protokoll=slots))
    packet=dict(modell="runde_Schale_homolog_inertial",schale="Schale-S",sync="gemeinsamer_Schnitt",
                uhrtyp="gleiche_Borduhren",kanal="gleicher_Winkelkanal",marken=list(MARKEN),
                zweite_epoche="2",radar=radio,telemetrie=messages)
    truth=dict(h=str(eta/g),k2=str(kegelachse(points)[0]),treffer=sum(bits),
               quadrate={"|".join((MARKEN[i],MARKEN[j])):str(dot(diff(points[i],points[j]),diff(points[i],points[j])))
                         for i,j in combinations(range(4),2)})
    return packet,truth,audit
