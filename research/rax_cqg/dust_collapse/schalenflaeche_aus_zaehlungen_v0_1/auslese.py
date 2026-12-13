"""Blindleser für die Fläche eines sphärischen, vollständig beobachteten Staubrands."""
import json
import math
from pathlib import Path
from functools import lru_cache

from scipy.special import betaincinv


class MessungOffen(ValueError):
    pass


@lru_cache(maxsize=16000)
def volumenintervall(gebiet, standard):
    """Einheitsstandard, neun Konfigurationen pro gleichzeitig ausgewerteter Serie."""
    if any(type(n) is not int or n < 0 for n in (gebiet, standard)):
        raise MessungOffen("Ungültige Zählung")
    if not standard:
        raise MessungOffen("Unbeschränktes Eichverhältnis")
    schwanz = 0.05 / (2 * 9)
    unten = betaincinv(gebiet, standard + 1, schwanz) if gebiet else 0.0
    oben = betaincinv(gebiet + 1, standard, 1 - schwanz)
    # Schutz vor Rundung der numerischen Beta-Quantile im geprüften Bereich.
    return (max(0.0, unten / (1 - unten) - 1e-11),
            oben / (1 - oben) + 1e-11)


def flaeche(meldung):
    schluessel = {"Zaehlschnitt", "Radarschnitt", "Vollkugel", "Synchron", "Materieller_Rand", "Eichdichte_bestaetigt",
                  "Streifengrenzen", "Radarpfad", "Gebietszaehlung", "Eichzaehlung", "Dauertakte"}
    if set(meldung) != schluessel:
        raise MessungOffen("Unvollständiges oder fremdes Datenformat")
    grenzen = meldung["Streifengrenzen"]
    if not isinstance(grenzen, list) or len(grenzen) != 2:
        raise MessungOffen("Fehlende Streifengrenzen")
    a, b = grenzen
    if not all(meldung[s] is True for s in ("Vollkugel", "Synchron", "Materieller_Rand", "Eichdichte_bestaetigt")):
        raise MessungOffen("Materielle Zuordnung, Uhr oder Abdeckung offen")
    if (not a or not b or a == b or meldung["Radarpfad"] != [a, b, a] or
            not meldung["Zaehlschnitt"] or meldung["Zaehlschnitt"] != meldung["Radarschnitt"]):
        raise MessungOffen("Zählgebiet und Radar nicht gemeinsam markiert")
    n = meldung["Dauertakte"]
    if type(n) is not int:
        raise MessungOffen("Ungültige Radarzeit")
    takt, fenster = 1 / 262144, 1 / 16
    kurz, lang = (n - 2) * takt, (n + 1) * takt
    if not 0 < kurz <= lang <= fenster:
        raise MessungOffen("Keine vollständige Rückmeldung innerhalb des Fensters")
    v_min, v_max = volumenintervall(meldung["Gebietszaehlung"], meldung["Eichzaehlung"])
    drift = math.exp(fenster / 8)
    dicke_min, dicke_max = kurz / (2 * drift), lang * drift / 2
    mittel_min = math.sqrt(v_min / (4 * math.pi * fenster * dicke_max))
    mittel_max = math.sqrt(v_max / (4 * math.pi * fenster * dicke_min))
    r_min = max(0.0, mittel_min - fenster)
    r_max = mittel_max + dicke_max
    return (max(0.0, 4 * math.pi * r_min**2 - 1e-9),
            4 * math.pi * r_max**2 + 1e-9)


def serien_auslesen(quelle, ziel):
    with quelle.open() as daten, ziel.open("w") as ausgabe:
        for zeile in daten:
            serie = json.loads(zeile)
            if len(serie) != 9 or len({p["Zaehlschnitt"] for p in serie}) != 9:
                raise MessungOffen("Neun getrennt gekennzeichnete Kontrollfälle erforderlich")
            intervalle = {}
            for p in serie:
                bands = []
                for j in (-1, 0, 1):
                    l, h = flaeche({**p, "Dauertakte": p["Dauertakte"] + j})
                    bands.append([math.floor(l*1e8)/1e8, math.ceil(h*1e8)/1e8])
                intervalle[p["Zaehlschnitt"]] = bands
            ausgabe.write(json.dumps(intervalle, sort_keys=True, separators=(",", ":")) + "\n")


if __name__ == "__main__":
    from argparse import ArgumentParser
    parser = ArgumentParser()
    parser.add_argument("meldungen", type=Path)
    parser.add_argument("auswertung", type=Path)
    args = parser.parse_args()
    serien_auslesen(args.meldungen, args.auswertung)
