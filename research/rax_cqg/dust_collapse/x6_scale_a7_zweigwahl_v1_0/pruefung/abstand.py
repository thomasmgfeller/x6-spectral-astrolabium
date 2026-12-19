# SPDX-License-Identifier: Apache-2.0
"""Globale Trennung der Zeitfaktoren im Sechszeilensystem an 8.

Vorausgesetzt sind die Ordnung, die S1-Zeitordnung, Gewichtsgrenzen,
Normgleichungen und die Stellergleichung an 3. Es genügt, dass die vier
Quellzeiten höchstens 5*10^-7/2^21 von einer der 76 Sollzeilen abweichen.
Am Leser wird die ganze S2-Aufteilung s in [-1,1] einschliesslich des
Geräteterms für 0 <= h <= 1 zugelassen. Die Prüfung braucht keine Wahl
des kleineren Leserzweigs und keine vorgegebenen Ausgangsdaten.

Alle Entscheidungen beruhen auf ganzen Zahlen oder Brüchen. Die Rechnung
benutzt unveränderte Hilfsfunktionen aus S4, quellen/zeiten.py.
"""
from fractions import Fraction as Q
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import json

if not __debug__:
    raise RuntimeError("Bitte ohne -O und -OO starten.")

SRC = Path(__file__).resolve().parent / "intervall"


def load():
    script = SRC / "zeiten.py"
    digest = "f62eabbdeac922077c6766c418479b9d51c46be4642dd4265fae25d1bb73a2e7"
    assert sha256(script.read_bytes()).hexdigest() == digest
    spec = spec_from_file_location("x6_s4_zeiten", script)
    helper = module_from_spec(spec)
    spec.loader.exec_module(helper)
    data = (SRC / "Modell.json").read_bytes()
    assert sha256(data).hexdigest() == helper.MODEL
    return helper, *json.loads(data)


def structure(z, model):
    """Nur die benötigten Eingangszeilen und die vollständige Bilanz an 3."""
    C = z.C
    graphs = {n: z.graph(n, model) for n in (25, 26)}
    for n, (P, F, O) in graphs.items():
        assert {3, 4, 5, 6} <= P[13] and {11, 12, 13} <= P[14] and 14 in P[7]
        assert all(F[i] == {0: -8*C, 1: 16*C, 2: -9*C, 3: C} for i in (4, 5, 6))
        assert F[13] == {3: -8*C, 4: C, 5: C, 6: C}
        assert F[18] == {1: -8*C, 2: 16*C, 15: -9*C, 16: C-1, 17: C-1, 20: C}
        assert F[3] == {0: 16*C, 1: -9*C, 2: C}
        assert O[3] == {4: C, 5: C, 6: C, 11: 16*C, 13: -8*C,
                        **{j: -8*C for j in range(23, n-1)}}
        for j in range(23, n-1):
            assert P[j] == P[23] and F[j] == F[23]
        # Keine Abhängigkeit der für J3 benötigten Zeiten von der Leserwurzel.
        assert all(18 not in P[j] for j in (*z.INNER, 16, 19, 21))
    for k in (0, 1):
        for i in (3, *z.INNER, 16, 18, 19, 21):
            assert graphs[25][k][i] == graphs[26][k][i]
    return graphs[25][:2]


def reader(z, v, roots, P, F):
    """Von den S4-Vorschlägen zu vier strikten Vorzeichen für alle s.

    Bei y,t17,t20 in (4,6) sind beide Paarquadrate kleiner als 4.
    Beide Paarwerte liegen in [1-e,1], e=1/C. Relativ zur festen
    S4-Referenz ist die Änderung von F18 höchstens 8e. Der S2-Term
    -e*(y-(t17+t20)/2)*h*(1-s²)/2 hat Betrag höchstens e. Damit
    ist 9e eine gemeinsame Schranke. Die Koeffizienten dürfen für
    die Abschätzung unabhängig variieren. Das ausgeschriebene
    Polynom in y verwendet eine bei der Gewichtsvariation fixierte
    Aufteilung, wie bei S2 mit s=clip((t20-t17)/h).
    """
    C, D = z.C, z.D
    assert len(roots) == 2 and D % 10**8 == 0
    assert all(4*D < v[j][0] <= v[j][1] < 6*D for j in (17, 20))
    assert sum(F[18].values()) - 2 > 0  # Leitkoeffizient bleibt positiv.
    margin, intervals = [], []
    for idx, (a, b) in enumerate(roots):
        l, u = a-D//10**8, b+D//10**8
        assert max(v[i][1] for i in P[18]) < l < u < 6*D
        assert l > 4*D
        left = z.Fwerte(v, F[18], l)
        right = z.Fwerte(v, F[18], u)
        margin.extend((left[0], -right[1]) if idx == 0 else (-left[1], right[0]))
        intervals.append((l, u))
    # Fwerte ist mit C*D² skaliert. Vier geprüfte Vorzeichen (+,-,-,+).
    assert min(margin) > 9*D**2
    assert intervals[0][1] < intervals[1][0]
    return intervals, min(margin)


