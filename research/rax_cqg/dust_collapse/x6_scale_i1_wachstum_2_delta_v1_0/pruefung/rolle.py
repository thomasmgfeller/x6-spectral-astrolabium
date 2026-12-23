# SPDX-License-Identifier: Apache-2.0
"""I1.18 · Rollen bei 2, positive Anschlüsse und alle linearen Erweiterungen."""
from collections import Counter
from fractions import Fraction as Q
from itertools import permutations, product
from pathlib import Path
import sys

if not __debug__:
    raise SystemExit('Ohne Optimierung starten.')

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.joinpath(*(['ref']*13))))
from abschluss import sende, angebote  # I1.6, lokale Regel für die Enden

C = frozenset({4,5,6})
# Nur die unveränderten übrigen Aufgaben im Stamm. Einträge sind Eltern.
FEST = {0:(),1:(0,),2:(1,),3:(2,),7:(14,18,19,22),8:(7,),9:(8,),10:(9,),
        14:(12,13),15:(2,),16:(15,),17:(0,),18:(16,17,20),19:(16,),
        20:(0,),21:(19,22),22:(1,17,20)}
BASIS = {j:frozenset(a) for j,a in FEST.items()}

def verteilung(plaetze):
    """Gemeinsame Ausgabe bei 2. Alle Atome mit exakten Wahrscheinlichkeiten."""
    assert len(plaetze)==3
    return {frozenset((i, 'E' if i==u else 'P') for i in plaetze):Q(1,3)
            for u in plaetze}

def bereit(I, rollen, s, post):
    """Nur schon vorliegende Eltern, Rollenscheine und Meldungen freigeben."""
    aktiv = {j:a for j,a in BASIS.items() if j not in I and a<=I}
    if 3 in I:
        # 3 hat die Zuordnung von 2 erhalten. Jeder Schein wird einmal eingelöst.
        aktiv.update({i:frozenset({3}) for i in rollen.keys()-I})
    da = rollen.keys() & I
    paar = frozenset(i for i in da if rollen[i]=='P')
    einzeln = frozenset(da)-paar
    if len(paar)==2 and 11 not in I:
        aktiv[11] = paar
    if einzeln and 11 in I and 12 not in I:
        aktiv[12] = einzeln | {11}
    if len(da)==3:
        if 13 not in I:
            aktiv[13] = frozenset(da)
        if 21 in I:  # 21 fordert die ihm durch den Zweig bekannte Anzahl an
            for k in range((3+s)//2):
                if 23+k not in I:
                    aktiv[23+k] = frozenset(da) | {21}
    teams = angebote(post)
    if teams:
        team, = teams
        for j in ('T','U'):
            if j not in I:
                aktiv[j] = team
    return aktiv

def alle(atom,s):
    """Breitensuche. Eltern und Vergangenheit werden erst beim Schritt festgelegt."""
    rollen = dict(atom)
    u, = (i for i in rollen if rollen[i]=='E')
    W = Counter({frozenset():1})
    direkt, vor, post = {}, {}, {}
    kanten = {}
    ideale = schritte = 0
    while W:
        neu = Counter()
        for I,zahl in W.items():
            ideale += 1
            aktiv = bereit(I,rollen,s,[post[i] for i in I if post[i] is not None])
            if not aktiv:
                assert len(W)==1 and I==vor.keys()
                assert len(I)==23+(3+s)//2+2
                # Zähle vollständige Wege über die Geburtskante von u.
                rest = {I:1}
                rang = Counter()
                frueh = 0
                for A,(praefix,optionen) in reversed(kanten.items()):
                    assert set(optionen)=={i for i,p in vor.items() if i not in A and p<=A}
                    rest[A] = sum(rest[A|{k}] for k in optionen)
                    if u in optionen:
                        anzahl = praefix*rest[A|{u}]
                        rang[len(A&C)+1] += anzahl
                        if 11 in A:
                            frueh += anzahl
                assert sum(rang.values())==rest[frozenset()]==zahl
                assert 0<frueh<rang[3] and rang[1]==rang[2]==rang[3]-frueh
                return direkt,vor,(ideale,schritte,zahl,rang[1],rang[2],rang[3],frueh)
            kanten[I] = zahl,tuple(aktiv)
            for j,a in aktiv.items():
                schritte += 1
                assert j not in I and a<=I
                p = a.union(*(vor[i] for i in a))
                assert a==p.difference(*(vor[i] for i in p))
                assert direkt.setdefault(j,a)==a and vor.setdefault(j,p)==p
                # Ein Ende erzeugt im Versuch keine weitere Meldung.
                marken = {2:s} if 2 in p else {}
                msg = None if j in ('T','U') else sende(j,{i:vor[i] for i in p|{j}},marken)
                assert post.setdefault(j,msg)==msg
                neu[I|{j}] += zahl
        W = neu

def umbenennen(d,pi):
    return {pi.get(j,j):frozenset(pi.get(i,i) for i in a) for j,a in d.items()}

def vergleich(s,vor):
    """Erst der Vergleich liest die Referenzkopplungen. Beide Enden getrennt."""
    sys.path.insert(0, str(ROOT/'ref'/'ref'/'ref'))
    from auswahl import regel, EXTRA
    e,c,_,_ = regel(s)
    soll = {**c,**{(i,e+1):v for (i,j),v in c.items() if j==e}}
    p = umbenennen(vor,{'T':e,'U':e+1})
    ist = {(i,j):(1,-9,16,-8,0)[min(4,sum(i in p[k] for k in a))]+EXTRA.get((i,j),0)
           for j,a in p.items() for i in a}
    assert soll==ist

def pruefe():
    gesetz = verteilung(C)
    gruppe = [dict(zip(sorted(C),p)) for p in permutations(sorted(C))]
    assert sum(gesetz.values())==1 and len(gesetz)==3
    assert not any(all(pi[i]==i for pi in gruppe) for i in C)
    # Welche deterministischen binären Rollenvektoren sind invariant?
    bits = list(product(range(2),repeat=3))
    fest = [b for b in bits if all(tuple(b[pi[i]-4] for i in sorted(C))==b for pi in gruppe)]
    assert fest==[(0,0,0),(1,1,1)]
    for atom in gesetz:
        bilder = Counter(frozenset((pi[i],r) for i,r in atom) for pi in gruppe)
        assert bilder==Counter({a:2 for a in gesetz})
        assert all(gesetz[a]==gesetz[atom] for a in bilder)
    for i in C:
        assert sum(q for a,q in gesetz.items() if (i,'E') in a)==Q(1,3)
        for j in C-{i}:
            assert not any((i,'E') in a and (j,'E') in a for a in gesetz)
    print('PASS | S3 | 0 feste Einzelplätze | 3 Atome je 1/3 | Stabilisator je 2 Elemente')
    for s in (-1,1):
        laeufe = {a:alle(a,s) for a in gesetz}
        for a,(direkt,vor,daten) in laeufe.items():
            for pi in gruppe:
                b = frozenset((pi[i],r) for i,r in a)
                assert laeufe[b]==(umbenennen(direkt,pi),umbenennen(vor,pi),daten)
            if (6,'E') in a:
                vergleich(s,vor)
        print('PASS | N', (51+s)//2, '| je Zuteilung | Ideale Schritte Folgen', *daten[:3],
              '| Rang 1 2 3', *daten[3:6], '| 11 vor Einzel', daten[6])

if __name__=='__main__':
    pruefe()
