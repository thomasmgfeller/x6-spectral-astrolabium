# SPDX-License-Identifier: Apache-2.0
"""Trennversuch mit unabhängig veränderten Solluhren der Paarquellen.

Diese Zusatzpräparation gehört nicht zu den 76 Zeilen von S1. Die Impulse p
sind von aussen festgehaltene Daten des Lesers. Die Kopplungsentscheidung
verwendet keinen stationären Wert. Erst danach dient das S1-Zentrum als
numerischer Startpunkt und zur Festlegung von t9, t10, w16 im Existenztest.
Alle tragenden Ungleichungen werden mit ganzen Zahlen und Brüchen geprüft.
"""
from decimal import Context, Decimal, localcontext
from fractions import Fraction as Q
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from math import lcm
from pathlib import Path
import json

if not __debug__:
    raise RuntimeError("Mit aktiven Assertions ausführen.")
SRC = Path(__file__).resolve().parent / "quellen"
K = 2**22
EPS = Q(1, 10**11)
R = Q(1, 10**45)
Z = (15, 17, 20, 22)
SKALA = 10**83


def _quelle(name, digest):
    raw = (SRC / name).read_bytes()
    assert sha256(raw).hexdigest() == digest, name
    return json.loads(raw)


def _modul():
    datei = SRC / "kontrollweg.py"
    assert sha256(datei.read_bytes()).hexdigest() == "0b35b9d5c96f305adfa9c87b3e847d5807546da6c6f96394d0759ac12afa6f85"
    spec = spec_from_file_location("_trennung_s1", datei)
    kw = module_from_spec(spec)
    spec.loader.exec_module(kw)
    assert (kw.EPS, kw.Z, kw.S) == (EPS, Z, 2**21)
    return kw


def _leser(payload):
    """Nur die am Paar übermittelten Impulse werden verglichen."""
    assert len(payload) == 2 and len(set(payload.values())) == 2
    klein = min(payload.values())
    return {i: 1 - EPS * int(p == klein) for i, p in payload.items()}


def _vorschlag(A):
    # Das Ergebnis darf ungenau sein. Die Kontrolle verwendet danach
    # ausschliesslich die gerundeten ganzzahligen Einträge von SKALA * B.
    n = len(A)
    with localcontext(Context(prec=115)):
        m = [[Decimal(v.numerator) / Decimal(v.denominator) for v in row] +
             [Decimal(int(i == j)) for j in range(n)] for i, row in enumerate(A)]
        for i in range(n):
            k = max(range(i, n), key=lambda j: abs(m[j][i]))
            m[i], m[k] = m[k], m[i]
            piv = m[i][i]
            m[i] = [v / piv for v in m[i]]
            for j in range(n):
                if i != j and m[j][i]:
                    a = m[j][i]
                    m[j] = [u - a * v for u, v in zip(m[j], m[i])]
        return [[round(v * SKALA) for v in row[n:]] for row in m]


def _dot(a, b):
    return sum(i*j for i, j in zip(a, b, strict=True))


