"""Rechnet den Kontaktversuch mit rationalen Zahlen und Intervallnachweisen."""
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile
import json
import subprocess
import sys

from lesen import DELTA, SCHWELLE, lesen

ROOT = Path(__file__).resolve().parent
REFERENZ = ROOT / "basis" / "CST_DUST_Seitensignal_an_Ereignis_21_Pruefpaket.zip"
PLAN = json.loads((ROOT / "Pruefplan.json").read_text())
STUFEN = list(map(F, PLAN["fehler_je_kontakt"]))
RASTER = F(PLAN["adc_raster_je_kontakt"])
KLASSEN = ["früher", "mittlere Einstellung", "später"]


def pruefsummen(ordner, liste):
    for zeile in (ordner / liste).read_text().splitlines():
        soll, datei = zeile.split("  ", 1)
        assert sha256((ordner / datei).read_bytes()).hexdigest() == soll, datei


def einstellungen(fall, anschluss):
    from brueche import I
    from seitentest import structure, density, square

    y = [I(*v) for v in fall["y"]]
    w = [I(*v) for v in fall["w"]]
    b, c = len(y), len(y) + 1
    alt = set(map(tuple, fall["order"]))
    ordnung = alt | {(i, b) for i in anschluss["P"]}
    ordnung |= {(b if i == 23 else i, c) for i in anschluss["Q"]}
    lagen = structure(ordnung, c + 1)
    alt_k = {(i, j): F(k) for i, j, k in fall["coeff"]}
    k = {paar: alt_k.get(paar, 0) if paar in alt else v for paar, v in lagen.items()}
    assert k[21, c] == k[b, c] == k[19, 21] == k[19, b] == 1
    assert {j for i, j in ordnung if i == b} == {c}
    skala = y[7] - y[3]
    zeit = (y[21] - y[3]) / skala
    assert skala.l > 0 and F(15, 32) < zeit.l <= zeit.h < F(17, 32)
    # Behalte die gemeinsamen Feldwerte als dieselben Variablen.
    # Die Differenz der Quadratantworten wird zur engen Einschliessung faktorisiert.
    u = (y[7] - y[21]) / skala
    y0 = y + [y[21], y[7]]
    w = w + [I(0), I(0)]
    grund = density(c, k, y0)
    uhren_mitte = [v.mid() for v in y]
    skala_mitte = uhren_mitte[7] - uhren_mitte[3]
    hub = F(1, 2 ** 20)
    antworten = []
    for index, versatz in enumerate((-DELTA, F(0), DELTA)):
        feld = y + [y[21] + skala * versatz, y[7]]
        assert all(feld[j].l > feld[i].h for i, j in ordnung)
        assert density(b, k, feld).l > 0 and density(c, k, feld).l > 0
        strom_alt = w[21] * (feld[21] - feld[19])
        strom_b = w[b] * (feld[b] - feld[19])
        assert strom_alt.l > 0 and strom_b.l == strom_b.h == 0
        # Zwei zusätzliche einseitige Gewichte sind am unteren Anschlag.
        # Die von diesen Gewichten erzeugten Uhrkräfte verschwinden dort exakt.
        for ort in (21, b):
            reaktion = square(feld[c] - feld[ort])
            assert reaktion.l > 0
            kraft = 2 * I(0) * (feld[c] - feld[ort])
            assert kraft.l == kraft.h == 0
        # Bei einer fest auf hub angehobenen Last am b-Arm ist die freie b-Uhr
        # aus dem Gleichgewicht. Der ursprüngliche b-Uhrgradient ist genau null.
        offene_last = -2 * hub * (feld[c] - feld[b])
        assert offene_last.h < 0
        differenz = versatz * (versatz - 2 * u)
        # Separater Rechenweg über die gesamte Empfangszeile im Basisprogramm.
        nativ = (density(c, k, feld) - grund) / square(skala)
        assert nativ.l <= differenz.l <= differenz.h <= nativ.h
        # Exakte algebraische Gegenrechnung für alle Feldwerte: Nur ein
        # Eingangsterm der Empfangszeile ändert sich. Sein Koeffizient ist 1.
        assert {(i,j) for i,j in k if j == c and i == b} == {(b,c)}
        # Unabhängiger Zahlengenerator: endliche Differenzen der ganzen
        # diskreten Wirkung bei festgehaltenen Feldern, inklusive Testkontakte.
        # Mittelpunkt der Quellenbox als Gerätebeispiel; die Schranken oben
        # und die Fehlerbox unten gelten auf der ganzen zertifizierten Box.
        punkte = uhren_mitte + [uhren_mitte[21] + skala_mitte * versatz, uhren_mitte[7]]
        gewichte = [v.mid() for v in w]
        def wirkung(last_21, last_b, empfangsgewicht=0):
            ww = gewichte.copy()
            ww[c] += empfangsgewicht
            summe = 19 * sum(ww)
            for (a, z), kopplung in k.items():
                summe += kopplung * ww[z] * (punkte[z] - punkte[a]) ** 2
            return summe + sum(last * (punkte[c] - punkte[ort]) ** 2
                               for last, ort in ((last_21, 21), (last_b, b)))
        s0 = wirkung(0, 0)
        p21 = (wirkung(hub, 0) - s0) / (hub * skala_mitte ** 2)
        pb = (wirkung(0, hub) - s0) / (hub * skala_mitte ** 2)
        gesamt = (wirkung(0, 0, hub) - s0) / (hub * skala_mitte ** 2)
        assert differenz.l <= pb - p21 <= differenz.h
        quantisiert = [round(p / RASTER) * RASTER for p in (p21, pb)]
        for wert, ort in zip(quantisiert, (21, b)):
            druck = square((feld[c] - feld[ort]) / skala)
            assert (druck - wert).mag() < min(STUFEN)
        signal = quantisiert[1] - quantisiert[0]
        stufen = {}
        for eps in STUFEN:
            # Fehler sind Gesamtfehler inklusive Digitalisierung.
            # Der Empfänger sieht nur die Differenz. Ihre ganze Fehlerbox ist
            # ein Intervall. Die drei Entscheidungsgebiete sind jeweils konvex.
            huelle = differenz + I(-2 * eps, 2 * eps)
            ecken = [lesen(str(d + eb - e21)) for d in (differenz.l, differenz.h)
                     for eb in (-eps, eps) for e21 in (-eps, eps)]
            ok = all(v == KLASSEN[index] for v in ecken)
            assert ok == (lesen(str(huelle.l)) == lesen(str(huelle.h)) == KLASSEN[index])
            # Überlappend mit synchroner Einstellung für jeden Wert der Box:
            # Hälfte der Differenz als identische Meldung, dazu gegensinnige
            # Fehlerpaare an den zwei Kontakten mit Betrag |Differenz|/4.
            ueberlappt = versatz != 0 and differenz.mag() <= 4 * eps
            stufen[str(eps)] = {"robust": ok, "ueberlappt_mit_null": ueberlappt,
                                "fehlerecken": len(ecken)}
        antworten.append({"soll": KLASSEN[index], "paket": str(signal),
                          "kontrast": differenz.data(), "alter_strom": strom_alt.data(),
                          "endliche_Last_b_Gradient": offene_last.data(),
                          "nativer_Empfang_Mitte": str(gesamt), "stufen": stufen})
    assert len({tuple(a["alter_strom"]) for a in antworten}) == 1
    basis = F(antworten[1]["nativer_Empfang_Mitte"])
    for a in antworten:
        lo, hi = map(F, a["kontrast"])
        assert lo <= F(a["nativer_Empfang_Mitte"]) - basis <= hi
    return antworten


