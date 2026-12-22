# SPDX-License-Identifier: Apache-2.0
"""I1.11 · Schaltorte in N25 und N26. Liest nur Dateien der Referenz I1.10."""
from collections import Counter
from fractions import Fraction as Q
from hashlib import sha256
from itertools import combinations_with_replacement, product
from pathlib import Path
from zipfile import ZipFile
import json
import sys

if not __debug__:
    raise SystemExit('Bitte ohne -O starten.')

ROOT = Path(__file__).resolve().parent
PAKET = 'X6_SCALE_I1_Kausale_Erhaltung'
ZIPHASH = 'b862c8519e01410c0d8f470782b6bf273af8277f1533509d4dda8209a32a9076'
MANIFEST = '619ef708220273f22beca91a7ba5619acc4a47d01c69e316e3993a941337aab6'
MODELL = 'ref/'*6+'old/i13/Modell.json'
MODELHASH = '785552f24efe425bea60fc159e3a3c70e9a8b6fb46916f0ce32041d465006ea3'


def quelle(pfad=None):
    if pfad is None:
        pfad = next((p/name for p in (ROOT, ROOT.parent)
                     for name in ('ref', PAKET+'_Pruefpaket.zip')
                     if (p/name).exists()), None)
        if pfad is None:
            raise SystemExit('Pfad zum Prüfpaket I1.10 als Argument angeben.')
    pfad = Path(pfad)
    if pfad.is_file():
        assert sha256(pfad.read_bytes()).hexdigest() == ZIPHASH
        with ZipFile(pfad) as z:
            hashes = z.read(PAKET+'/SHA256SUMS')
            raw = z.read(PAKET+'/'+MODELL)
    else:
        hashes = (pfad/'SHA256SUMS').read_bytes()
        raw = (pfad/MODELL).read_bytes()
    assert sha256(hashes).hexdigest() == MANIFEST
    assert sha256(raw).hexdigest() == MODELHASH
    assert MODELHASH+'  '+MODELL in hashes.decode().splitlines()
    return json.loads(raw)[0]


def direkt(U, P):
    return U - frozenset().union(*(P[k] for k in U))


def abschluss(P, eltern):
    u = frozenset(eltern).union(*(P[k] for k in eltern))
    assert direkt(u, P) == set(eltern)
    return u


def meldungen(P, s):
    # Strikte Vergangenheit einschliesslich der Marke bei 2, ohne Endspalte.
    haupt, rein = {}, {}
    for j, U in P.items():
        D = direkt(U, P)
        for K in {P[i] for i in D}:
            g = frozenset(i for i in D if P[i] == K)
            if len(g) < 2 or 2 not in K:
                continue
            if len(D-g) == 1:
                assert j not in haupt
                haupt[j] = (K, g, D-g)
            if D == g and s == 1:
                assert j not in rein
                rein[j] = (K, g)
    return haupt, rein


def ideale(P):
    # Dynamisch alle nach unten abgeschlossenen Teilmengen des Stamms.
    I = [frozenset()]
    for j in sorted(P, key=lambda v: len(P[v])):
        I += [u | {j} for u in I if P[j] <= u]
    assert len(I) == len(set(I))
    assert all(P[i] <= u for u in I for i in u)
    return I


def kanten(P, H):
    # Zusätzlicher Test, falls man beide Aufzeichnungen wirklich über
    # direkte Elternkanten an die potentiellen Schaltorte leiten möchte.
    def wege(i, j):
        if i == j:
            return [frozenset()]
        return [weg | {(k, j)} for k in direkt(P[j], P) if k == i or i in P[k]
                for weg in wege(i, k)]
    auswahl = []
    for j in sorted(H):
        for i, n in ((3, 3), (19, 1)):
            w = wege(i, j)
            assert len(w) == n and all(len(p) == 2 for p in w)
            auswahl.append(w)
        assert min(len(a | b) for a, b in product(*auswahl[-2:])) == 4
    assert min(len(set().union(*w)) for w in product(*auswahl)) == 2+2*len(H)


def zaehlung(I, C, H):
    # C: nach beiden Aufzeichnungen. H: zusätzlich vor dem Einzelende.
    alles, kinder, beide, verteilt = Counter(), Counter(), 0, 0
    for a, b in combinations_with_replacement(I, 2):
        gemeinsam = a & b
        k = int(bool(C & gemeinsam)) + int(bool(H & gemeinsam))
        alles[k] += 1
        if H <= a | b:
            kinder[k] += 1
            if not H & gemeinsam and H & a and H & b:
                verteilt += 1
        if H <= gemeinsam:
            beide += 1
    def zeile(counter):
        return (sum(counter.values()), counter[1]+counter[2], counter[2])
    return zeile(alles), zeile(kinder), beide, verteilt


