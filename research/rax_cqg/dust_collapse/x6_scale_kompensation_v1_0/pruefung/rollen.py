#!/usr/bin/env python3
"""Ausschluss bei global wiederholter S2-Rollenerkennung.

python3 -IBS rollen.py PFAD_ZU_QUELLEN
Verwendet den S1-Ausnahmefall aus klassifikation.py sowie die dort
abgesicherten Eingangsdaten. Der S2-Test stammt aus versuch.py.
"""
from collections import Counter
from fractions import Fraction as Q
from hashlib import sha256
from pathlib import Path
import argparse
import json
import runpy

KL = runpy.run_path(str(Path(__file__).with_name("klassifikation.py")))
BASE, check = KL["BASE"], KL["check"]
S2 = "e168a02915c27ffe0cabe73a8b4e1607c4553ab1a508907e1eb17c6f9efaf5bf"


def run(quellen):
    root = Path(quellen)
    source = root / "versuch.py"
    check(sha256(source.read_bytes()).hexdigest() == S2, "S2-Prüfer verändert")
    s2 = runpy.run_path(str(source))
    check(s2["A"] == (0, 1, 2) and s2["P"] == (3, 7), "Gerätegeometrie")
    model = BASE["read"](root / "Modell.json", BASE["MODELL"])[0]
    records = BASE["basis"](root)
    t, R = records["t"], records["R"]
    L = KL["L"]
    check(all((x*L).denominator == 1 for x in t), "Zeitgitter")
    T = [int(x*L) for x in t]
    check((R*L).denominator == 1, "Radiusgitter")
    check(t[21]-R > t[22]+R, "Zeitordnung an 22")
    check(t[21]+R < Q("5.23") and t[22]-R > Q("5.13"), "Zeitgrenzen")
    check(min(t[23], t[24])-R > Q("6.45"), "Zeitgrenze der Seitenäste")
    check(65*(Q("6.45")-Q("5.23")) > 16*(Q("5.23")-Q("5.13")), "Vorzeichen")

    def roles(E):
        try:
            return s2["roles"](E, s2["A"], s2["P"])
        except ValueError:
            return None

    for n in (25, 26):
        E = set(map(tuple, model[str(n)]["E"]))
        old = roles(E)
        check(old is not None and old[:2] == ({17, 20}, 18), "Alter Rollentest")
        check(roles(E | {(i, n) for i in (0, 1)}) == old, "Triviale Kopie")
    # Ab hier ist E die alte Ordnung von N26.
    n = 26
    past, fut = records["past"], records["fut"]
    check({j for j in fut[22] if not (past[j] & fut[22])} == {7, 21}, "Sonde")
    frequency, roots = Counter(), Counter()
    for S, mx, b in KL["ideals"](model, n):
        count, _ = KL["roots"](T, int(R*L), S, b)
        check(count is not None, "Unklare Wurzel")
        if count == 0:
            continue
        pair = b.get(22, 0), b.get(21, 0)
        frequency[pair] += 1
        roots[pair] += count
        check((pair == (1, 0)) == (22 in mx), "Direkter Nachfolger")
        new = roles(E | {(i, n) for i in S})
        check(new == (None if 22 in mx else old), "S2-Test für Einzelideal")
        if pair == (16, -9):
            check(bool(S & {23, 24}), "Fehlende Zeituntergrenze")
        check((pair == (0, -8)) == (mx == (7, 25)), "Typ Y")
    check(frequency == {(0, 0): 64, (-9, 1): 13, (16, -9): 4,
                        (0, -8): 1, (1, 0): 33}, "Häufigkeiten")
    check(sum(roots.values()) == 118 and roots[(1, 0)] == 33, "Spalten")
    extra = {n+j for j, S in enumerate(records["S"])
             if 22 in S and not (fut[22] & S)}
    check(extra == {n+6, n+8, n+13}, "Beispielspalten")
    extended = E | {(i, n+j) for j, S in enumerate(records["S"]) for i in S}
    check(roles(extended) is None, "S2-Test der Gesamterweiterung")
    return {"fall": "S1_26_2001/1000000", "S2_Basiserweiterung": False,
            "S2_Kopie_01_beide_Archive": True,
            "S2_unveraendert_bei_einzelnem_Ideal": 82,
            "S2_mehrdeutig_bei_einzelnem_Ideal": 33,
            "Spalten_mit_direktem_Link_von_22": sorted(x-n+1 for x in extra),
            "Typen": [{"beta22": p[0], "beta21": p[1], "Ideale": frequency[p],
                       "Wurzeln": roots[p]} for p in sorted(frequency)]}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("quellen", type=Path)
    print(json.dumps(run(parser.parse_args().quellen), indent=2, ensure_ascii=False))
