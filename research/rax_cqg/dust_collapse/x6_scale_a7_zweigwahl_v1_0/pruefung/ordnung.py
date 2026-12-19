# SPDX-License-Identifier: Apache-2.0
"""Ordnungen, Geburtsdaten und eine endliche gemeinsame Zufallszuteilung.

Die Ereignisnummern dienen zur Prüfung der Archivrollen. Die Auswahl der
Empfänger benutzt nur Wurzel, unmittelbare Vergangenheit und A1-Marke.
Es wird kein kausaler Mechanismus für die Stärke des Impulses postuliert.
"""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from hashlib import sha256
from itertools import combinations, permutations, product
import json
from pathlib import Path

BASIS = Path(__file__).resolve().parent / 'basis'
A, B, LESER = 17, 20, 18
PAAR = frozenset((A, B))
MARKEN = {0: 'Start', 1: 'A1', 2: 'A2', 3: 'Steller1', 7: 'Steller2'}


def _lesen(name, digest):
    raw = (BASIS / name).read_bytes()
    assert sha256(raw).hexdigest() == digest
    return json.loads(raw)


def _isomorphismen(X, Y, vor, nach, marken):
    """Alle Bijektionen zweier Ideale, die Ordnung und Marken erhalten."""
    if len(X) != len(Y):
        return

    def zellen(U):
        z = defaultdict(list)
        for v in sorted(U):
            z[marken.get(v, ''), len(vor[v]), len(nach[v] & U)].append(v)
        return z

    left, right = zellen(X), zellen(Y)
    if left.keys() != right.keys() or any(len(g) != len(right[k]) for k, g in left.items()):
        return
    dom = [v for g in left.values() for v in g]
    for blocks in product(*(permutations(right[k]) for k in left)):
        f = dict(zip(dom, (v for block in blocks for v in block), strict=True))
        # Die Mengen sind vorgängerabgeschlossen. Daher ist dies der volle Test.
        if all({f[u] for u in vor[v]} == vor[f[v]] for v in dom):
            yield f


def _geburt(V, vor, nach, marken):
    """Nichttriviale Klassen der abgeschlossenen Vergangenheiten."""
    offen, gruppen = set(V), []
    while offen:
        v = min(offen)
        offen.remove(v)
        gruppe = [v]
        for u in sorted(offen):
            f = next(_isomorphismen(vor[v] | {v}, vor[u] | {u}, vor, nach, marken), None)
            if f is not None:
                assert f[v] == u
                gruppe.append(u)
                offen.remove(u)
        if len(gruppe) > 1:
            gruppen.append(gruppe)
    return gruppen


def _ideale(V, vor):
    teile = {frozenset()}
    for v in sorted(V, key=lambda u: (len(vor[u]), u)):
        teile |= {X | {v} for X in teile if vor[v] <= X}
    return teile


def _gesetz(X, vor, marken):
    """Zusatzannahme am Start: ein A1-Kanal und genau zwei weitere Plätze.

    Vorab eine faire Permutation von (+1,-1) auf dem Zweierausgang
    ziehen. Die beiden Werte sind relative Vorzeichen und keine Energie.
    Hier steht die Verteilung auf dem bereits sichtbaren Teil der Ausgänge.
    """
    empfaenger = sorted(v for v in X if len(vor[v]) == 1
                        and not vor[next(iter(vor[v]))] and marken.get(v) != 'A1')
    assert len(empfaenger) <= 2
    return Counter(tuple(zip(empfaenger, signs)) for signs in ((1, -1), (-1, 1)))


def _projektion(gesetz, X):
    bild = Counter()
    for fall, anzahl in gesetz.items():
        bild[tuple((v, s) for v, s in fall if v in X)] += anzahl
    return bild


