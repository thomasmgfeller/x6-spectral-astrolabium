# SPDX-License-Identifier: Apache-2.0
"""Geburtsideal am Leser. Ordnen in 1+1 Dimensionen ohne feste Eckpunkte.

Der Leser sieht nur seine strikte Vergangenheit. Eine lokale Erkennung
erfordert weder die späteren Gewichte noch Impulse noch die Gesamtgrösse.
Die Rangfolge dient der exakten Zählung im Ensemble, nicht der Messung.
Als Eingabe dient die unveränderte S4-Datei quellen/Modell.json.
Die Hasse-Listen aus S3 können zum direkten Gegenvergleich dienen.
"""
from collections import Counter
from fractions import Fraction as Q
from hashlib import sha256
from itertools import permutations
from math import factorial
from pathlib import Path
import json


def motiv(S, E):
    """Sieben Vorgänger. Ein Grundpunkt trägt eine Viererkette und zwei Einzelpunkte."""
    if len(S) != 7:
        return False
    root = {r for r in S if all(v == r or (r,v) in E for v in S)}
    if len(root) != 1:
        return False
    inner = S-root
    pairs = [(i,j) for i in inner for j in inner if (i,j) in E]
    # Sechs Vergleiche auf vier beteiligten Orten sind alle sechs Kettenpaare.
    return len(pairs) == 6 and len({v for edge in pairs for v in edge}) == 4


def archiv(n, links):
    V = set(range(n))
    E = set(map(tuple, links))
    for k in sorted(V):
        E.update({(i,j) for i in V if (i,k) in E for j in V if (k,j) in E})
    assert not any((i,i) in E for i in V)
    assert len(E) == {25:190, 26:205}[n]
    past = {j:{i for i in V if (i,j) in E} for j in V}
    assert {j for j in V if motiv(past[j],E)} == {18}
    assert past[18] == {0,1,2,15,16,17,20}
    swap = lambda i: {17:20,20:17}.get(i,i)
    assert {(swap(i),swap(j)) for i,j in E} == E
    # Widerspruch zu zwei linearen Ordnungen. Die unvergleichbaren Paare
    # müssen in der ersten Ordnung alle dieselbe Richtung haben.
    path = [(2,17),(2,22),(18,22),(18,21),(18,19),(17,19),(17,2)]
    assert path[0] == path[-1][::-1]
    for i,j in path:
        assert i != j and (i,j) not in E and (j,i) not in E
    for (a,b),(c,d) in zip(path,path[1:]):
        assert (a == c) != (b == d)
        i,j = (b,d) if a == c else (a,c)
        assert (i,j) in E or (j,i) in E
    # Jede Vergangenheit eines neuen maximalen Punkts ist ein Ordnungsideal.
    ideals = [set()]
    for v in sorted(V,key=lambda x:(len(past[x]),x)):
        ideals.extend([S|{v} for S in ideals if past[v] <= S])
    assert len(ideals) == {25:470,26:506}[n]
    kopien, gebrochen = [],0
    for S in ideals:
        edges = E | {(v,n) for v in S}
        assert all(past[v] <= S for v in S)
        assert {i for i,j in edges if j == 18} == past[18] and motiv(past[18],edges)
        gebrochen += {(swap(i),swap(j)) for i,j in edges} != edges
        if motiv(S,edges):
            kopien.append(sorted(S))
    assert gebrochen == 132 and len(kopien) == 4
    # Abgleich der minimalen typisierten S3-Rollenmarken 1 und 3.
    assert [S for S in kopien if 1 in S and 3 not in S] == [sorted(past[18])]
    return dict(Relationen=len(E), Links=len(links), Leser=18, Ideale=len(ideals),
                Tausch_global_verloren=gebrochen, weitere_Motive=sorted(kopien),
                Widerspruch_2D=path)


def rangmotiv(p):
    """p ist die zweite Rangfolge in aufsteigender erster Nullkoordinate."""
    E = {(i,j) for i in range(7) for j in range(i+1,7) if p[i] < p[j]}
    return motiv(set(range(7)),E)


