"""N69. Exakte Kontrollen zu Schichtordnungen, Lichtreichweite und Breite."""
from fractions import Fraction as F
from itertools import product, combinations
from math import comb


def check(ok):
    if not ok:
        raise ArithmeticError("Kontrolle fehlgeschlagen")


def width_bound(L, cap):
    # Zeit- und Raumgrössen sind in Einheiten der Testregion angegeben.
    dt = F(1, 4*L)
    dx = F(1, 2*L)
    sites = list(product(range(L), repeat=3))
    check(32*L**4 * dt * dx**3 == 1)
    for center, other in combinations(sites, 2):
        ds2 = sum(max(abs(i-j)*F(1, L) - dx, 0)**2
                  for i, j in zip(center, other))
        check(ds2 > dt**2)
    n = len(sites)
    p_upper = F(sum(comb(n, j) for j in range(cap+1)), 2**n)
    print(f"L={L}, Dichte={32*L**4}, Boxen={n}, Paare={comb(n,2)}, "
          f"Pr(Breite<={cap}) < {p_upper} (~{float(p_upper):.6g})")
    return p_upper


def conformal():
    # x=H0*(t-t0), b(0)=1. Adjazenz der zwei Linien bei
    # Delta x = 1 und Abstand 1/4 (in H0^(-1), c=1).
    # Bei x=0 ist b(y) <= 1+y <= 2 bis y=1.
    # Ab x=6 ist b(x)^3 >= (1+3x/2)^2 >= 100.
    separation = F(1, 4)
    check(F(1, 2) > separation)
    check((1+F(3, 2)*6)**2 > 1/separation**3)
    # Zwei isolierte Linien, je ein Ereignis bei x=0 bzw. x=1.
    # Als Ereignisse auf verschiedenen Linien wären sie vergleichbar.
    # Für Bewegung mit v<=3/4 reichen drei dyadische Intervalle
    # der Variable 1+x. Jedes liefert mind. 1/2 konforme Länge.
    v = F(3, 4)
    lower = sum(F(2**k, 2**(k+1)) for k in range(3))
    check((1-v)*lower > separation)
    print("Vollständige Nachbarvergleiche, Abstand 1/4, Zeitschritt 1: "
          "bei x=0 möglich, ab x=6 unmöglich.")
    print("Quervergleich ab x=0 bei Anfangsabstand 1/4 und v<=3/4: "
          "für jeden Empfang bei x>=7 erzwungen.")
    # Horizont-Gegenprobe. exp(1)>2 liefert offene Schranken.
    delta = F(1, 2)
    lower_in = (1-F(1, 2)**2)/2
    upper_out = F(1, 2)
    check(upper_out <= delta <= 2*lower_in)
    print("Gabel mit Horizont: L(0,1)>3/8 und L(1,unendlich)<1/2 "
          "erlauben Abstand 1/2.")
    # Exakte Monotoniekontrolle für beide N15-Hintergründe
    for omega in [F(1), F(64, 125)]:
        for b in map(F, [1, 2, 4, 5, 10, 100]):
            e2 = omega/b**3 + (1-omega)/b**2
            speed2 = b**2*e2
            check(1/b <= speed2 <= 1)
    print("N15: 12 exakte Kontrollwerte der Expansionsgleichung.")


if __name__ == "__main__":
    conformal()
    check(width_bound(4, 4) < F(4, 10**14))
    # Zusatzkontrolle für eine grössere Breite im selben Test.
    check(width_bound(6, 16) < F(1, 10**40))
    print("PASS N69 | synthetische Kontrollen, keine physikalische Eichung")
