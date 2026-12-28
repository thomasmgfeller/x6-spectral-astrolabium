# SPDX-License-Identifier: Apache-2.0
"""N181–183, N185–187. Exakte Eingangsklammer, danach numerische Geräteproben."""
from fractions import Fraction as Q
from math import cos, fsum, hypot, pi, sin

x = Q(1, 64)
t = Q(1, 4)
U = Q(45, 2)
V = Q(37, 2) - 12*x - x*x


def W(y):
    return Q(201, 2) + x*x + (64-2*x)*y + 8*y*y


def B(y):
    return 2*U + x*V - 9*y*W(y)


def weight(y):
    return Q(137, 2) + 2*((t-y)**2 - 9*(t-x)**2 + 16*t*t)


lo, hi = x, t
assert B(lo) > 0 > B(hi)
for _ in range(96):
    mid = (lo+hi)/2
    if B(mid) > 0:
        lo = mid
    else:
        hi = mid
assert B(lo) > 0 > B(hi)
assert 0 < weight(hi) < weight(lo) < Q(4096*137, 1062)
assert 4*(weight(lo)-weight(hi)) < Q(1, 10**27)
assert float(4*weight(lo)) == float(4*weight(hi))
J = float(4*weight(lo))
peak = 2*J*J
print(f"II (3,3) x=1/64 t=1/4  y={float(lo):.12f}  J={J:.10f}")
print(f"Maximaler Bezug bei D=2pi  {peak:.6f}  Impuls des Aktors  {2*pi*J:.6f}")


def advance(q, p, force, h):
    c, s = cos(h), sin(h)
    return force+(q-force)*c+p*s, p*c-(q-force)*s


def energy(q, p):
    return (q*q+p*p)/2


def check(a, b, scale):
    if abs(a-b) > 2e-10*scale:
        raise ArithmeticError((a, b, scale))


def integrated(f, D, n=2048):
    odd = fsum(f(i*D/n) for i in range(1, n, 2))
    even = fsum(f(i*D/n) for i in range(2, n, 2))
    return D*(f(0)+f(D)+4*odd+2*even)/(3*n)


print("D/(2pi)  Restamplitude  Restenergie  Anteil am Spitzenbedarf")
for ratio in (0.5, 0.99, 1.0, 1.01):
    D = 2*pi*ratio
    q, p = advance(0, 0, J, D)
    E = energy(q, p)
    # Kraft und Federimpuls getrennt. Gegenmasse mit umgekehrten Vorzeichen.
    spring = -integrated(lambda s: advance(0, 0, J, s)[0], D)
    work = integrated(lambda s: J*advance(0, 0, J, s)[1], D)
    check(p, J*D+spring, J)
    check(E, work, peak)
    check(E, peak*sin(D/2)**2, peak)
    check(energy(*advance(q, p, 0, 1.73)), E, peak)
    check(integrated(lambda s: advance(q, p, 0, s)[0], 2*pi), 0, J)
    print(f"{ratio:.2f}  {hypot(q,p):.8f}  {E:.6f}  {E/peak:.10f}")

# Zeit im Zusatzgerät. Erster Impuls bei s=L/c, kein Zugriff auf alte Uhren.
def read(s, length, speed, D=2*pi):
    u = s-length/speed
    if u <= 0:
        return 0., 0.
    return advance(*advance(0, 0, J, min(u, D)), 0, max(0., u-D))


for speed in (1, 2):
    arrival = 4/speed
    assert read(arrival-0.1, 4, speed) == read(arrival, 4, speed) == (0., 0.)
    check(read(arrival+pi, 4, speed)[0], 2*J, J)
    check(hypot(*read(arrival+7, 4, speed)), 0, J)
    print(f"L=4  c={speed}  Beginn={arrival:g}  q(3)={read(3,4,speed)[0]:.6f}")

print("Anzahl Halbperiodenpulse  E/(2J^2)  Nettobezug")
q = p = work = 0.
for n in range(1, 9):
    old_q = q
    q, p = advance(q, p, J, pi)
    work += J*(q-old_q)
    q, p = advance(q, p, 0, pi)
    check(q, -2*n*J, n*J)
    check(p, 0, n*J)
    check(work, energy(q, p), n*n*peak)
    check(work, n*n*peak, n*n*peak)
    if n in (1, 2, 4, 8):
        print(f"{n}  {work/peak:.0f}  {work:.6f}")
print("PASS")
