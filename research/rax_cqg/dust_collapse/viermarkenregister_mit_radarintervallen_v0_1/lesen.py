"""Leser der vier Materialmarken. Benötigt nur Messmeldungen und die Protokollkonstanten."""
import json
import sys
from fractions import Fraction as F
from itertools import combinations, permutations
from intervall import I

P = F(6404996091208457,10**16)
MODEL = "runde_Schale_homolog_inertial"
SURFACE = "Schale-S"
RADAR = "reziproker_Lichtweg"
MASK = "gleicher_Winkelkanal"
SEP = "GETRENNT"
UNSURE = "OFFEN"
FITS = "KAPPE_KANN_VIER_ENTHALTEN"


def det(m):
    a,b,c=m
    return (a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])
            +a[2]*(b[0]*c[1]-b[1]*c[0]))


def umzentrum(edges):
    def s(i,j):
        return I.of(0) if i==j else edges[tuple(sorted((i,j)))]
    gram=[[(s(0,i)+s(0,j)-s(i,j))/2 for j in (1,2,3)] for i in (1,2,3)]
    determinant=det(gram)
    if (gram[0][0].lo<=0 or (gram[0][0]*gram[1][1]-gram[0][1].square()).lo<=0
            or determinant.lo<=0):
        return UNSURE,None
    rhs=[s(0,i)/2 for i in (1,2,3)]
    coeff=[]
    for col in range(3):
        m=[row.copy() for row in gram]
        for i in range(3):
            m[i][col]=rhs[i]
        coeff.append(det(m)/determinant)
    if min(q.lo for q in [*coeff,1-sum(coeff)])<=0:
        return UNSURE,None
    radius2=sum(x*y for x,y in zip(coeff,rhs))
    if radius2.lo<=0:
        return UNSURE,None
    ratios=[]
    for i,j,k in combinations(range(4),3):
        a,b,c=s(i,j),s(i,k),s(j,k)
        denom=2*(a*b+a*c+b*c)-a.square()-b.square()-c.square()
        if denom.lo<=0:
            return UNSURE,None
        ratios.append(1-(a*b*c)/(denom*radius2))
    bound=I(min(q.lo for q in ratios),min(q.hi for q in ratios))
    threshold=(2*P-1)**2
    if bound.lo>threshold:
        return SEP,bound
    if bound.hi<=threshold:
        return FITS,bound
    return UNSURE,bound


def flaechen(edges):
    """Direkte Abstände des Umzentrums zu den vier gegenüberliegenden Ebenen."""
    def edge(i,j):
        return edges[tuple(sorted((i,j)))]
    ratios=[]
    for a,b,c in combinations(range(4),3):
        d,=set(range(4))-{a,b,c}
        x,y,z=edge(a,b),edge(a,c),edge(a,d)
        side=edge(b,c)
        u,v,w=(x+y-side)/2,(x+z-edge(b,d))/2,(y+z-edge(c,d))/2
        t=x*y-u.square()
        volume=det([[x,u,v],[u,y,w],[v,w,z]])
        height=z*t-y*(x-u)*v-x*(y-u)*w
        if min(x.lo,t.lo,volume.lo,height.lo)<=0:
            return None
        h2=height.square()
        ratios.append(1/(1+x*y*side*volume/h2))
    return I(min(q.lo for q in ratios),min(q.hi for q in ratios))


def geometrie(edges):
    _,primary=umzentrum(edges)
    second=flaechen(edges)
    if primary is None and second is None:
        return UNSURE,None
    bound=second if primary is None else primary if second is None else primary.intersect(second)
    if bound.lo>(2*P-1)**2:
        return SEP,bound
    if bound.hi<=(2*P-1)**2:
        return FITS,bound
    return UNSURE,bound


def nachweis(bedingung,grund):
    if not bedingung:
        raise ValueError(grund)