def t3_range(z, v, F):
    """Grobe, von der Leserwahl unabhängige Einschliessung von t3."""
    D, S = z.D, z.S
    b = v[2][0]
    assert v[2][1] == b and 1999*D < 1000*b < 2001*D
    # Falls t3 >= 4: F4(t3) = 35 - 9*t2² + (18*t2-32)t3 - t3²
    # ist schon an 4 negativ und fällt weiter. Die lineare Funktion
    # F4(y) hat in y dieselbe negative Steigung 18*t2-32-2*t3.
    # Also existiert keine zulässige Nullstelle y>t3.
    assert 35*D**2 < 9*(4*D-b)**2 and 18*b-32*D < 8*D
    # 0=F13 < 19-5*(t13-t3)² ergibt t4,t5,t6 < t13 < 6.
    assert 19 < 5*(6-4)**2
    u = v | {3: (D, 4*D), 4: (D, 6*D), 5: (D, 6*D), 6: (D, 6*D)}
    # An der rechten Schranke sind Wert, Ableitung und Leitkoeffizient
    # positiv. Auch die zweite mögliche Wurzel von F21 ist eingeschlossen.
    for j, limit in ((11, 25), (23, 30)):
        assert sum(F[j].values()) > 0
        assert z.Fwerte(u, F[j], limit*D)[0] > 0
        assert z.G(u | {j: z.point(limit*D)}, F, j)[0] > 0
    # J3, alle Gewichte in [0,1], höchstens zwei letzte Innenorte.
    Jmax = 3*6 + 16*25 + 8*6 + 2*8*30 + (16+9+1)*4
    assert Jmax == 1050
    assert Q("3.165") < Q(19, 6) - Q(2048+Jmax, S)
    assert Q(19, 6) + Q(2048+Jmax, S) < Q("3.169")


def run():
    z, model, table = load()
    D, C, S = z.D, z.C, z.S
    assert C == 10**11 and S == 2**21 and D % 2000 == 0
    assert set(table) == {"H", "G"}
    assert z.Z == (15, 17, 20, 22)
    P, F = structure(z, model)
    bounds = []
    strengths = []
    for g, kmax in (("H", 32), ("G", 6)):
        assert set(table[g]) == {str(k) for k in range(-kmax, kmax+1) if k}
        for key, tau in table[g].items():
            v, roots = z.vorlauf(g, int(key), tau, P, F)
            # Die Hülle wird auch für die frei bestimmten Hilfsimpulse aus
            # t_Z = tau + (I+11ᵀ)pi/K verwendet, bei |pi_i|<=1e-7, K>=S.
            for j, a in zip(z.Z, tau, strict=True):
                r = Q(5, 10**7*S)
                assert Q(v[j][0], D) <= Q(a)-r <= Q(a)+r <= Q(v[j][1], D)
            intervals, margin = reader(z, v, roots[18], P, F)
            strengths.append(margin)
            t3_range(z, v, F)
            for idx in range(8):
                low = (6330+idx)*(D//2000)
                high = low + D//2000
                t = z.innen(v, P, F, (low, high))
                # Das grössere Ende beider Leserintervalle ist massgeblich.
                # Aus 14 ≺ 7 folgt t7-t11 > t14-t11.
                bounds.append((t[12][0]-t[13][1], t[14][0]-intervals[1][1],
                               t[14][0]-t[11][1]))
    assert len(bounds) == 608 and len(strengths) == 76
    lower = [Q(min(col), D) for col in zip(*bounds)]
    assert all(v > Q(limit) for v, limit in zip(lower, ("0.10957", "0.60341", "1.60522")))
    min_margin = Q(min(strengths), C*D**2)
    assert min_margin > Q("1.2406e-8") > Q(9, C)

    def floor(x):
        assert 0 < x < 10
        a = (x*10**14)//1
        return f"{a // 10**14}.{a % 10**14:014d}"

    return {
        "N": [25, 26], "Sollzeilen": len(strengths),
        "Zeitkaesten_gemeinsam": len(bounds), "Wurzeln_18_je_Zeile": 2,
        "Wurzeln_21_je_Zeile": 2,
        "Bereich": {"W": [0, 4096], "K_min": S, "pi_abs_max": "1e-7",
                    "s": [-1, 1], "h": [0, 1], "epsilon": "1e-11"},
        "F18_Referenz_abs_unten_an_Pruefstellen": floor(min_margin),
        "F18_Abweichung_max_an_Pruefstellen": "9e-11",
        "J3_abs_oben": 1050, "t3_offen": ["3.165", "3.169"],
        "Untergrenzen": dict(zip(("t12-t13", "t14-t18", "t7-t11"), map(floor, lower))),
        "Status": "Notwendige Schranken für zulässige Lösungen. Keine Existenz- oder Auswahlregel."
    }


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True, ensure_ascii=False))