def protokoll(H):
    # Symmetrische Boolesche Funktionen sind durch ihre Werte für jede
    # mögliche Anzahl von Einsen vollständig bestimmt.
    m = len(H)
    lokale = list(product((0, 1), repeat=m))
    fair = {f for f in product((0, 1), repeat=m+1)
            if sum(f[sum(bits)] for bits in lokale)*2 == len(lokale)}
    xor = tuple(i % 2 for i in range(m+1))
    assert fair == {xor, tuple(1-x for x in xor)}
    assert {f for f in fair if f[0] == 0} == {xor}
    if m == 2:
        assert all(f[0] == f[2] for f in fair)
    for k, e in product(range(m), (0, 1)):
        # Gekennzeichneter Bedienort, andere Eingänge ruhen.
        assert xor[sum(e if i == k else 0 for i in range(m))] == e
    for bits in lokale:
        e = xor[sum(bits)]
        # Gewichte aller vom gemeinsamen Angebot erzeugten Ausgänge.
        gewichte = [Q(1, 2**(20+e))]*(1+e)
        assert sum(gewichte) == Q(1, 2**20)


def pruefe(modell, n):
    G = set(map(tuple, modell[str(n)]['E']))
    T = n-1
    assert len(G) == {25: 190, 26: 205}[n]
    assert all(0 <= i < T and 0 <= j <= T and i != j for i, j in G)
    P = {j: frozenset(i for i, k in G if k == j) for j in range(T)}
    assert all(P[i] < P[j] for i, j in G if j != T)
    assert P[3] == {0, 1, 2} and P[19] == {0, 1, 2, 15, 16}
    C = frozenset(j for j in P if {3, 19} <= P[j])
    H = frozenset(range(23, T))
    assert C == {7, 8, 9, 10} | H
    assert {j for j in C if not P[j] & C} == H | {7}
    s = 2*n-51
    haupt, rein = meldungen(P, s)
    assert haupt.keys() == H and len(H) == (3+s)//2
    K, g, b = next(iter(haupt.values()))
    assert set(haupt.values()) == {(K, g, b)}
    assert (K, g, b) == ({0, 1, 2, 3}, {4, 5, 6}, {21})
    assert rein == ({} if n == 25 else {11: (K, {4, 5}), 13: (K, g)})
    eltern = H | rein.keys()
    U = abschluss(P, eltern)
    assert U == {i for i, j in G if j == T} | rein.keys()
    assert C & U == H and C & eltern == H
    for j in H:
        assert not any(j in u for u in P.values())
        assert direkt(P[j], P) == {4, 5, 6, 21}
        assert all(3 in direkt(P[i], P) for i in (4, 5, 6))
        assert 19 in direkt(P[21], P)
        assert not C & P[j]
    kanten(P, H)
    I = ideale(P)
    assert len(I) == {25: 452, 26: 488}[n]
    # Angebot in jeder zulässigen Geburtsreihenfolge, auch bei Aufschub.
    assert all((U <= u) == (eltern <= u) for u in I)
    assert all((C & u) >= H for u in I if U <= u)
    # Ein nach den Aufzeichnungen gesetztes Bit am Ort j kann die Zahl
    # der Ausgänge beeinflussen, ohne eine frühere Geburt zu ändern.
    assert all(j in direkt(U, P) for j in H)
    if n == 26:
        assert P[23] == P[24]
        def tau(i):
            return 47-i if i in H else i
        for enden in ((T,), (T, T+1)):
            E = {(i, j) for j in P for i in P[j]} | {(i, j) for i in U for j in enden}
            assert E == {(tau(i), tau(j)) for i, j in E}
        assert not any(tau(i) == i for i in H)
        # I1.10 V0 und V1. Beide Hauptkinder erreichen beide Enden.
        for a in ((12, 23, 24), (12, 13, 23, 24)):
            A, B = abschluss(P, a), abschluss(P, (14, 23, 24))
            assert C & A & B == H and (A, B) != (U, U)
        # I1.9 Einzelwert, Typ II. Der zweite Ausgang sieht kein spätes Signal.
        A, B = abschluss(P, H), abschluss(P, (4, 5, 6, 15))
        assert H <= A and not C & B and 19 not in B
    protokoll(H)
    alle, kind, beide, verteilt = zaehlung(I, C, H)
    soll = {25: ((102378, 239, 171), (7983, 203, 171), 171, 0),
            26: ((119316, 1309, 1161), (8955, 867, 819), 171, 324)}
    assert (alle, kind, beide, verteilt) == soll[n]
    print('N%d' % n, 'spät', sorted(C), 'vor T', sorted(H),
          'alle', alle, 'abgedeckt', kind, 'alle Hauptkinder an beiden', beide,
          'getrennte Hauptkinder', verteilt)
    return alle[0]


def auswahl():
    # Zwei gleich wahrscheinliche frühe Klassen x und eine unabhängige Wahl e.
    prior = {(x, e): Q(1, 4) for x, e in product((0, 1), repeat=2)}
    for e in (0, 1):
        mass = sum(prior[x, e] for x in (0, 1))
        assert prior[1, e]/mass == Q(1, 2)
        nachher = [prior[x, e]*int(e == x) for x in (0, 1)]
        assert sum(nachher) == Q(1, 4) and nachher[1]/sum(nachher) == e


def main(pfad=None):
    modell = quelle(pfad)
    assert sum(pruefe(modell, n) for n in (25, 26)) == 221694
    auswahl()
    print('PASS Schaltorte, Erreichbarkeit, Symmetrie, Parität und Auswahlkontrolle.')


if __name__ == '__main__':
    if len(sys.argv) > 2:
        raise SystemExit('python3 -IBS schalterorte.py [I1.10-ZIP oder entpackter Referenzordner]')
    main(*sys.argv[1:])
