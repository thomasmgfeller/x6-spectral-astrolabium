# SPDX-License-Identifier: Apache-2.0
"""N499–508. Rational check of the two-branch chain and end Hessian."""
from fractions import Fraction as Q

if not __debug__:
    raise SystemExit("Run without -O")
C = (1, -9, 16, -8)
A, L = Q(137, 2), Q(280576, 531)
r, q = Q("1.8"), Q("1.7")
x, y, z, u, v = map(Q, ("2.70", "2.71", "2.73", "2.81", "2.82"))

# For N506 all old times below x. The two initial columns are monotone
# in each ell or k time separately, so common extreme endpoints suffice.
for a in (-1, 1):
    ell = Q("1.65467793842674027029298210556638") + a*Q("4e-23")
    for b in (-1, 1):
        k = Q("1.13025358156932349256429537023698") + b*Q("1e-23")
        m0 = A + 2*((x-r)**2 - 9*(x-q)**2 + 32*(x-ell)**2 - 16*(x-k)**2)
        m1 = A + (y-x)**2 + 2*(-9*(y-r)**2 + 16*(y-q)**2 - 16*(y-ell)**2)
        assert 43 < m0 < 44 and 50 < m1 < 51


def mass(t, *layers):
    return A + sum(c*(t-s)**2 for c, row in zip(C, layers, strict=True) for s in row)


def m3(t):
    return mass(t, [z], [y], [x], [r, r])


def m4(t, w):
    return mass(w, [t], [z], [y], [x])


assert mass(z, [y], [x], [r, r], [q, q]) == Q('79.1947')
assert m3(u) == Q('52.2884') and m4(u, v) == Q('68.5056')
assert m4(u, v+1) == m4(u, v+2) == m4(u, v)
assert (m3(u+1)-m3(u-1))/4 == Q('-15.22')


def action(t, w):
    return 32 - 1024*(m3(t)**2 + m4(t,w)**2)/L**2


# Central differences of these quartics have only an O(h^2) error
# term, removed exactly by rational extrapolation at two step sizes.
def central(h):
    return ((action(u+h, v)-action(u-h, v))/(2*h),
            (action(u+h, v+h)-action(u+h, v-h)
             -action(u-h, v+h)+action(u-h, v-h))/(4*h*h))


d, mixed = [(4*p-b)/3 for p, b in zip(central(Q(1, 1000)), central(Q(1, 500)), strict=True)]
assert d*L**2/4096 == Q("796.514504")
assert mixed == 4096*m4(u, v)/L**2
print("PASS N506, N508 | R3=796.514504 | flat end | negative Hessian minor")