def _ordnung(n, modell, alt, neu):
    V = frozenset(range(n))
    E = set(map(tuple, modell['E']))
    assert len(E) == len(modell['E']) == {25: 190, 26: 205}[n]
    assert all(i in V and j in V and i != j for i, j in E)
    vor = {v: frozenset(i for i, j in E if j == v) for v in V}
    nach = {v: frozenset(j for i, j in E if i == v) for v in V}
    assert all(vor[i] < vor[j] for i, j in E)
    L = {(i, j) for i, j in E if not nach[i] & vor[j]}
    assert len(L) == {25: 40, 26: 45}[n]
    assert vor[A] == vor[B] == {0} and nach[A] == nach[B]
    assert {i for i in V if vor[i] == vor[A]} == {1, A, B}
    assert {v for i, v in L if i == A} == {18, 22}
    assert {v for v in nach[A] if not vor[v] & nach[A]} == {18, 22}
    assert vor[18] == {0, 1, 2, 15, 16, A, B} and vor[22] == {0, 1, A, B}
    assert (18, 7) in L and (22, 7) in L
    frei = _geburt(V, vor, nach, {})
    typ = _geburt(V, vor, nach, MARKEN)
    minimal = _geburt(V, vor, nach, {v: MARKEN[v] for v in (1, 3)})
    extra = [[23, 24]] if n == 26 else []
    assert frei == [[1, A, B], [3, 15], [4, 5, 6, 16]] + extra
    assert typ == minimal == [[4, 5, 6], [A, B]] + extra

    def gruppe(X, marks):
        return list(_isomorphismen(X, X, vor, nach, marks))

    voll = gruppe(V, {})
    zwillinge = [[i, j] for i, j in combinations(sorted(V), 2)
                 if vor[i] == vor[j] and nach[i] == nach[j]]
    assert zwillinge == [[4, 5], [A, B]] + extra
    # Disjunkte Transpositionen ergeben exakt die ganze Gruppe.
    swaps = set()
    for mask in product((0, 1), repeat=len(zwillinge)):
        f = list(range(n))
        for (i, j), tausche in zip(zwillinge, mask, strict=True):
            if tausche:
                f[i], f[j] = j, i
        swaps.add(tuple(f))
    assert swaps == {tuple(f[v] for v in range(n)) for f in voll}
    assert len(gruppe(V, MARKEN)) == len(voll) == 2 ** len(zwillinge)
    a7 = {(15, 16): 'klein', (16, 18): 'klein', (17, 18): 'klein',
          (18, 7): 'klein', (22, 7): 'minus', (22, 21): 'plus'}
    fest = [f for f in voll if {(f[u], f[v]): val for (u, v), val in a7.items()} == a7]
    assert fest == [f for f in voll if f[A] == A]
    teile = {
        'direkte_Kinder_mit_Start': frozenset((0, 1, A, B)),
        'vor_18': vor[18], 'bis_18': vor[18] | {18},
        'vor_22': vor[22], 'bis_22': vor[22] | {22},
        'maximal_ohne_18': V - nach[18] - {18}, 'voll': V}
    ordnungen = {}
    for name, X in teile.items():
        assert all(vor[v] <= X for v in X)
        orders = []
        for marks in ({}, MARKEN):
            G = gruppe(X, marks)
            assert any(f[A] == B and f[B] == A and all(f[i] == i for i in X - PAAR) for f in G)
            orders.append(len(G))
        ordnungen[name] = orders
    assert ordnungen['vor_18'] == ordnungen['bis_18'] == [2, 2]
    assert ordnungen['vor_22'] == ordnungen['bis_22'] == [6, 2]

    ideale = _ideale(V, vor)
    assert len(ideale) == {25: 470, 26: 506}[n]
    gesetze = {X: _gesetz(X, vor, MARKEN) for X in ideale}
    assert gesetze[V] == Counter({((A, -1), (B, 1)): 1, ((A, 1), (B, -1)): 1})
    kanten = 0
    for X in ideale:
        assert gesetze[X] == _projektion(gesetze[V], X)
        for v in X:
            Y = X - {v}
            if Y in ideale:
                assert _projektion(gesetze[X], Y) == gesetze[Y]
                kanten += 1
    beide = [X for X in ideale if PAAR <= X]
    vorher = [X for X in beide if LESER not in X]
    bereit = [X for X in vorher if vor[LESER] <= X]
    assert len(vorher) == {25: 161, 26: 175}[n]
    assert len(bereit) == {25: 94, 26: 108}[n]
    # Alle Transpositionen mit Fixpunkten ausserhalb des Paares in den Präfixen.
    for X in beide:
        f = {v: {A: B, B: A}.get(v, v) for v in X}
        assert all({f[i] for i in vor[j]} == vor[f[j]] and MARKEN.get(j) == MARKEN.get(f[j]) for j in X)
    hist = Counter(len(gruppe(X, MARKEN)) for X in bereit)

    # Feldwerte der gespeicherten Zentren, keine Aussage über beliebige Lösungen.
    def stabilisator(t, w):
        return [f for f in voll if all(t[i] == t[f[i]] and w[i] == w[f[i]] for i in V)]

    archiv = [r['center'] for r in alt if r['n'] == n]
    assert len(archiv) == 11 and all(stabilisator(v[:n], v[n:]) == fest for v in archiv)
    kandidaten = {k: list(map(Q, v)) for k, v in neu.items() if k.startswith(str(n) + '_')}
    zaehler = Counter()
    for k, v in kandidaten.items():
        if v[n+6] < 0:
            assert k == '26_8.45_4_+1'
            continue
        s = int(k.split('_')[-1])
        assert stabilisator(v[:n], v[n:2*n]) == (voll if s == 0 else fest)
        w = kandidaten[k.rsplit('_', 1)[0] + f'_{-s:+d}']
        flip = v.copy()
        for i, j in ((A, B), (n+A, n+B), (2*n+1, 2*n+2)):
            flip[i], flip[j] = flip[j], flip[i]
        assert flip == w
        zaehler[str(s)] += 1
    assert set(zaehler.values()) == {6 if n == 25 else 4} and len(zaehler) == 3
    return dict(relationen=len(E), links=len(L), gemeinsame_direkte_Nachfolger=[18, 22],
                gemeinsame_Zukunft=sorted(nach[A]), geburt_ohne_Marken=frei,
                geburt_mit_Marken_1_3_oder_allen_fuenf=typ, reine_Zwillinge=zwillinge,
                automorphismen_ohne_mit_Marken=ordnungen,
                automorphismen_mit_fester_A7_Matrix=len(fest), archivzentren=len(archiv),
                neue_zulaessige_Zentren_nach_s=dict(zaehler), ideale=len(ideale),
                ideale_mit_beiden=len(beide), beide_vor_18=len(vorher),
                direkt_vor_18=len(bereit), davon_ohne_22=sum(22 not in X for X in bereit),
                direkt_vor_18_markierte_Gruppenordnung={str(k): hist[k] for k in sorted(hist)},
                projektionen_auf_unmittelbare_Teilideale=kanten)


