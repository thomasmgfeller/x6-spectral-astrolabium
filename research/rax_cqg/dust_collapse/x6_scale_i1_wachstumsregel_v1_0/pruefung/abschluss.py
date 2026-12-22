# SPDX-License-Identifier: Apache-2.0
"""Endereignis aus positiven Meldungen. Python 3.12, nur Standardbibliothek.

Die Regel erhält lokal die Ordnung der strikten Vergangenheit und die dort
gesetzte Schaltermarke s. Die numerischen Namen in pruefe sind Testdaten.
"""
from collections import defaultdict
from functools import lru_cache
from hashlib import sha256
from itertools import combinations, permutations, product
from pathlib import Path
from random import Random
import json

if not __debug__:
    raise RuntimeError('Ohne Optimierung starten.')

MODEL = Path(__file__).resolve().parent/'ref'/'ref'/'old'/'i13'/'Modell.json'
DIGEST = '785552f24efe425bea60fc159e3a3c70e9a8b6fb46916f0ce32041d465006ea3'


def eltern(past, lower):
    """Maximale Elemente einer bereits bekannten Vergangenheit."""
    return past - frozenset().union(*(lower[i] for i in past))


def meldung(v, lower, marken):
    """lower enthält nur die strikte Vergangenheit von v samt deren Ordnung."""
    direkt = eltern(frozenset(lower), lower)
    klassen = defaultdict(set)
    for i in direkt:
        klassen[lower[i]].add(i)
    for schluessel, gruppe in klassen.items():
        if len(gruppe) < 2:
            continue
        # Der Schalter muss in der gemeinsamen Vergangenheit der Gruppe liegen.
        quellen = schluessel & marken.keys()
        if len(quellen) != 1:
            continue
        quelle, = quellen
        s = marken[quelle]
        assert s in (-1,1)
        aussen = direkt - gruppe
        if len(aussen)==1:
            return ('H',v,quelle,s,schluessel,frozenset(gruppe),aussen)
        if not aussen and s==1:
            return ('R',v,quelle,s,schluessel,frozenset(gruppe),aussen)
    return None


def angebote(post, paarregel=True):
    """Alle bereits möglichen Elternmengen. Auf spätere Post wird nicht getestet."""
    haupt = defaultdict(set)
    rein = []
    for typ,v,q,s,key,g,b in post:
        if typ=='H':
            haupt[q,s,key,g,b].add(v)
        else:
            rein.append((v,q,s,key,g))
    result = set()
    for (q,s,key,g,b), pool in haupt.items():
        m = (3+s)//2
        for team in combinations(pool,m):
            # Genau ein Vertreter für jede Mehrfachheit 2,...,|g| beim Paar.
            zahlen = range(2,len(g)+1) if m==2 and paarregel else ()
            rollen = [[v for v,r,t,k,f in rein
                       if (r,t,k)==(q,s,key) and f<=g and len(f)==j]
                      for j in zahlen]
            for antwort in product(*rollen):
                result.add(frozenset(team+antwort))
    return result


def sende(v, past, marken):
    return meldung(v, {i:past[i] for i in past[v]},
                   {i:marken[i] for i in past[v] if i in marken})


def netz(V,E):
    p = {v:frozenset(i for i,j in E if j==v) for v in V}
    assert all(i in V and j in V and p[i]<p[j] and j not in p[j] for i,j in E)
    return p


def alle_enden(p, alt, ideal):
    """Unabhängige Kontrolle aller Erweiterungen des alten Vorgängerideals."""
    frei = sorted(p.keys()-alt)
    assert len(frei)==9
    assert all(p[i]<=alt for i in alt)
    def kern(J):
        return {i:(1,-9,16,-8,0)[min(4,sum(i in p[j] for j in J))] for i in ideal}
    basis = kern(alt)
    varianten = {}
    for bits in product((False,True),repeat=len(frei)):
        J = alt | frozenset(i for i,b in zip(frei,bits,strict=True) if b)
        if all(p[i]<=J for i in J):
            e = eltern(J,p)
            assert e not in varianten
            assert J==e.union(*(p[i] for i in e))
            varianten[e] = (J,kern(J)==basis)
    return varianten


