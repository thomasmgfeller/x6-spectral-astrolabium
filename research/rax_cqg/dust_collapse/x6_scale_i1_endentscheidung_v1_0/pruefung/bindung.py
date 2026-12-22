# SPDX-License-Identifier: Apache-2.0
"""I1.8. Lokale Auslese aus den zwei I1.6-Beträgen und Auswahl der Eltern.
Die Nummern der Ereignisse werden nur im Modelltest benutzt. Keine Suche
nach stationären Werten, kein Zugriff auf die Ergebnisse der Zusatzprobe.
"""
import sys
import json
from collections import defaultdict
from fractions import Fraction as Q
from hashlib import sha256
from itertools import combinations, product
from pathlib import Path
from random import Random

if not __debug__:
    raise SystemExit("Ohne -O starten.")
REF = Path(__file__).resolve().parent / "ref" / "ref"
for name, digest in {
    "abschluss.py": "7baf264b8ecfb36e02ad81bf421e42dd159f4718ce402e3ea0e824dfd412db86",
    "wachstum.py": "46bea47a6651a533ad84f8281e109d7243d0fc1bbfe5f2315a44dcc52af8c150",
    "Felder.json": "03133e1f5b91f35c7022ce5174fdef4339f98b725754175a78381f6eb8a6deb8",
}.items():
    assert sha256((REF / name).read_bytes()).hexdigest() == digest
sys.path.insert(0, str(REF))
from wachstum import ALPHA, BETA, ELL, A, FENSTER, RATEN, vorbereiten, wachse, fmt
from abschluss import MODEL, DIGEST, angebote, eltern, netz, sende

# Der Ausleser braucht nur diese zwei rationalen Konstanten.
# Die Ableitung aus den sechs I1.6-Polynomsätzen prüft auslese().
FAKTOR = 19
SCHWELLE = Q(2059, 10000)


def uebertragung(info):
    """info = (Modus, D, a, s, W). Die beiden originalen Beträge ab 2."""
    return vorbereiten(info)


def lese_s(c16, c19):
    """Nur die zwei Beträge an 15, noch vor dem Setzen von w16."""
    z = FAKTOR * c19 - c16
    if z == SCHWELLE:
        raise ValueError("Grenzfall ausserhalb der nachgewiesenen Signale")
    return 1 if z > SCHWELLE else -1


def runde(z, stellen):
    return tuple(round(h * 10**stellen) * Q(1, 10**stellen) for h in z)


def betragsfelder():
    """Rationale Koeffizienten beider Beträge aus der alten Vorwärtsregel."""
    out = {}
    for key, row in RATEN.items():
        paar = []
        for name, c in (("w16", ALPHA), ("w19", BETA+ELL)):
            p = defaultdict(Q)
            for i, j, k, v in row[name]:
                assert min(i,j,k) >= 0 and i+j+k <= 4
                p[i,j,k] += c*v
            paar.append(dict(p))
        out[key] = tuple(paar)
    return out


def huelle(z, faktor):
    p, q = z
    a = {k:faktor*q.get(k,0)-p.get(k,0) for k in p.keys() | q.keys()}
    mitte = a.pop((0,0,0))
    radius = sum(map(abs,a.values()))
    return mitte-radius, mitte+radius