def automatik():
    # Zustand vor einer Geburt: Reihenfolge der sieben kleinsten bisherigen
    # zweiten Ränge in erster Koordinate. Bei Rang 8 sieht der neue Punkt
    # genau diese sieben. Bei Rang >7 bleibt der Zustand unverändert.
    states = list(permutations(range(1,8)))
    ids = {s:i for i,s in enumerate(states)}
    good = [s for s in states if rangmotiv(s)]
    assert len(good) == 3 and all(s[0] == 1 for s in good)
    succ = [[ids[tuple(j+(j>=r) for j in s if j!=7)+(r,)] for r in range(1,8)]
            for s in states]
    # Sichere Zusammenfassung. Innerhalb jeder Klasse stimmen der Test bei
    # Rang 8 und die Übergangszahlen in alle Klassen überein.
    color = [int(s in good) for s in states]
    while True:
        groups = {}
        nxt = [groups.setdefault((color[i],tuple(sorted(color[j] for j in moved))),
                                 len(groups)) for i,moved in enumerate(succ)]
        if len(groups) == len(set(color)):
            break
        color = nxt
    assert len(set(color)) == 16
    kernel = {}
    for i,s in enumerate(states):
        spec = (int(s in good), Counter(color[j] for j in succ[i]))
        assert kernel.setdefault(color[i],spec) == spec
    return good, kernel, Counter(color)


def intervall(q):
    a,b = divmod(q.numerator*10**15, q.denominator)
    return [a, a+int(b!=0)]


def zaehlen(N):
    """Exakte Zählung. Kein Zufall, kein Rückgriff auf eine spätere Geburt."""
    good, kernel, unhit = automatik()
    fact = factorial(7)
    gesamt, summe, result = 0, Q(0), {}
    for i in range(8,max(N)+1):
        # Jede der (i−1)! Permutationen hat genau i mögliche Rangfortsetzungen.
        next_counts = Counter()
        for k,count in unhit.items():
            hit, transitions = kernel[k]
            next_counts[k] += (i-7-hit)*count
            for target,multiplicity in transitions.items():
                next_counts[target] += multiplicity*count
        # Direkte Gesamtzahl aller Leser über alle i! Permutationen.
        # Die sieben kleinsten zweiten Ränge sind gleichverteilt angeordnet.
        gesamt = i*gesamt + len(good)*(fact//factorial(7))
        summe += Q(1,1680*i)
        fact *= i
        unhit = next_counts
        if i in N:
            p = Q(fact-sum(unhit.values()),fact)
            assert Q(gesamt,fact) == summe and 0 < p <= summe
            result[str(i)] = dict(mindestens_ein_Treffer=intervall(p),
                                  Erwartungswert=intervall(summe))
            if i <= 26:
                result[str(i)].update(p_exakt=str(p), E_exakt=str(summe))
    # Unabhängige Vollzählung für acht und neun Punkte.
    for n in (8,9):
        if n not in N:
            continue
        hits = 0
        for p in permutations(range(1,n+1)):
            # In den ersten acht oder neun Geburten kommen nur diese zwei
            # Positionen in Frage. Rang 8 erzwingt genau sieben Vorgänger.
            for j in range(7,n):
                S = [v for v in p[:j] if v < p[j]]
                if len(S) == 7 and tuple(sorted(S).index(v)+1 for v in S) in good:
                    hits += 1
                    break
        assert Q(hits,factorial(n)) == Q(result[str(n)]["p_exakt"])
    return dict(Zustaende=len(kernel), Muster=good, Intervallnenner=10**15, N=result)


def run(source=None):
    if not __debug__:
        raise RuntimeError("Ohne -O oder -OO starten.")
    raw = (Path(source) if source else Path(__file__).with_name('Daten.json')).read_bytes()
    digest = sha256(raw).hexdigest()
    if digest == '785552f24efe425bea60fc159e3a3c70e9a8b6fb46916f0ce32041d465006ea3':
        graphs = {}
        for n,model in json.loads(raw)[0].items():
            E = set(map(tuple,model['E']))
            graphs[n] = [(a,b) for a,b in E if not any((a,t) in E and (t,b) in E
                                                         for t in range(int(n)))]
    else:
        assert digest == '46eac2e7877002b11e7b6499c817f8752d3c4b73aa4ed31e03a7689c18e03c04'
        graphs = json.loads(raw)
    return dict(Archiv={n:archiv(int(n),g) for n,g in graphs.items()},
                Diamant=zaehlen([8,9,25,26,64,128,256,512,1000,1024,2048,4096]))


if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('modell', type=Path, help='S4-Modell.json oder S3-Daten.json')
    print(json.dumps(run(parser.parse_args().modell), ensure_ascii=False, indent=2))