def _austauschbar():
    """Scharfe Schranke für eine vorab bestimmte Zweierauswahl unter m Plätzen.

    Für eine Belegung mit k positiven und l negativen Einträgen gibt es
    höchstens 2kl geordnete Paare mit gegensätzlichen, von null verschiedenen
    Werten gleicher Grösse. Bei Austauschbarkeit zählt der Mittelwert über
    alle m(m-1) geordneten Paare. Eine faire Permutation ausgewogener ±P
    erreicht das Maximum. Für eine unendliche austauschbare Folge gilt
    jede endliche Schranke, also auch 1/2. Faire unabhängige ±P erreichen
    1/2. Die Schranke bezieht sich nicht auf nachträglich ausgewählte Paare.
    """
    grenzen = {}
    for m in range(2, 101):
        nenner = m * (m-1)
        maximum = max(2*k*l for k in range(m+1) for l in range(m-k+1))
        assert maximum == 2 * (m*m // 4)
        wert = Q(maximum, nenner)
        assert wert == (Q(m, 2*(m-1)) if m % 2 == 0 else Q(m+1, 2*m))
        if m <= 10 or m == 100:
            grenzen[str(m)] = str(wert)
        if m <= 12:
            # Vollständige binäre Belegungen mit genau floor(m/2) Pluszeichen.
            muster = Counter((0 in S, 1 in S) for S in combinations(range(m), m//2))
            assert Q(muster[True, False] + muster[False, True], sum(muster.values())) == wert
            assert muster[True, False] == muster[False, True]
    return dict(m_feste_austauschbare_Plaetze=grenzen, unendlich_austauschbar='1/2',
                bedingt_unabhaengig_identische_Verteilung='1/2',
                zweierausgang_gegensaetzlich='1', benannte_Orientierung_bei_Erfolg='1/2',
                m_rechnerisch_geprueft=[2, 100])


def run():
    if not __debug__:
        raise RuntimeError('Bitte ohne -O oder -OO starten.')
    model, tab = _lesen('quellen/Modell.json', '785552f24efe425bea60fc159e3a3c70e9a8b6fb46916f0ce32041d465006ea3')
    alt = _lesen('quellen/Zeugen.json', '2047293cea1892d5f41bfb3bb67708f594993819d59d12d0f99ee2269cc78ce0')
    neu = _lesen('Zentren_neu.json', '928e00471b51c38eb6644fe4f589e4fcda4a1a069703512084767b12fcd7ea84')
    zeiten = [z for t in tab.values() for z in t.values()]
    assert len(zeiten) == 76 and all(Q(z[1]) == Q(z[2]) for z in zeiten)
    return dict(gleiche_Sollzeitzeilen=len(zeiten),
                ordnungen={name: _ordnung(int(name), model[name], alt, neu) for name in ('25', '26')},
                schranken=_austauschbar())


if __name__ == '__main__':
    print(json.dumps(run(), ensure_ascii=False, sort_keys=True, indent=2))
