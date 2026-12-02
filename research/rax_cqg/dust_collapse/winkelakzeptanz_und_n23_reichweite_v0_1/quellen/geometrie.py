"""Kontinuumspräparation und zurückgehaltene Referenzen für den markierten Rand."""
from math import pi, sqrt
from scipy.integrate import quad, solve_ivp

STERN = 5 * sqrt(5) / 6
DAUER = 1 / 16
START = STERN - DAUER
BREITE = 1 / 64
AUSSEN = 10
INNEN = AUSSEN - BREITE
MODELLE = ("Staub", "Winkel", "Volumengleich")


def integral(f, a, b):
    return quad(f, a, b, epsabs=2e-13, epsrel=2e-13)[0]


def welt(masse, modell):
    k = 1.5 * sqrt(2 * masse / 1000)
    c = 0.0 if modell == "Staub" else 0.2
    assert modell in MODELLE and START > 7 / 4
    def a(t):
        return (1 - k * t)**(2 / 3)
    def f(x):
        return 1 - c * (x / 10)**2
    def g(x):
        return f(x)**-2 if modell == "Volumengleich" else 1.0
    def radius(t, x):
        return a(t) * x * f(x)

    # Globale Ableitungsgrenzen auf dem gesamten Messrechteck durch Monotonie.
    assert 0 < 1 - 3 * c <= 1 and g(INNEN) >= 1
    assert 2 * k / (3 * (1 - k * STERN)) < 1 / 8
    assert 10 * (2 * k / 3) / (1 - k * STERN)**(1 / 3) < 1
    # Radiale Stammfunktion für g=(1−hx²)^(-2).
    from math import atanh
    def stamm(x):
        if modell != "Volumengleich":
            return x
        h = c / 100
        return x / (2 * f(x)) + atanh(sqrt(h) * x) / (2 * sqrt(h))
    G = stamm(AUSSEN) - stamm(INNEN)
    A = (1 - k * START)**(1 / 3)
    L = 2 * G
    radar = L * (A**2 - k*L*A/3 + (k*L)**2/27)
    assert 0 < radar < DAUER
    # Unabhängige Integration jedes Nullwegs direkt in Uhrzeit und Materialkoordinate.
    zeit = START
    for richtung, pos, ziel in ((-1, AUSSEN, INNEN), (1, INNEN, AUSSEN)):
        sol = solve_ivp(lambda x, t: [richtung * a(t[0]) * g(x)],
                        (pos, ziel), [zeit], rtol=2e-13, atol=1e-14)
        assert sol.success
        zeit = sol.y[0, -1]
    assert abs(zeit - START - radar) < 3e-13

    # Vierervolumen separiert: ∫a³ dT und ∫g χ² f² dχ.
    mitte = (STERN + START) / 2
    zeitfaktor = DAUER * ((1 - k*mitte)**2 + (k*DAUER)**2/12)
    def moment(p):
        # (b^(p+1)−a^(p+1))/(p+1) ohne Differenz fast gleicher Potenzen.
        return BREITE * sum(AUSSEN**(p-i)*INNEN**i for i in range(p+1)) / (p+1)
    raumfaktor = moment(2)
    if modell == "Winkel":
        raumfaktor += -2*c*moment(4)/100 + c*c*moment(6)/10000
    volumen = 4*pi * zeitfaktor * raumfaktor
    kontrolle = integral(lambda t: integral(lambda x: 4*pi*a(t)*g(x)*radius(t,x)**2,
                                            INNEN, AUSSEN), START, STERN)
    assert abs(kontrolle - volumen) < 1e-12
    flaeche = 4*pi*radius(STERN, AUSSEN)**2
    streifen = G * integral(a, START, STERN)
    return dict(Flaeche=flaeche, Radius=radius(STERN,AUSSEN), V4=volumen,
                Radar=radar, Radiales_Zweivolumen=streifen)
