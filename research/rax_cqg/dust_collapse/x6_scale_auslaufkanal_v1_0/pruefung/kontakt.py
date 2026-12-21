# SPDX-License-Identifier: Apache-2.0
"""Rationale Kontaktprüfung bei voller Freigabe und auf den freien Seiten.

Die Reihenfolge ist (z,Q,B) vor und (z,U,V) nach der Transformation.
Lokale Zustände und Ableitungen, keine numerische Zeitintegration.
Jet aus #587 speichert Wert, Zeitableitung, Variation und Mischableitung.
"""
from fractions import Fraction as F
from mechanik import Jet, shape, phi, grad, tj

M = (F(1, 16), F(1, 16), F(4))
MASSE = (F(1),) + M + M
N = len(MASSE)


def dot(x, y):
    return sum(a*b for a, b in zip(x, y, strict=True))


def profil(z):
    u, gu = shape(2*z)
    d = 1+u*u
    return (1-u*u)/d, 2*u/d, 4*gu/d  # cos, sin, dθ/dz


def drehung(a, b, x, y):
    return ([a*i+b*j for i, j in zip(x, y, strict=True)]
            + [a*j-b*i for i, j in zip(x, y, strict=True)])


def vorwaerts(q):
    a, b, _ = profil(q[0])
    return [q[0]] + drehung(a, b, q[1:4], q[4:])


def lift(q, p, korrektur=True):
    """Zielimpulse aus der Gleichheit der kanonischen Einsformen."""
    a, b, k = profil(q[0])
    pz = p[0]
    if korrektur:
        pz += k*(dot(p[4:], q[1:4])-dot(p[1:4], q[4:]))
    return [pz] + drehung(a, b, p[1:4], p[4:])


def potential(x):
    return phi(x[0]) + 2*x[1]**2


def lag(q, v, fehler=None):
    """Physische Wirkung, vor Einsatz der Bewegungsgleichungen."""
    a, b, k = profil(q[0])
    U, V = q[1:4], q[4:]
    omega = k*v[0] if fehler != "ohne_Omega" else 0
    T = v[0]**2/2
    for i, m in enumerate(M):
        T += m/2*((v[1+i]-omega*V[i])**2+(v[4+i]+omega*U[i])**2)
    w = U+V if fehler == "starres_Potential" else drehung(a, -b, U, V)
    return T - potential(w[:3]) - potential(w[3:])


def variation(q, i, impuls, fehler=None):
    pos = [Jet(x.v, x.t, int(not impuls and j == i)) for j, x in enumerate(q)]
    vel = [Jet(x.t, x.tp, int(impuls and j == i)) for j, x in enumerate(q)]
    return lag(pos, vel, fehler)


def mechanik(x, fehler=None):
    """Freie Zeilen und Test der Transformation auch abseits der Lösungen."""
    q = vorwaerts(x)
    p = [m*w.t for m, w in zip(MASSE, x, strict=True)]
    P = [w.v for w in lift(x, p)]
    E = dot(p, [w.t for w in x])/2 + potential(x[1:4]).v + potential(x[4:]).v
    rest = [m*w.tp for m, w in zip(MASSE, x, strict=True)]
    for i in (1, 4):
        rest[i] += grad(x[i].v)
        rest[i+1] += 4*x[i+1].v
    ziel = [w.v for w in lift(x, rest)]
    mom = [variation(q, i, True, fehler) for i in range(N)]
    for i in range(N):
        el = mom[i].tp - variation(q, i, False, fehler).p
        if el != ziel[i]:
            raise AssertionError(("EL", i, el, ziel[i]))
    assert [w.p for w in mom] == P
    assert dot(P, [w.t for w in q]) - mom[0].v == E
    if x[0].v <= 0 or x[0].v >= F(1, 2):
        aussen = x if x[0].v <= 0 else [x[0]]+x[4:]+[-w for w in x[1:4]]
        assert [(w.v, w.t, w.tp) for w in q] == [(w.v, w.t, w.tp) for w in aussen]
        assert P == [m*w.t for m, w in zip(MASSE, aussen, strict=True)]
    return any(rest), P[0] != p[0]


