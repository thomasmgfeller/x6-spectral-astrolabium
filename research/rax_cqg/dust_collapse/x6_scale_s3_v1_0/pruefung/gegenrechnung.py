# SPDX-License-Identifier: Apache-2.0
"""X6-SCALE S3. Unabhängiger endlicher Isomorphietest mit vollständiger Suche.

Nur die Hasse-Relation und die jeweils erhaltenen typisierten Marken gelangen
in die Suche. Die archivierten Sollrollen werden erst auf den Klassen geprüft.
"""
import json
from pathlib import Path

MARKEN = (0, 1, 2, 3, 7)
# Sollausgaben von S2, lokal.receive, mit der vollständigen S2-Präparation.
ROLLEN = {0: "Start", 1: "A1", 2: "A2", 3: "Steller1", 7: "Steller2",
          15: "U", 16: "Träger", 17: "Zwilling", 20: "Zwilling", 18: "Leser", 22: "Q"}
WEGE = {(15, 16): "klein", (16, 18): "klein", (18, 7): "klein",
        (17, 18): "Paar", (20, 18): "Paar", (22, 7): "Q7", (22, 21): "Q21"}
# Archivzweig von A7, der das Signal aus 17 verwendet.
SCHARF = {**WEGE, (17, 18): "klein", (20, 18): "Standard"}


def strukturen(daten):
    """Transitive Hülle durch wiederholte Vereinigung strikter Vergangenheiten."""
    knoten, links = {}, {}
    for n, anzahl, relationen in ((25, 40, 190), (26, 45, 205)):
        kanten = set(map(tuple, daten[str(n)]))
        assert len(kanten) == len(daten[str(n)]) == anzahl
        past = {j: set() for j in range(n)}
        for i, j in kanten:
            assert i in past and j in past
            past[j].add(i)
        while True:
            neu = {v: ps.union(*(past[u] for u in ps)) for v, ps in past.items()}
            if neu == past:
                break
            past = neu
        assert sum(map(len, past.values())) == relationen
        assert all(j not in p for j, p in past.items())
        assert all(not any(i in past[k] for k in past[j]) for i, j in kanten)
        for j in range(n):
            # Ein Ideal enthält die ganze Vergangenheit jedes seiner Elemente.
            order = {v: past[v] for v in past[j] | {j}}
            knoten[n, j] = (order, j, None)
            for i, z in kanten:
                if z == j:
                    links[n, i, j] = (order, j, i)
    return knoten, links


def sicht(struktur, behalten):
    """Grobe Invarianten zur Einschränkung der Kandidaten, kein Isomorphiebeweis."""
    order, ziel, eingang = struktur
    farben = {}
    for v, ps in order.items():
        typ = ROLLEN[v] if v in behalten else ""
        # Ausgrad ausschliesslich innerhalb des Ideals.
        grad = sum(v in p for p in order.values())
        farben[v] = (v == ziel, v == eingang, typ, len(ps), grad)
    return order, farben


def isomorph(links, rechts):
    """Suche eine Bijektion, die Farben und beide Richtungen der Ordnung erhält."""
    a, ca = links
    b, cb = rechts
    ziele = {u: [v for v in b if cb[v] == ca[u]] for u in a}
    reihe = sorted(a, key=lambda u: len(ziele[u]))
    zuordnung = {}
    belegt = set()

    def suche(k):
        if k == len(reihe):
            # Direkte Endprüfung des gefundenen Zeugen.
            assert set(zuordnung.values()) == set(b)
            assert all({zuordnung[x] for x in a[u]} == b[v] and ca[u] == cb[v]
                       for u, v in zuordnung.items())
            return True
        u = reihe[k]
        for v in ziele[u]:
            if v in belegt:
                continue
            if all((i in a[u]) == (j in b[v]) and (u in a[i]) == (v in b[j])
                   for i, j in zuordnung.items()):
                zuordnung[u] = v
                belegt.add(v)
                if suche(k + 1):
                    return True
                belegt.remove(v)
                del zuordnung[u]
        return False

    return len(a) == len(b) and suche(0)


def partition(strukturen, behalten):
    gruppen = {}
    for name in sorted(strukturen):
        s = sicht(strukturen[name], behalten)
        kandidaten = gruppen.setdefault(tuple(sorted(s[1].values())), [])
        for rep, klasse in kandidaten:
            if isomorph(s, rep):
                klasse.append(name)
                break
        else:
            kandidaten.append((s, [name]))
    return sorted(klasse for reihe in gruppen.values() for _, klasse in reihe)


def ausgabe(klassen, soll):
    return {"klassen": klassen,
            "konflikte": [k for k in klassen if len({soll(x) for x in k}) > 1]}


def analyse(daten):
    if not __debug__:
        raise RuntimeError("Bitte ohne -O prüfen.")
    knoten, links = strukturen(daten)
    ergebnis = {}
    for maske in range(32):
        behalten = {ort for bit, ort in enumerate(MARKEN) if maske & (1 << bit)}
        kn = partition(knoten, behalten)
        lk = partition(links, behalten)
        ergebnis[maske] = {
            "knoten": ausgabe(kn, lambda x: ROLLEN.get(x[1], "frei")),
            "links": ausgabe(lk, lambda x: WEGE.get(x[1:], "Standard")),
            "a7": ausgabe(lk, lambda x: SCHARF.get(x[1:], "Standard")),
        }
    return ergebnis


if __name__ == "__main__":
    import sys
    pfad = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("Daten.json")
    ergebnis = analyse(json.loads(pfad.read_bytes()))
    for test in ("knoten", "links", "a7"):
        ok = [m for m in ergebnis if not ergebnis[m][test]["konflikte"]]
        minimal = [m for m in ok if not any(k != m and k & m == k for k in ok)]
        listen = [[v for i, v in enumerate(MARKEN) if m & (1 << i)] for m in minimal]
        print(test, len(ok), "von 32 konfliktfrei. Inklusionsminimale Mengen", listen)