def reihenfolgen(p, T, ziel, marken, paarregel, motiv):
    """Dynamische Programmierung über alle Ideale, einschliesslich freier
    Verzögerung von T. Die Sollvergangenheit dient nur dem Rückvergleich.
    """
    V = frozenset(p)
    soll = ziel.union(*(p[i] for i in ziel))
    alle = {**p,T:soll}
    post = {v:sende(v,p,marken) for v in V}
    @lru_cache(None)
    def lauf(I):
        if T in I:
            bereit = False
        else:
            aktuell = [post[v] for v in I if post[v] is not None]
            auswahl = angebote(aktuell,paarregel)
            assert auswahl == ({ziel} if soll<=I else set())
            bereit = bool(auswahl)
        if len(I)==len(alle):
            return 1,1
        # Unabhängige Geburten dürfen vor, zwischen oder nach Meldungen liegen.
        n = sofort = 0
        for v in alle.keys()-I:
            if alle[v]<=I:
                a,b = lauf(I|{v})
                n += a
                if not bereit or v==T:
                    sofort += b
        assert n>0 and sofort>0
        return n,sofort
    n,sofort = lauf(frozenset())
    # Alle möglichen relativen Reihenfolgen des Motivs. Die Vereinigung der
    # jeweiligen unteren Abschlüsse liefert einen konkreten Präfixzeugen.
    zahl = 0
    for folge in permutations(motiv):
        if any(i in p[j] for k,i in enumerate(folge) for j in folge[:k]):
            continue
        I = frozenset()
        for k,v in enumerate(folge):
            I = I | p[v] | {v}
            assert I & motiv == frozenset(folge[:k+1])
            assert all(p[j]<=I for j in I)
        zahl += 1
    return n,sofort,lauf.cache_info().currsize,zahl


def pruefe(n,E):
    s=2*n-51
    T=n-1
    assert len(E)=={25:190,26:205}[n] and not any(i==T for i,j in E)
    voll = netz(frozenset(range(n)),E)
    p = {i:P for i,P in voll.items() if i!=T}
    marken = {2:s}
    basis = frozenset(range(23,T))
    assert eltern(voll[T],p)==basis
    ideal = p[19]|{19}
    assert ideal=={0,1,2,15,16,19}
    add = frozenset({11,13} if s==1 else set())
    ziel = basis|add
    varianten = alle_enden(p,voll[T],ideal)
    erhalten = sum(int(ok) for _,ok in varianten.values())
    assert len(varianten)==18 and erhalten=={25:7,26:14}[n]
    assert varianten[ziel]==(voll[T]|add,True)
    # Bei 18 und 22 gibt es ebenfalls Wiederholungen, jedoch keinen Schalter
    # in der gemeinsamen Vergangenheit der entsprechenden direkten Eltern.
    assert all(sende(v,p,marken) is None for v in (18,22))
    post = [a for v in p if (a:=sende(v,p,marken)) is not None]
    assert {m[1] for m in post if m[0]=='H'}==basis
    assert {m[1] for m in post if m[0]=='R'}==add
    assert all(m[4]=={0,1,2,3} and m[5]<={4,5,6} for m in post)
    if s==1:
        assert {m[1]:m[5] for m in post if m[0]=='R'}=={11:{4,5},13:{4,5,6}}
    assert angebote(post)=={ziel} and angebote(post,False)=={basis}
    assert all((e in angebote(post))==(e==ziel) for e in varianten)
    print(f'N{n} | 512 Kandidaten, 18 Ideale, {erhalten} kopplungstreu, '
          f'1 Auswahl, Eltern {sorted(ziel)}, Zusatz {sorted(add)}')
    for regel in (True,False):
        neu = ziel if regel else basis
        k,sofort,anz,muster = reihenfolgen(p,T,neu,marken,regel,basis|{11,13,21})
        assert muster=={25:12,26:40}[n]
        print('Paarregel' if regel else 'Grundregel',
              '| Ideale',anz,'| Geburtsfolgen',k,'| sofort',sofort,'| Motivfolgen',muster)
    rng = Random(100+n)
    for _ in range(100):
        f = dict(zip(p,rng.sample(range(100,500),len(p)),strict=True))
        def bild(x):return frozenset(f[i] for i in x)
        pp = {f[v]:bild(P) for v,P in p.items()}
        mm = {f[i]:t for i,t in marken.items()}
        meld = [a for v in pp if (a:=sende(v,pp,mm)) is not None]
        assert angebote(meld)=={bild(ziel)} and angebote(meld,False)=={bild(basis)}
    print(f'PASS N{n} | 100 Umbenennungen, Paarregel und Grundregel.')


if __name__=='__main__':
    raw=MODEL.read_bytes()
    assert sha256(raw).hexdigest()==DIGEST
    model,_=json.loads(raw)
    ordnungen={n:set(map(tuple,model[str(n)]['E'])) for n in (25,26)}
    assert {(i,j) for i,j in ordnungen[25] if max(i,j)<24}=={(i,j) for i,j in ordnungen[26] if max(i,j)<24}
    for n,E in ordnungen.items():
        assert len(E)==len(model[str(n)]['E'])
        pruefe(n,E)
