"""N70. Ausschliesslich rationale Hintergrund-Kontrollen, ohne Beobachtungsdaten."""
from fractions import Fraction as F
from itertools import combinations


def check(ok):
    if not ok:
        raise ArithmeticError("Identität verletzt")


def e2(omega, z):
    b = 1/(F(1)+z)
    return omega/b**3 + (1-omega)/b**2


def radial(omega, z1, z2, prefactor):
    # Quadrate von c/(H*r_d). Der unbekannte positive Vorfaktor
    # c^2/(H0*r_d)^2 ist an beiden Rotverschiebungen derselbe.
    d1 = prefactor/e2(omega, z1)
    d2 = prefactor/e2(omega, z2)
    return d1/d2*((1+z1)/(1+z2))**2


def background(radius):
    mass, h02 = F(1), F(1, 32000)
    omega = 2*mass/(radius**3*h02)
    volume_shape = F(2,3)-omega/6
    return omega, volume_shape


def main():
    half, one = F(1,2), F(1)
    reference = [(40, one, half, F(4,3)),
                 (50, F(64,125), F(218,375), F(189,157))]
    values = []
    for r, om, shape, goal in reference:
        omega, d = background(r)
        q = radial(omega, half, one, one)
        check((omega,d,q) == (om,shape,goal))
        values.append(q)
        print(f"R={r}, Omega={omega}, Volumenform={d}, Q={q}")
    gap = values[0]-values[1]
    midpoint = sum(values)/2
    check(gap==F(61,471))
    check(all(abs(q-midpoint)==F(61,942) for q in values))
    print(f"Abstand={gap}, gemeinsamer Mittelpunkt={midpoint}, "
          f"kleinster maximaler Absolutfehler des Paars={gap/2}")
    # b1'=b1 und b2'=2b2-1. Die heutigen Werte b und b' stimmen überein.
    z1, z2 = F(1,4), F(1,2)
    b1, b2 = 1/(1+z1), 1/(1+z2)
    for slope, goal in [(1, F(25,36)), (2, F(25,81))]:
        def e(b):
            return (slope*b+1-slope)/b
        check(e(one)==1)
        q = (e(b2)/e(b1) * (1+z1)/(1+z2))**2
        check(q==goal)
        print(f"Gabel-Hintergrund {slope}: Q={q} bei z=1/4,1/2")
    n = 0
    for z1,z2 in combinations([F(0),F(1,5),half,one,F(3,2)], 2):
        limit = (1+z2)/(1+z1)
        for prefactor in [one,F(389,53),F(1,100000)]:
            prev = limit
            for r in [40,41,50,87,100,1000,1000000]:
                omega, d = background(r)
                q = radial(omega,z1,z2,prefactor)
                check(one < q <= limit)
                check(q<=prev if r==40 else q<prev)
                check(q==(1+omega*z2)/(1+omega*z1))
                check((q-1)/(z2-q*z1)==4-6*d==omega)
                check((q-one)==omega*(z2-z1)/(1+omega*z1))
                prev = q
                n += 1
    print(f"{n} rationale Prüfungen von Intervall, Skalenfreiheit und Umkehrung.")
    print("PASS N70 | algebraische Kontrollen. Kein astronomischer Fit.")


if __name__ == "__main__":
    main()
