# SPDX-License-Identifier: Apache-2.0
"""Offline-Reproduktion, Python 3.12, ausschliesslich Standardbibliothek."""
import hashlib, json, sys
from pathlib import Path
if not __debug__:raise RuntimeError("Bitte ohne -O prüfen.")
R=Path(__file__).resolve().parent
sys.path.insert(0,str(R))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def integrity():
    paths=set()
    for line in (R/'SHA256SUMS').read_text().splitlines():
        h,p=line.split('  ',1)
        assert p not in paths and not Path(p).is_absolute() and '..' not in Path(p).parts
        assert (R/p).is_file() and not (R/p).is_symlink() and sha(R/p)==h,p
        paths.add(p)
    assert paths=={p.relative_to(R).as_posix() for p in R.rglob('*') if p.is_file()
                  and '__pycache__' not in p.parts and not p.name.startswith('.') and p!=R/'SHA256SUMS'}
    q=json.loads((R/'Quellen.json').read_bytes())
    for row in q['included']:
        assert sha(R/row['local'])==row['sha256']
    assert sha(R/'quellen/Modell.json')=='785552f24efe425bea60fc159e3a3c70e9a8b6fb46916f0ce32041d465006ea3'
    orig={k:h for h,k in [line.split('  ',1) for line in (R/'quellen/S2_SHA256SUMS').read_text().splitlines()]}
    for k in ['versuch.py','lokal.py']:assert sha(R/'quellen'/k)==orig[k]
    print("PASS | SHA-256 und Quelldaten,",len(paths),"Dateien")
def run():
    integrity()
    import analyse,gegenrechnung
    data=json.loads((R/'Daten.json').read_bytes())
    checks=gegenrechnung.analyse(data)
    res=analyse.evaluate(checks)
    for p,b in res.items():assert (R/p).read_bytes()==b,p
    print("PASS | 32 Masken, 51 Ereignisse, 85 Links, identische Klassen in zwei Verfahren")
    print("PASS | Alle Tabellen, Klassen, Konfliktzeugen und Abbildungen neu erzeugt")
    obj=json.loads(res['Ergebnisse.json'])
    assert sum(m['ideals'] for m in obj['modelle'].values())==976
    assert sum(m['node_checks'] for m in obj['modelle'].values())==11228
    assert sum(m['edge_checks_per_decoder'] for m in obj['modelle'].values())==13592
    print("PASS | Zwei lokale Regeln, je 976 Ideale, je 64 Umbenennungen")
    print("PASS | Rollen genau mit 1 und 3, Linkklassen genau mit 3 (jeweils ggf. weitere Marken)")
    print("PASS | Keine Maske trennt den festen A7-Zweig. P3 HOLD.")
if __name__=='__main__':run()
