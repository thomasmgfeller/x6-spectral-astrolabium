"""Rationale Projektionsgrenze aus dem alten N23-Uhrfenster und der ruhenden Kugelmitte."""
import ast
import json
import subprocess
import sys
from fractions import Fraction as F
from hashlib import sha256
from io import BytesIO
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parent
ZENTRUM = "eebc4dc8cdae2493c3cf784fbe8eb0a6eb5611cb97b7075fe40c420ad64cce43"


def auswerten(schwelle):
    data = (ROOT/"quellen/N23_Zentrum.zip").read_bytes()
    assert sha256(data).hexdigest() == ZENTRUM
    with ZipFile(BytesIO(data)) as z:
        for line in z.read("SHA256SUMS").decode().splitlines():
            h, name = line.split("  ", 1)
            assert h == sha256(z.read(name)).hexdigest()
        with TemporaryDirectory() as t:
            z.extractall(t)
            subprocess.run([sys.executable, "-B", "pruefen.py"], cwd=t, check=True)
        register = json.loads(z.read("Ergebnisse.json"))
        with ZipFile(BytesIO(z.read("eingaben/PR423_Pruefpaket.zip"))) as parent:
            with ZipFile(BytesIO(parent.read("eingaben/PR422_Pruefpaket.zip"))) as basis:
                felder = json.loads(basis.read("Ergebnisse.json"))
                paar = json.loads(basis.read("eingaben/Vergleichspaar.json"))
                baum = ast.parse(basis.read("modell.py"))
                collar, = [ast.literal_eval(node.value) for node in baum.body
                           if isinstance(node,ast.Assign) and len(node.targets)==1
                           and getattr(node.targets[0],"id",None)=="COLLAR"]
    assert paar["external_mass_standard"] is None
    assert all(paar[k] is None for k in ("physical_radius_light","physical_radius_heavy"))
    rel = {tuple(ij) for ij in paar["relation"]}
    rel.update((i,22) for i in felder["Vergangenheit_22"])
    rel.update((22,j) for j in felder["Zukunft_22"])
    assert {(0,j) for j in range(1,23)} <= rel and (22,21) in rel
    result = {}
    for side, m in register["Praeparationen"].items():
        uhren = felder["Randpraeparationen"][side]["Zwei_Links_Parameterrechteck"]["normierte_Uhren"]
        sicher=[i for i,(l,h) in enumerate(uhren) if F(15,32)<=F(l)<=F(h)<=F(17,32)]
        moeglich=[i for i,(l,h) in enumerate(uhren) if F(h)>=F(15,32) and F(l)<=F(17,32)]
        assert sicher==moeglich==[21,22] and not set(sicher)&set(collar) and len(collar)==8
        L = F(m["Linsenbeweis"]["Radius_unten"])
        t0 = F(uhren[0][0])
        d15 = F(m["Distanzen_zu_15_oben"][0])
        dmin = L - (F(uhren[15][1])-F(1,2))/8 - d15
        def rho(u): return L - (u-F(1,2))/8
        def differenz(u,anteil):
            # Für Anteil p>1/2 muss mindestens der Winkel cos(theta)=1-2p erreicht werden.
            return (u-t0)**2 - (dmin**2 + rho(u)**2 + 2*(2*anteil-1)*dmin*rho(u))
        ende = F(17,32)
        s = ende-t0
        rmin = rho(ende)
        assert dmin>0 and rmin>0 and s>0
        numerator = dmin**2+rmin**2-s**2
        cosunter = min(F(0),numerator/(2*dmin*rmin))
        assert -1 < cosunter <= 0
        cap = (1-cosunter)/2
        alt = 1-F(m["Gegensonde"]["cos_halber_Winkel_unten_bei_Empfang_im_Fenster"])**2
        assert cap < alt < schwelle < 1
        assert differenz(ende,schwelle)<0 and differenz(F(1),schwelle)>0
        lo,hi=ende,F(1)
        for _ in range(48):
            mid=(lo+hi)/2
            if differenz(mid,schwelle)<0: lo=mid
            else: hi=mid
        # Unabhängige Kugelschnitt-Kontrolle an den eingrenzenden Grenzradien.
        h = (s*s-(rmin-dmin)**2)/(2*dmin)
        assert numerator<0 and cap==h/(2*rmin)
        result[side] = {k:str(v) for k,v in dict(Radius_unten=L, Abstand_Zentrum_zu_0_unten=dmin,
            Abstand_Zentrum_zu_Sonde_unten=rmin, Lichtweg_oben=s, alte_Kappe_oben=alt,
            neue_Kappe_oben=cap, frueheste_notwendige_Uhr_unten=lo, Nullstelle_oben=hi).items()}
    return dict(Zweige=result, Modellrandmarken=list(collar),Im_Fenster=sicher,
                Gemeinsame_Ordnungsrelation=[22,21], Randmarken_im_Fenster=[],
                physische_Pilotradien=register["physische_Pilotradien"],
                physische_P3_Punkte=register["physische_P3_Punkte"], externes_Massennormal=None)


if __name__ == "__main__":
    a=json.loads((ROOT/"quellen/Abdeckung.json").read_bytes())
    print(json.dumps(auswerten(F(a["262144"]["ausreichende_Abdeckung_alle_Serien"])),indent=2))