def berechnen():
    assert __debug__, "Ohne -O starten."
    pruefsummen(ROOT, "Vorab_SHA256SUMS")
    assert sha256(REFERENZ.read_bytes()).hexdigest() == PLAN["quellpaket_sha256"]
    assert DELTA == F(PLAN["delta"])
    with TemporaryDirectory() as tmp:
        ort = Path(tmp)
        with ZipFile(REFERENZ) as z:
            z.extractall(ort)
        pruefsummen(ort, "SHA256SUMS")
        sys.path.insert(0, tmp)
        from basislauf import sources
        anschluss = json.loads((ort / "Messorte.json").read_text())
        daten = sources()
        assert len(daten) == 10
        ergebnisse = {name: einstellungen(daten[name], anschluss) for name in sorted(daten)}
    reihenfolge = json.loads((ROOT / "Reihenfolge.json").read_text())
    alle = [a for trio in ergebnisse.values() for a in trio]
    assert sorted(reihenfolge) == list(range(30))
    pakete = [alle[i]["paket"] for i in reihenfolge]
    # Der isolierte Leser erhält weder Dateipfade noch Schlüssel oder Feldwerte.
    def auslesen(eingabe):
        with TemporaryDirectory() as cwd:
            p = subprocess.run([sys.executable, "-I", str(ROOT / "lesen.py")],
                               input=json.dumps(eingabe),text=True,cwd=cwd,
                               capture_output=True,check=True)
        return json.loads(p.stdout)
    meldungen = auslesen(pakete)
    assert meldungen == [alle[i]["soll"] for i in reihenfolge]
    assert auslesen([None, str(SCHWELLE), str(-SCHWELLE), "defekt"]) == ["offen"]*4
    for eps in STUFEN[:1]:
        assert all(a["stufen"][str(eps)]["robust"] for a in alle)
    vertauscht = auslesen([str(-F(x)) for x in pakete])
    tausch = dict(zip(KLASSEN, reversed(KLASSEN)))
    assert vertauscht == [tausch[m] for m in meldungen]
    robust = {str(e):sum(a["stufen"][str(e)]["robust"] for a in alle) for e in STUFEN}
    kollision = {str(e):sum(a["stufen"][str(e)]["ueberlappt_mit_null"] for a in alle) for e in STUFEN}
    return {"faelle":ergebnisse, "anzahl":len(alle), "blind_korrekt":len(meldungen),
            "robust_von_30":robust, "ueberlappende_verschobene_von_20":kollision,
            "pakete":pakete, "blindantworten":meldungen, "schwelle":str(SCHWELLE),
            "p3":"HOLD", "physische_Pilotradien":"0/8 NOT_RUN", "P3_Pruefpunkte":"0/60 NOT_RUN"}


if __name__ == "__main__":
    print(json.dumps(berechnen(), indent=2, ensure_ascii=False, sort_keys=True))