def _ganz(values):
    den = lcm(*(v.denominator for v in values))
    return [v.numerator * (den // v.denominator) for v in values], den


def _nachweis(kw, poly, x, pflicht, frei, radius):
    """G = Pflichtgradient, A = G', B = rationale Näherungsinverse."""
    for schritt in range(12):
        wert, g, H, L = kw.ableiten(poly, x)
        A = [[H[i][j] for j in frei] for i in pflicht]
        B = _vorschlag(A)
        rhs, den = _ganz([g[i] for i in pflicht])
        korr = [Q(_dot(row, rhs), SKALA * den) for row in B]
        e = max(map(abs, korr))
        if e < Q(1, 10**62):
            break
        for i, z in zip(frei, korr, strict=True):
            x[i] -= Q(round(z * SKALA), SKALA)
    else:
        raise ArithmeticError("Keine Näherung gefunden")
    # Zeilensumme von |I-BA| exakt. Die dritte Ableitung ist konstant.
    cols = [_ganz(col) for col in zip(*A, strict=True)]
    eta = max(sum(abs(int(i == j) - Q(_dot(row, col), den * SKALA))
                  for j, (col, den) in enumerate(cols)) for i, row in enumerate(B))
    lip = max(sum(abs(a)*L[i] for a, i in zip(row, pflicht, strict=True)) / SKALA for row in B)
    assert type(lip) is Q and type(eta) is Q and type(e) is Q
    q = eta + radius * lip
    assert eta < 1 and q < 1 and e + q * radius < radius
    return wert, g, H, L, schritt, e, eta, q


def _fall(kw, c0, tau0, a):
    n, d = a["n"], Q(a["d"])
    assert (a["g"], a["k"], a["W"], a["K"]) == ("H", 32, 2049, K)
    T = n - 1
    dp = EPS * d
    assert dp > 0
    p = [Q(0), -dp/2, dp/2, Q(0)]
    paar = _leser({17:p[1], 20:p[2]})
    c = c0 | {(i, 18):v for i,v in paar.items()}
    assert c == c0 and c[20,18] - c[17,18] == EPS
    tau = list(tau0)
    tau[1] += dp/K
    tau[2] -= dp/K
    zeiten = [u + (v + sum(p))/K for u, v in zip(tau, p)]
    xdiff = zeiten[2] - zeiten[1]
    assert tau[2] - tau[1] == -2*dp/K and xdiff == -dp/K
    # Beide Paarzeilen unterscheiden sich ausschliesslich am Leser.
    A17 = {j:v for (i,j),v in c.items() if i == 17}
    A20 = {j:v for (i,j),v in c.items() if i == 20}
    assert A17 | {18:Q(1)} == A20 and A20[18] == 1
    bound = sum(map(abs, A20.values()))
    assert bound == {25:59, 26:67}[n] and K > bound
    assert abs(xdiff) >= EPS*Q(1901,10**6)/K
    # Untere Schranke für max |R_i| bei Wahl der früheren Uhr 20.
    rmin = dp * (1 - bound/K)/2
    assert type(rmin) is Q and rmin > Q("9.5048e-15")
    # Mit demselben xdiff und der umgekehrten Wahl entsteht die negative
    # Differenz -EPS*w18*D - dp*(1-mittel/K) < -2*rmin für jedes D,w18 > 0.
    assert _leser({17:zeiten[1],20:zeiten[2]}) == {17:1,20:1-EPS}

    # Die ursprünglichen stationären Werte werden erst ab hier gelesen.
    y0 = [Q(v, 10**72) for v in a["center"]] + p
    y = y0.copy()
    for i, t in zip(Z, zeiten):
        y[i] = t
    fest = {**dict.fromkeys(range(4),Q(1,8)), **dict.fromkeys(Z,Q(0)),
            7: Q(786361718748578919257229775609,2*10**32), T:Q(1,2**20)}
    innen = [i for i in range(3,T) if i not in (8,9,10)]
    dichte = [4,5,6,11,12,13,14,16,19,18,21,*range(23,T)]
    pflicht = list(range(2*n,2*n+4)) + [n+i for i in dichte] + innen
    frei = [i for i in range(3,n) if i not in (9,10)]
    frei += [n+i for i in range(n) if i not in fest and i!=16]
    assert len(frei) == len(set(frei)) == len(pflicht) == len(set(pflicht)) == 2*n-16
    poly = kw.wirkung(n,c,tau,2049,K)
    wert,g,H,L,it,e,eta,q = _nachweis(kw,poly,y,pflicht,frei,R)
    assert y[:3] == [0,1,2+Q(32,2**21)] and y[2*n:] == p
    assert all(y[n+i] == w for i,w in fest.items())
    assert y[n+16] == Q(a["x"]) and y[9:11] == y0[9:11]
    assert all(y[i]==z for i,z in zip(Z,zeiten))
    assert min(y[j]-y[i] for i,j in c) > 2*R
    innenrand = min(min(y[n+i],1-y[n+i]) for i in range(n) if i not in Z)
    assert innenrand > R
    F,J = kw.direkt(n,y,tau,2049,K,c,wert,g)
    assert g[2*n:] == [0]*4
    D = y[18] - (y[17]+y[20])/2
    mittel = sum((A17[j]+v)*y[n+j]/2 for j,v in A20.items())
    assert D > 0 and abs(mittel) <= bound
    assert g[20]-g[17] == EPS*y[n+18]*D - mittel*xdiff - dp
    # Gegenprobe über das ursprüngliche Feld. Die beiden engen Existenzboxen
    # legen keine globale Eindeutigkeit fest. J_T ist ein berechnetes Ausgangssignal.
    alt = kw.wirkung(n,c,tau0,2049,K)
    v0,g0,H0,L0,it0,e0,eta0,q0 = _nachweis(kw,alt,y0,pflicht,frei,kw.R)
    assert it0 == 0 and kw.R == Q(1,10**64)
    assert min(y0[j]-y0[i] for i,j in c) > 2*kw.R
    assert min(min(y0[n+i],1-y0[n+i]) for i in range(n) if i not in Z) > kw.R
    _,J0 = kw.direkt(n,y0,tau0,2049,K,c,v0,g0)
    # Das S1-Zentrum ist auf 72 Nachkommastellen gerundet. Für die alte
    # Lösung erzwingt der Fixpunkt die vier exakten Quellengleichungen.
    assert max(map(abs,g0[2*n:])) <= Q(1,10**72)
    fehler_alt = kw.R*sum(abs(H0[T][j]) for j in frei) + kw.R*kw.R*L0[T]/2
    fehler = R*sum(abs(H[T][j]) for j in frei) + R*R*L[T]/2
    delta_J = J[T]-J0[T]
    s = fehler+fehler_alt
    assert s < Q("1.26e-49")
    assert e<Q("5e-84") and eta<Q("2.08e-77") and q<Q("7.82e-28")
    assert it==3
    a1,a2 = {25:("1.842e-12","3.366e-12"),26:("-3.467e-12","-1.899e-12")}[n]
    assert Q(a1)<delta_J-s<=delta_J+s<Q(a2)
    return dict(n=n, d_millionstel=int(10**6*d), schritte=it,
                e=e, eta=eta, q=q, R=R, e_orig=e0, eta_orig=eta0, q_orig=q0,
                fruehere_uhr_rest_min=rmin,
                delta_JT_unten=delta_J-s, delta_JT_oben=delta_J+s, JT_fehler=s,
                neue_Sollwerte=[str(tau[1]),str(tau[2])],
                verschiebung_max=max(abs(y[i]-y0[i]) for i in frei)+R+kw.R,
                zentrum_sha256=sha256('|'.join(map(str,y)).encode()).hexdigest())


def run():
    kw = _modul()
    m,tab = _quelle("Modell.json",kw.MODELL)
    rows = _quelle("Zeugen.json", kw.ZEUGEN)
    plan = _quelle("Plan.json","5d259cd608c68d79b14d5885bd47f7aa273998d1c07c4421a6daba694f74fdf8")
    vorgaben = plan["pruefe_16"] + plan["pruefe_19"]
    assert (plan["g"],plan["k"],plan["W"],plan["K"],plan["d_Nenner"]) == ("H",32,2049,K,10**6)
    assert len(rows)==22 and {(v["n"],Q(v["d"])) for v in rows} == {
        (n,Q(d,10**6)) for n in [25,26] for d in vorgaben}
    tau = list(map(Q,tab["H"]["32"]))
    assert tau[1] == tau[2] == Q(39,8)
    c = {n:kw.kopplungen(n,m[str(n)]["E"]) for n in [25,26]}
    results = [_fall(kw,c[a["n"]],tau,a) for a in rows]
    summary = {}
    for n in (25,26):
        data = [x for x in results if x["n"]==n]
        assert len(data) == 11
        summary[str(n)] = dict(impulsregel_lokal_existenz=len(data),
            fruehere_uhr_ausgeschlossen=len(data),
            e_max=_auf(max(a["e"] for a in data)),
            eta_max=_auf(max(a["eta"] for a in data)),
            q_max=_auf(max(a["q"] for a in data)),
            rest_scharf_strikt_groesser=_ab(min(a["fruehere_uhr_rest_min"] for a in data)),
            delta_JT_unten=_ab(min(a["delta_JT_unten"] for a in data)),
            delta_JT_oben=_auf(max(a["delta_JT_oben"] for a in data)))
    zeilen = []
    for r in results:
        zeilen.append({k:(_ab(v) if k in ("fruehere_uhr_rest_min","delta_JT_unten") else _auf(v))
                       if isinstance(v,Q) else v for k,v in r.items()})
    return dict(veraenderte_praeparation="tau20-tau17 = -2*(p20-p17)/K",
                K=K, radius="1e-45", radius_original="1e-64", je_N=summary, faelle=zeilen)


def _rund(a, oben):
    """Dezimalangabe mit 15 signifikanten Stellen, gerichtet gerundet."""
    if a==0:
        return "0"
    if a<0:
        return "-" + _rund(-a, not oben)
    e = len(str(a.numerator))-len(str(a.denominator))
    if a<Q(10)**e:
        e -= 1
    f = a*Q(10)**(14-e)
    m = -((-f)//1) if oben else f//1
    if m==10**15:
        m //= 10
        e += 1
    z = str(m)
    out = z[0]+"."+z[1:]+"e"+str(e)
    assert (Q(out)>=a if oben else Q(out)<=a)
    return out


def _ab(a):
    return _rund(a, False)


def _auf(a):
    return _rund(a, True)


if __name__ == '__main__':
    print(json.dumps(run(), indent=2, sort_keys=True, ensure_ascii=False))
