#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Independent exact checks for the squared second birth profile."""
from fractions import Fraction as Q
from math import factorial


def require(ok, case):
    if not ok:
        raise ValueError(case)


def g(v, n=0):
    return sum(c * factorial(j)//factorial(j-n)*v**(j-n)
               for j, c in enumerate([0, 0, 0, 0, 35, -84, 70, -20]) if j >= n)


def check(v):
    k, kp, kpp, kppp = (g(v, n) for n in range(4))
    z, zp, zpp, zppp = k*k, 2*k*kp, 2*(kp*kp+k*kpp), 2*k*kppp+6*kp*kpp
    chi, cp = z+zpp/256, zp+zppp/256
    q, qp = 2*chi-z, 2*cp-zp
    coeffs = (735, 588, 1148, 339, 403, 94, 18, 3)
    require(qp == Q(35, 8)*v**5*(1-v)*sum(c*v**i*(1-v)**(7-i)
                                           for i, c in enumerate(coeffs)), "q'")
    R = Q(11, 5)
    u = R**2/4 * (q*q+(1-q)**2+z*z+(1-z)**2+zp**2/64)
    up = R**2/4 * (2*(2*q-1)*qp+2*(2*z-1)*zp+zp*zpp/32)
    require(up == R**2*(2*q-1)*cp, "energy derivative")
    require(0 <= u <= R**2/2, "potential reserve")
    require(zpp/64 == 4*(chi-z), "vector acceleration")
    if v in (0, 1):
        require((k, z, chi, q, chi*q) == (v,)*5, "joins")
        require(not any([zp, zpp, zppp, qp, cp, up]), "join derivatives")
    else:
        require(0 < chi*q < 1 and cp > 0 and qp > 0, "interior")
    # ξ=k C,  x=(1-L)(a+kξ)+L(c-e)
    a, C, e = Q(-1, 7), Q(3, 17), Q(0)
    xi, c = k*C, z*C
    for L in [k, 1-k, Q(1, 2)]:
        x, b = (1-L)*(a+k*xi)+L*(c-e), L*a+(1-L)*e
        require(x-c == (1-L)*a, "replica")
        t = x-(1-L)*k*xi-L*c
        det = L*L+(1-L)**2
        require(det >= Q(1, 2), "determinant")
        require(((1-L)*t+L*b)/det == a, "inverse a")
        require((-L*t+(1-L)*b)/det == e, "inverse e")


if __name__ == "__main__":
    for i in range(57):
        check(Q(i, 56))
    print("57 exact profile values and 171 coordinate checks PASS")
