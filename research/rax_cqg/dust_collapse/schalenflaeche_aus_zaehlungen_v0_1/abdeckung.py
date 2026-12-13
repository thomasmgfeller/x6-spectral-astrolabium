"""Nachträgliche Sensitivität derselben anonymen Aufzeichnungen für eine Untergrenze der Abdeckung."""
from fractions import Fraction
from pathlib import Path
import json


def kontrolliere(aufnahmen):
    ergebnisse = {}
    for budget in (1024,16384,262144):
        serien = {p:0 for p in ("0.90","0.95","0.96","0.97","1.0")}
        schwelle = Fraction(0)
        for _ in range(256):
            alle = json.loads(next(aufnahmen),parse_float=Fraction)
            # Für zulässige, unbekannte Akzeptanz in [p,1] reicht [low, high/p].
            # Für 5 % relative Halbbreite ist dann p ≥ (19/21)*high/low nötig.
            serie = max(Fraction(19,21)*hi/lo for baender in alle.values() for lo,hi in baender)
            schwelle = max(schwelle,serie)
            for p in serien:
                serien[p] += int(Fraction(p) >= serie)
        ergebnisse[str(budget)] = {"ausreichende_Abdeckung_alle_Serien":str(schwelle),
                                   "Serien_im_5_Prozent_Ziel":serien}
    assert not list(aufnahmen)
    return ergebnisse


if __name__ == "__main__":
    root=Path(__file__).resolve().parent
    with (root/"Flaechenintervalle.jsonl").open() as fp:
        ergebnis=kontrolliere(fp)
    import sys
    if len(sys.argv)==2 and sys.argv[1]=="--speichern":
        (root/"Abdeckung.json").write_text(json.dumps(ergebnis,indent=2)+"\n")
    else:
        assert ergebnis==json.loads((root/"Abdeckung.json").read_text())
    for k,v in ergebnis.items():
        print(k, float(Fraction(v["ausreichende_Abdeckung_alle_Serien"])), v["Serien_im_5_Prozent_Ziel"])
