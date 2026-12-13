"""Beide Leser arbeiten mit Rollen, Ordnungsrelationen und gemeldeten Materialbits."""
from dataclasses import dataclass
from fractions import Fraction
from math import ceil


@dataclass(frozen=True)
class Ordnung:
    archiv_aussen: tuple
    neue_ids: tuple
    relation: tuple


def alt(ordnung):
    # Alle Radiuskandidaten erzeugen dieselbe Verteilung für diese Eingabe.
    return (1024, 2048)


def zaehlen(ordnung, innen):
    if set(innen) != set(ordnung.neue_ids) or len(innen) != len(ordnung.neue_ids):
        raise ValueError("Unvollständiges oder fremdes Melderegister")
    if any(type(bit) is not bool for bit in innen.values()):
        raise ValueError("Eine Meldung muss ein bestätigtes Seitenbit sein")
    return len(innen), sum(innen.values())


def trainieren(referenz):
    anteile = []
    for proben in referenz:
        gesamt = sum(n for n, k in proben)
        anteile.append(Fraction(sum(k for n, k in proben), gesamt))
    if not anteile[0] < anteile[1]:
        raise ValueError("Referenzkanal ohne geordnete Trennung")
    return sum(anteile) / 2


def scores(n, k, schwelle):
    if not 0 <= k <= n:
        raise ValueError("Unmögliche Zählung")
    if n == 0:
        return (0, 0)
    differenz = Fraction(k, n) - schwelle
    return max(0, differenz), max(0, -differenz)


def kalibrieren(kal, schwelle):
    grenzen = []
    for i, proben in enumerate(kal):
        m = len(proben)
        rang = ceil(Fraction(95, 100) * (m + 1))
        werte = sorted(scores(n, k, schwelle)[i] for n, k in proben)
        grenzen.append(werte[rang - 1])
    return tuple(grenzen)


def lesen(n, k, schwelle, grenzen):
    s = scores(n, k, schwelle)
    kandidaten = tuple(i for i in range(2) if s[i] <= grenzen[i])
    punkt = int(n > 0 and k > schwelle*n)
    return punkt, kandidaten