def auslese():
    p = betragsfelder()
    assert set(p)==set(product("LBU",(-1,1)))
    u = (1,0,0)
    quot = [a[u]/b[u] for a,b in p.values()]
    assert Q("19.6200") < min(quot) < 20 < max(quot) < Q("20.3284")
    assert min(quot)//1 == FAKTOR
    h = {key:huelle(paar,FAKTOR) for key,paar in p.items()}
    a = max(h[m,-1][1] for m in "LBU")
    b = min(h[m,1][0] for m in "LBU")
    assert a < Q(".204884") < Q(".206985") < b
    assert round((a+b)/2,4) == SCHWELLE
    assert min(SCHWELLE-a,b-SCHWELLE) > (1+FAKTOR) * Q(1,20000)
    for m in "LBU":
        h0, h1 = h[m,-1][1],h[m,1][0]
        print(m, "Minus höchstens", fmt(Q(-((-h0*10**6)//1),10**6),6),
              "Plus mindestens", fmt(Q((h1*10**6)//1,10**6),6))

    def signal(d,s):
        return uebertragung(("B",Q(d),Q(0),s,Q(2049)))
    links,rechts = signal(1901,-1),signal(1957,1)
    assert all(runde(links,j)==runde(rechts,j) for j in range(4))
    assert runde(links,3)==(Q(".040"),Q(".013"))
    assert lese_s(*runde(links,4))==-1 and lese_s(*runde(rechts,4))==1
    # Für jeden Einzelbetrag separat ist ein gemeinsamer reeller Wert
    # über den Zwischenwertsatz garantiert.
    for s in (-1,1):
        for j,z in enumerate((Q(".045"),Q(".0132"))):
            assert signal(1901,s)[j] < z < signal(2050,s)[j]
    print("Auslese | 19 C19 - C16, Grenze 0.2059. Vier Dezimalstellen genügen,"
          " 0 bis 3 kollidieren. Einzelkanäle überlappen.")

    # Auf 168 Eingaben auch den tatsächlich vorbereiteten Kanal von I1.6 prüfen.
    anzahl = 0
    for m,s in product("LBU",(-1,1)):
        l,h0 = FENSTER[m]
        raster = product((l,(l+h0)/2,h0),(-A,Q(),A),map(Q,("2048.99","2049","2049.01")))
        for d,a0,w in [(Q(1941),Q(),Q(2049)), *raster]:
            info = m,d,a0,s,w
            erstes = uebertragung(info)
            assert lese_s(*erstes)==lese_s(*runde(erstes,4))==s
            past,felder,kanal = wachse(*info,seed=anzahl)
            assert kanal[2][15]==kanal[15]==erstes
            assert erstes==(ALPHA*felder[16][1],(BETA+ELL)*felder[19][1])
            assert (13 in past["T"])==(s==1)
            anzahl+=1
    assert anzahl==168
    print("PASS | 168 unveränderte I1.6-Kanäle und Schalterwerte.")


def zusaetzlich(v, p, marken):
    """Getrennte Gegenprobe. Reine Gruppenmeldung auch bei negativem s.
    Der Zugriff beschränkt sich auf die abgeschlossene Vergangenheit von v.
    """
    alt = sende(v,p,marken)
    if alt is not None:
        return alt
    direkt = eltern(p[v],p)
    if len(direkt)<2:
        return None
    keys = {p[i] for i in direkt}
    if len(keys)!=1:
        return None
    key, = keys
    quellen = key & marken.keys()
    if len(quellen)!=1:
        return None
    q, = quellen
    assert marken[q]==-1
    return ("R",v,q,-1,key,direkt,frozenset())


def angebot(post, groessen):
    """Zweite Ausgabe mit fest vorgeschriebenen Grössen reiner Gruppen.
    Diese Vorgabe identifiziert das geprüfte Gesetz, sie wird nie angepasst.
    """
    haupt = defaultdict(set)
    rein = defaultdict(set)
    for typ,v,q,s,key,g,b in post:
        if typ=="H":
            haupt[q,s,key,g,b].add(v)
        else:
            assert typ=="R" and not b
            rein[q,s,key].add((v,g))
    optionen = set()
    for (q,s,key,g,b), team in haupt.items():
        listen = [[v for v,f in rein[q,s,key] if f<=g and len(f)==j]
                  for j in groessen]
        for kinder in combinations(team,(3+s)//2):
            for weitere in product(*listen):
                optionen.add(frozenset(kinder+weitere))
    return optionen


def kontrolliere(n,p,namen):
    """Sollrollen dienen nur dem Test. Beide Ausgänge lesen unabhängig."""
    s = 2*n-51
    def bild(I):
        return frozenset(namen[i] for i in I)
    pp = {namen[i]:bild(a) for i,a in p.items()}
    marken = {namen[2]:s}
    kinder = bild(range(23,n-1))
    paar = kinder | (bild((11,13)) if s==1 else frozenset())
    # Die Rolle 13 als einzige reine Dreiergruppe mit Schalter im Vorbereich.
    pure = {namen[11]:bild((4,5)),namen[13]:bild((4,5,6))}
    post = [x for v in pp if (x:=zusaetzlich(v,pp,marken)) is not None]
    assert {x[1]:x[5] for x in post if x[0]=="R"} == pure
    assert {x[1] for x in post if x[0]=="H"} == kinder
    assert all(x[4]==bild(range(4)) for x in post)
    assert all(x[5]==bild((4,5,6)) and x[6]==bild((21,)) for x in post if x[0]=="H")
    alt = {x for v in pp if (x:=sende(v,pp,marken)) is not None}
    assert alt=={x for x in post if x[0]=="H" or s==1}
    assert len(post)==(3 if n==25 else 4)

    def pruefe_optionen(antwort,ziel,vorhanden):
        assert antwort == ({ziel} if ziel<=vorhanden else set())
        for e in antwort:
            ideal = e.union(*(pp[i] for i in e))
            assert eltern(ideal,pp)==e
            assert all(pp[i]<=ideal for i in ideal)
    # Erschöpfend über alle Teilmengen der relevanten Post. Keine Annahme
    # über die Reihenfolge oder das Ende des Eintreffens.
    zahl = 0
    for bits in product((False,True),repeat=len(post)):
        neu = [x for x,b in zip(post,bits,strict=True) if b]
        original = [x for x in neu if x in alt]
        da = {x[1] for x in neu}
        da0 = {x[1] for x in original}
        # Jeder Empfangsstand ist realisierbar, auch wenn irrelevante
        # Geburten hinzukommen.
        ideal = da.union(*(pp[i] for i in da))
        assert ideal & (kinder | pure.keys())==da
        assert all(pp[i]<=ideal for i in ideal)
        # Unveränderte I1.6-Regel. Positive Meldungen sind kopierbar.
        erste = angebote(original)
        zweite = angebote(list(reversed(original)))
        assert erste==zweite
        pruefe_optionen(erste,paar,da0)
        assert erste==angebot(original,(2,3) if s==1 else ())
        assert angebote(original,False)==angebot(original,())
        for req in ((),(2,),(3,),(2,3)):
            ziel = kinder | frozenset(v for v,g in pure.items() if len(g) in req)
            pruefe_optionen(angebot(neu,req),ziel,da)
            pruefe_optionen(angebot(original,req),ziel,da0)
            assert (namen[13] in ziel)==(3 in req)
        zahl+=1
    # Beide Kanäle dürfen unterschiedliche Teilstände an Post sehen.
    # Bei jedem genügenden Teilstand ist die Auswahl aber dieselbe.
    return zahl


def struktur():
    raw = MODEL.read_bytes()
    assert sha256(raw).hexdigest()==DIGEST
    model,_ = json.loads(raw)
    for n in (25,26):
        E = set(map(tuple,model[str(n)]["E"]))
        vor = netz(frozenset(range(n)),E)
        del vor[n-1]
        assert all(n-1 not in z for z in vor.values())
        rng = Random(108+n)
        anzahl = kontrolliere(n,vor,{i:i for i in vor})
        for _ in range(100):
            namen = dict(zip(vor,rng.sample(range(101,1001),len(vor)),strict=True))
            assert kontrolliere(n,vor,namen)==anzahl
        print(f"PASS N{n} | {anzahl} Teilmengen der erweiterten Post, 100 Umbenennungen,"
              " beide I1.6-Ausgänge gleich, vier feste Gegenregeln.")


if __name__=="__main__":
    auslese()
    struktur()
    print("PASS Bindung. In beiden Kopien der Paarregel wird 13 genau bei s=+1 direkt verbunden.")