def symplektisch(x, korrektur=True):
    """Voller 14×14-Jacobi. z und p_z sind unabhängige Variablen."""
    phase = [w.v for w in x] + [m*w.t for m, w in zip(MASSE, x, strict=True)]
    P = [v.v for v in lift(x, [Jet(v) for v in phase[N:]], korrektur)]
    spalten = []
    for i in range(2*N):
        r = [Jet(v, 0, int(i == j)) for j, v in enumerate(phase)]
        q = vorwaerts(r[:N])
        p = lift(r[:N], r[N:], korrektur)
        spalten.append([v.p for v in q+p])
    # Wegen Schiefsymmetrie genügt die strikte obere Dreiecksmatrix.
    for i, h in enumerate(spalten):
        for j in range(i+1, 2*N):
            w = spalten[j]
            paarung = dot(h[:N], w[N:])-dot(h[N:], w[:N])
            if paarung != int(j == N+i):
                raise AssertionError(("Symplektizitaet", i, j, paarung))
        assert dot(P, h[:N]) == (phase[N+i] if i < N else 0)
    return N*(2*N-1)


def probe(z, art):
    """Zwei neutrale Zuläufe, ein bewegter Testträger, ein Test mit Restkräften."""
    s = (5 if art == 0 else 9) + F(1, 8) + z
    # (erste Lage, Federlage, Zeiger, dann die drei Geschwindigkeiten)
    a = (F(-5, 8), F(2, 13), -s, F(-1, 7), F(3, 8), F(-15, 16))
    b = (0, 0, F(33, 8)+z, 0, 0, 1)
    if art == 1:
        a = (F(1, 5), F(-1, 7), s, F(2, 9), F(-1, 11), F(17, 16))
        b = (0, 0, F(33, 8)+z, 0, 0, 1)
    if art >= 2:
        b = (F(3, 5), F(-1, 7), s, F(2, 9), F(-1, 11), F(17, 16))

    def block(d):
        y, f, r, vy, vf, vr = d
        return [tj(y, vy, -16*grad(y)), tj(f, vf, -64*f), tj(r, vr)]

    x = [tj(z, 1 if art < 2 else F(-2, 3))] + block(a) + block(b)
    if art == 3:
        x = [tj(w.v, w.t, w.tp + F(i+1, 17)) for i, w in enumerate(x)]
    return x


def run():
    if not __debug__:
        raise RuntimeError("Prüfung ohne Python-Optimierung starten.")
    # Einschliesslich der einseitigen Ableitungen des Polynoms bis Ordnung 3.
    for z, soll in [(0, (1, 0, 0)), (F(1, 2), (0, 1, 0))]:
        for w, v in zip(profil(tj(z, 1)), soll, strict=True):
            assert (w.v, w.t, w.p, w.tp) == (v, 0, 0, 0)

    gesamt = frei = inner = rand = aussen = pz = paare = 0
    for z in [F(i, 16) for i in range(-1, 10)]:
        for art in range(4):
            x = probe(z, art)
            rest, verschoben = mechanik(x)
            assert rest == (art == 3)
            paare += symplektisch(x)
            gesamt += 1
            frei += int(not rest)
            inner += int(0 < z < F(1, 2))
            rand += int(z in (0, F(1, 2)))
            aussen += int(z < 0 or z > F(1, 2))
            pz += int(verschoben)

    negativ = []
    x = probe(F(3, 16), 2)
    for name, erwartet, test in [
        ("ohne_Omega", "EL", lambda: mechanik(x, "ohne_Omega")),
        ("starres_Potential", "EL", lambda: mechanik(x, "starres_Potential")),
        ("ohne_Pz_Korrektur", "Symplektizitaet", lambda: symplektisch(x, False)),
    ]:
        try:
            test()
        except AssertionError as e:
            if not e.args or e.args[0][0] != erwartet:
                raise
            negativ.append(dict(Fehler=name, erkannt_durch=erwartet))
        else:
            raise AssertionError(name)
    return dict(Zustaende=gesamt, freie_Zustaende=frei, mit_Restkraeften=gesamt-frei,
                innen=inner, Naht=rand, aussen=aussen, EL_Zeilen=N*gesamt,
                kanonische_Impulse=N*gesamt, Pz_ungleich_zPunkt=pz,
                Energien=gesamt, symplektische_Matrizen=gesamt,
                symplektische_Paarungen=paare, Einsform_Spalten=2*N*gesamt,
                Negativkontrollen=negativ)