def radar(meas, ids, dt):
    bins={}
    for r in meas:
        a,b=r["sender"],r["spiegel"]
        nachweis(a in ids and b in ids and a!=b and r["rueckkehr"]==a,"falsches Radarpaar")
        epoch=F(r["epoche"])
        nachweis(epoch in (0,dt) and r["schale"]==SURFACE and r["kanal"]==RADAR,
                 "Radarschnitt oder Kanal")
        pair=tuple(sorted((ids.index(a),ids.index(b))))
        key=(epoch,pair)
        nachweis(key not in bins and len(r["dauer"])==2,"doppelte Messung oder Zeitformat")
        t=I(*map(F,r["dauer"]))
        nachweis(t.lo>=0 and t.hi>0,"nichtpositive Dauer")
        bins[key]=t
    pairs=list(combinations(range(4),2))
    nachweis(len(bins)==12,"sechs Paare mit zwei Sendeepochen erforderlich")
    # h>=0. Alle Weltlinien bestehen während des Abschlusses bei 11dt/2.
    h=I(0,2/(11*dt))
    for pair in pairs:
        a,b=bins[0,pair],bins[dt,pair]
        try:
            low=(1-b.hi/a.lo)/dt if a.lo>0 else F(0)
            h=h.intersect(I(low,(1-b.lo/a.hi)/dt))
        except ValueError:
            raise ValueError("keine gemeinsame Kontraktionsrate") from None
    # Die Abschlusszeit muss vor dem Verschwinden des Radius liegen.
    nachweis(h.lo<2/(11*dt),"Schale vor Abschluss kollabiert")
    chords={}
    for pair in pairs:
        a,b=bins[0,pair],bins[dt,pair]
        d=a.intersect(b/(1-dt*h))
        if h.hi*d.hi>=1:
            return {"status":UNSURE,"grund":"Lichtweg nicht positiv eingeschlossen","h":h.report()}
        y=(1-d*h).sqrt()
        chords[pair]=d.square()/(y*(1+y).square())
    # Kanonische sechs Intervalle vermeiden labelabhängige Rundungsbreiten.
    def signature(order):
        box=[chords[tuple(sorted((order[i],order[j])))] for i,j in pairs]
        return tuple((q.lo,q.hi) for q in box)
    key=min(signature(order) for order in permutations(range(4)))
    status,k2=geometrie({ij:I(*ends) for ij,ends in zip(pairs,key,strict=True)})
    return {"status":status,"h":h.report(),"k2":k2.report() if k2 else None,
            "sehnenquadrate":{"|".join(sorted([ids[i],ids[j]])):v.report() for (i,j),v in chords.items()}}


def auslesen(packet):
    nachweis(packet["modell"]==MODEL and packet["schale"]==SURFACE and packet["sync"]=="gemeinsamer_Schnitt"
             and packet["uhrtyp"]=="gleiche_Borduhren" and packet["kanal"]==MASK,"fremde Präparation")
    ids=sorted(packet["marken"])
    nachweis(len(ids)==4 and len(set(ids))==4 and all(isinstance(x,str) and x and "|" not in x for x in ids),
             "vier verschiedene Material-IDs erforderlich")
    dt=F(packet["zweite_epoche"])
    nachweis(dt>0,"Epochenabstand")
    geom=radar(packet["radar"],ids,dt)
    ack=set()
    closed={}
    for msg in packet["telemetrie"]:
        m=msg["marke"]
        nachweis(m in ids and msg["puls"]=="P-"+m and msg["schale"]==SURFACE and
                 msg["kanal"]==MASK and msg["ziel"]=="Z" and msg["sammlung"]=="nach_Fensterschluss",
                 "fremder Telemetriebeleg")
        if msg["art"]=="ausgeloest":
            nachweis(m not in ack and F(msg["tau"])==5*dt,"doppelte oder zeitfremde Auslösung")
            ack.add(m)
        else:
            nachweis(msg["art"]=="geschlossen" and m not in closed and F(msg["tau"])==11*dt/2,
                     "doppelter oder zeitfremder Abschluss")
            slots={}
            for row in msg["protokoll"]:
                j=row["n"]
                nachweis(type(j) is int and 1<=j<=8 and j not in slots,"fremder oder doppelter Abtasttakt")
                nachweis(F(row["tau"])==5*dt+dt*j/16 and row["pulse"] in ([],["P-"+m]),
                         "falsche Abtastuhr oder Puls-ID")
                slots[j]=bool(row["pulse"])
            nachweis(sum(slots.values())<=1,"mehrere Antworten auf dieselbe Auslösung")
            closed[m]=any(slots.values()) if len(slots)==8 else None
    states={m:("?" if m not in ack or closed.get(m) is None else ("1" if closed[m] else "0"))
            for m in ids}
    bits=set(states.values())
    if bits=={"0"} and geom.get("k2") is not None and F(geom["k2"][0])>0:
        result="MODELLWIDERSPRUCH"
    elif "0" in bits:
        result="VOLLSICHT_AUSGESCHLOSSEN"
    elif bits=={"1"} and geom["status"]==SEP:
        result="VOLLSICHT_IM_MODELLPAAR"
    else:
        result=UNSURE
    return {"geometrie":geom,"register":states,"ausgang":result}


if __name__=="__main__":
    with open(sys.argv[1],encoding="utf-8") as f:
        packets=json.load(f)
    print(json.dumps({key:auslesen(packet) for key,packet in packets.items()},
                     sort_keys=True,indent=2,ensure_ascii=False))
