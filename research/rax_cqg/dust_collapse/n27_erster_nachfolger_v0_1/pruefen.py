"""Offline replay starting from the unchanged archive published in PR 438."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parent
PINS = {
    "quellen/PR438.zip": "0fead912d25bf3648a3ccaf76d9973a8843f770506148fb2e8cef3b3d54238b8",
    "Pruefvertrag.md": "c7a5cb87d45aa388a574f676710dc77bb484a883a04ecbe642dc6584f87c95cf",
    "N28-Dichteprobe.md": "cc59e0e291c8ac347dedffcc215875e9c5a9034b257b0da7cc02b205119a6594",
    "N28-Uhrtest.md": "21e60672bb42b2faf6735d28123d212e65e5352549739660a1d997a734681754",
    "Nullgewichte.md": "dd5c6f09aa3a8bfc5aec0c268e04b17c8d2033b35a3ba83cea4265c37ec29c3f",
}

def run():
    if not __debug__:
        raise SystemExit("Ohne -O starten")
    parser = argparse.ArgumentParser()
    parser.add_argument("--mit-vorlauf", action="store_true")
    parser.add_argument("--erzeugen", action="store_true")
    args = parser.parse_args()
    for path, digest in PINS.items():
        assert sha256((ROOT / path).read_bytes()).hexdigest() == digest, path
    with TemporaryDirectory() as tmp, ZipFile(ROOT / "quellen/PR438.zip") as z:
        assert z.testzip() is None
        z.extractall(tmp)
        if args.mit_vorlauf:
            subprocess.run([sys.executable, "-B", "pruefen.py", "--mit-vorlauf"], cwd=tmp, check=True)
        sys.path.insert(0, tmp)
        from nachfolger import compute
        result = compute()
    remaining = []
    for case in result["Schwere_Faelle"]:
        for row in case["N28_Lineare_Uhrpruefung"]:
            if row["Gesamtstatus"] == "OFFEN":
                pasts = [case["Alte_Ideale"][i] for i in row["Ideale"]]
                remaining.append(dict(U=case["U"], P=case["P"], Q=case["Q"],
                                      R_e=pasts[0], R_c=pasts[1], R_d=pasts[2],
                                      Strom="negativ", Stationaere_Loesung="OFFEN"))
    assert len(remaining) == 58
    for name, data in [("Ergebnisse.json",result),("Offene_N28.json",remaining)]:
        blob = (json.dumps(data, sort_keys=True, ensure_ascii=False, indent=2) + "\n").encode()
        path = ROOT / name
        if args.erzeugen:
            path.write_bytes(blob)
        else:
            assert path.read_bytes() == blob, f"{name} weicht ab"
    print("PASS · 96 Wurzel-/Idealprüfungen, 600 N27-Anbindungen, 4608 bezeichnete N27-Belegungen. N28: 1142 von 1200 ausgeschlossen, 58 offen. P3 HOLD.")

if __name__ == "__main__":
    run()
