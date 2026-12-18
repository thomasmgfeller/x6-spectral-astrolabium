# SPDX-License-Identifier: Apache-2.0
"""Stationäre Vorbereitung für W=2048, getrennt von der späteren Dynamik.

Wie in #551 dient der Zustand mit W=2042 als Newtonstart. Erst nach
der Zertifizierung des vollständigen Gleichgewichts werden die Eingänge
auf die Vergangenheit von 7 und die geeichten Parameter beschränkt.
Die stationäre Präparation selbst ist keine kausale Erzeugung.
"""
import json
import sys
from fractions import Fraction as Q
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE.joinpath(*(["vorstudie"] * 10))
sys.path.insert(0, str(SOURCE))
import aufbau as src

sys.path.insert(0, str(src.O))
import kopplung as old

W = 2048
G = Q(1, 2**38)


def _prepare(n):
    joint = old.Joint(f"V{n}-", 2042)
    joint.q.W = W
    # Markierungsleser und zusätzliche Last bleiben ausgeschaltet.
    root = joint.approximate(G, 0, 0)
    cert = joint.certify(root, G, 0, 0)
    assert cert["steller_ok"] and joint.q.W == W
    bounds = cert["grenze"]
    assert bounds["alpha"] < 1
    assert bounds["beta"] + bounds["alpha"] * src.RAD < src.RAD
    for key in ("zeitabstand", "wmin", "reserve", "kleinster_weg"):
        assert bounds[key] > 0

    k, m, a, b, _ = joint.q.p
    assert src.params(n) == [src.boxq(x, Q("1e-62")) for x in (k, k*m, k*m*a, k*m*b)]

    # packet erhält nur die 19 frühen Zeiten. Die übrigen Felder des
    # Gleichgewichts sind gesperrt, auch Gewichte und Wegbelegungen.
    early = {i: cert["x"][i] for i in src.P}
    start, end = src.packet(n, {"x": early})
    assert (start, end) == src.packet(n, cert)
    assert set(start) == {"zeit", "k", "H", "A"}
    assert set(start["zeit"]) == set(map(str, src.P))
    return {"start": start, "endkraft": end}


def generate():
    if not __debug__:
        raise RuntimeError("Assertions erforderlich")
    assert src.ROOT == SOURCE and old.ROOT == src.O
    assert src.RAD == old.RAD == Q("1e-48")
    assert src.plan["Ordnungen"] == [25, 26]
    assert W not in src.plan["Archiv"] + src.plan["Zusatz"]
    assert len(src.P) == 19 and set(src.P).isdisjoint({8, 9, 10, 21})
    src.geometry()
    paths = json.loads((src.O / "daten" / "Netz.json").read_bytes())["Pfade"]
    assert json.loads(json.dumps(old.P)) == paths
    assert all(p[-3:] == [[7, 8], [8, 9], [9, 10]] for p in paths)
    return {f"{n}_{W}": _prepare(n) for n in (25, 26)}


if __name__ == "__main__":
    sys.stdout.buffer.write(src.raw(generate()))
