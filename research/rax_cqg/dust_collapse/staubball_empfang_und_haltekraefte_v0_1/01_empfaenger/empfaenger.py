"""Exakte stationäre Auswertung auf dem archivierten leeren Sektor."""
from fractions import Fraction as F
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parent
PLAN = json.loads((ROOT / "Pruefplan.json").read_bytes())


def gepruefte_quelle(datei, schluessel):
    daten = (ROOT / "quellen" / datei).read_bytes()
    assert sha256(daten).hexdigest() == PLAN[schluessel]
    return daten


def rechnen():
    assert __debug__, "Python ohne -O ausführen"
    quelle = gepruefte_quelle("CST_DUST_Uhrenversuch_Pruefpaket.zip", "uhrenpaket_sha256")
    with TemporaryDirectory() as tmp, ZipFile(BytesIO(quelle)) as archiv:
        pfad = Path(tmp)
        archiv.extractall(pfad)
        subprocess.run([sys.executable, "-B", "wiederholen.py"], cwd=pfad, check=True, stdout=sys.stderr)
        basis = json.loads((pfad / "Ergebnisse.json").read_bytes())
        reihenfolge = json.loads((pfad / "Reihenfolge.json").read_bytes())
        with ZipFile(pfad / "basis/CST_DUST_Seitensignal_an_Ereignis_21_Pruefpaket.zip") as seite:
            seitentest = json.loads(seite.read("Ergebnisse.json"))["Faelle"]

        def blindlesen(meldungen):
            antwort = subprocess.check_output([sys.executable, "-I", str(pfad / "lesen.py")],
                                             input=json.dumps(meldungen).encode(), cwd=pfad)
            return json.loads(antwort)

        kontraste = []
        versatzliste = list(map(F, PLAN["empfaenger"]["sollversatz"]))
        for name, trio in sorted(basis["faelle"].items()):
            seite = seitentest[name]
            assert F(seite["D_Seite_mit_Uhrspielraum"][0]) > 0
            assert F(seite["D_Empfang_mit_Uhrspielraum"][0]) > 0
            assert F(seite["kleinste_Ordnungsluecke_unten"]) > 0
            for delta, fall in zip(versatzliste, trio, strict=True):
                lo, hi = map(F, fall["kontrast"])
                # dB/dtau_b = -2(tau_c-tau_b); both contacts strictly precede c.
                arm_min = 1 - F(17, 32) - max(versatzliste)
                assert arm_min > 0
                assert (lo > 0 if delta < 0 else hi < 0 if delta > 0 else lo == hi == 0)
                for k in map(F, PLAN["empfaenger"]["lasten"]):
                    # First solve q's equation with the old clocks, then test b.
                    if k > 0 and delta != 0:
                        distanz_zur_null = min(abs(lo), abs(hi))
                        kraft_unten = 2 * arm_min * k * distanz_zur_null / (1+k)
                        assert kraft_unten > 0
                kontraste.append((name, delta, fall))
        assert len(kontraste) == 30
        register = {}
        for k in map(F, PLAN["empfaenger"]["lasten"]):
            protokoll = []
            for name, delta, fall in kontraste:
                # Free b: q=B. With k>0 the q equation then requires q=B=0.
                # For k=0 all archived fields work. For k>0 choose the archived
                # synchronous member: both old-field derivatives vanish there.
                lo, hi = map(F, fall["kontrast"])
                if k == 0:
                    final = delta
                    anzeige = fall["paket"]  # Original digitised contacts at q=B.
                    interval = [str(lo), str(hi)]
                else:
                    final = F(0)
                    anzeige = "0"
                    interval = ["0", "0"]
                protokoll.append(dict(praeparation=name, vorher=str(delta), nachher=str(final),
                                      relative_zeitstoerung=str(abs(delta-final)), anzeige=anzeige,
                                      exaktes_anzeigeintervall=interval, soll=fall["soll"]))
            meldungen = [protokoll[i]["anzeige"] for i in reihenfolge]
            blind = blindlesen(meldungen)
            assert len(blind) == len(protokoll)
            richtig = sum(v == protokoll[i]["soll"] for i, v in zip(reihenfolge, blind))
            assert richtig == (10 if k > 0 else 30)
            register[str(k)] = dict(urspruengliche_stellung_blind_richtig=richtig,
                                    einstellungen=protokoll, reihenfolge=reihenfolge, blindantworten=blind)

    flaeche = {}
    for name in ("N23_light", "N23_heavy"):
        beleg = seitentest[name]["flacher_Kontrollzeuge"]
        r1, r2 = sorted(map(F, beleg["beide_Radien_Seitenmargen_unten"]))
        assert all(F(x) > 0 for x in beleg["beide_Radien_Seitenmargen_unten"].values())
        assert beleg["Paare"] == 300 and F(beleg["kleinste_Kegelmarge_unten"]) > 0
        fehler = (r2**2-r1**2)/(r2**2+r1**2)
        assert fehler == F(beleg["Flaeche_unvermeidbarer_relativer_Punktfehler"])
        flaeche[name] = dict(kontrollradien=[int(r1),int(r2)], anzeige_am_synchronen_paar=["0","0"],
                             flaechenverhaeltnis=str((r2/r1)**2), relativer_minimax_flaechenfehler=str(fehler))
    masse = json.loads(gepruefte_quelle("Masseneichung.json", "massenregister_sha256"))
    zeile = masse["Staub"]["Transfer"]["N23/heavy/Zwei_Links_Nennpunkt/1"]
    lo, hi = map(F, zeile["M_Q"])
    ziel = F(zeile["Ziel_nominell"])
    assert hi < ziel*F(98, 100) and masse["physische_Masseneichung"]["externer_positiver_Standard"] is None
    return dict(lasten=register, flache_N25_Kontrollen=flaeche,
                masse=dict(nominell=str(ziel), intervall_Q=[str(lo), str(hi)],
                           unabhängiger_positiver_Standard=None),
                p3=dict(status="HOLD", physische_pilotradien="8 NOT_RUN", pruefpunkte="60 NOT_RUN"))


if __name__ == "__main__":
    print(json.dumps(rechnen(), indent=2, ensure_ascii=False) )
