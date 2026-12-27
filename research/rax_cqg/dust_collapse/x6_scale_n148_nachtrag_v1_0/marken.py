# SPDX-License-Identifier: Apache-2.0
"""N145/N147. Ein Impuls, zwei identische Empfänger, Energie in E0."""
from fractions import Fraction as F

if not __debug__:
    raise SystemExit("Ohne -O starten, damit die Bilanz geprüft wird.")


def quelle():
    """Pro Arm, N137 mit p=+1/16384. Ab j=15 ist der Eingang null."""
    d = (-73240, -154481, 80682, -8261, 310600, -8261, 80682, -154481, -73240)
    b = []
    for j in range(15):
        s = sum(d[k] * b[j-k] for k in range(1, min(j, 8)+1))
        b.append((F(128, 16384)*(j == 0) - s)/d[0] if j < 7 else F(0))
        yield (s/F(128))**2 if j >= 7 else F(0)


def lauf(q, r, takte=1000):
    """Gib nach jedem Takt die Summen beider Arme aus. Schwelle je Arm anwenden."""
    assert q > 0 and 0 <= r < 1
    impuls, leitung = quelle(), [F(0)]*3
    arbeit = rest = F(0)
    anzahl = 0
    for j in range(takte):
        eingang, ruecklauf = next(impuls, F(0)), leitung.pop(0)
        arbeit += eingang
        neu, rest = divmod(rest + eingang + ruecklauf, q)
        anzahl += neu
        leitung.append(r*q*neu)
        gebunden = (1-r)*q*anzahl
        assert 0 <= rest < q and arbeit == rest + sum(leitung) + gebunden
        yield j, 2*anzahl, 2*neu, 2*ruecklauf, 2*rest, 2*sum(leitung), 2*gebunden


if __name__ == "__main__":
    print("q/E0 r Marken letzte_Marke letzte_Rueckkehr Rest/E0 unterwegs/E0 gebunden/E0")
    for q in (F(1, 256), F(1, 128)):
        for r in (F(0), F(1, 2)):
            letzte = retour = "-"
            for j, m, neu, ein, rest, weg, fest in lauf(q, r):
                if neu:
                    letzte = j
                if ein:
                    retour = j
            print(q, r, m, letzte, retour, f"{float(rest):.14f}", weg, fest)
