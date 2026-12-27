# SPDX-License-Identifier: Apache-2.0
"""N108. Independent evaluation via two polynomial volume integrals."""
from fractions import Fraction as Q
from hashlib import sha256

S = "1db5b72e746f7304f04890faea39213346585009"


def volume(f, length):
    # The spatial section has radius eta in the first half and L-eta in the second.
    # All volumes in units of pi, n divided out.
    def half(x, y, radius_cubed):
        total = Q(0)
        for i, a in enumerate(f):
            for j, b in enumerate(radius_cubed):
                k = i+j+1
                total += a*b*(y**k-x**k)/k
        return Q(4, 3)*total
    L = Q(length)
    left = half(0, L/2, [0, 0, 0, 1])
    right = half(L/2, L, [L**3, -3*L**2, 3*L, -1])
    return (left+right)/(L**4/24)


def deceleration(f):
    # a(T)=1+v*T+g*T^2/2+..., dT/deta=a, hence T=eta+v*eta^2/2+...
    # In F(eta)=a(T(eta))^4 the quadratic term is 6*v^2+2*(g+v^2).
    v = f[1]/4
    g = (f[2]-6*v*v)/2 - v*v
    return -g/(v*v)


for i in range(32):
    u = [sha256(f"{S}/{i}/{j}".encode("ascii")).digest()[0] for j in range(1,5)]
    coef = [Q(1), Q(1+u[0],256), Q(u[1],512), Q(u[2],4096), Q(1+u[3],65536)]
    for degree in [3,4]:
        f = coef[:degree+1]
        print(i, degree, *(volume(f, L) for L in range(1,7)), deceleration(f))
