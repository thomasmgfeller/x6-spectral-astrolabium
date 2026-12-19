#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Zwei unabhängig wählbare Lastprofile mit passivem Speicher.

Die Gleichungen in Speicher.md sind dimensionslos. Die Kontrolle verwendet
ausschliesslich rationale Polynomrechnung in r=1-exp(-tau).
"""
from fractions import Fraction as Q
import json


def check(value, message):
    if not value:
        raise ValueError(message)


def trim(p):
    p = list(map(Q, p))
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    return tuple(p) or (Q(0),)


def add(*ps):
    return trim(sum(p[i] for p in ps if i < len(p)) for i in range(max(map(len, ps))))


def mul(*ps):
    a = (Q(1),)
    for p in ps:
        if isinstance(p, (Q, int)):
            p = (Q(p),)
        q = [Q(0)] * (len(a) + len(p) - 1)
        for i, x in enumerate(a):
            for j, y in enumerate(p):
                q[i+j] += x*y
        a = trim(q)
    return a


def dr(p):
    return trim(i*p[i] for i in range(1, len(p)))


def dt(p):
    return mul((1, -1), dr(p))


def integral(p):
    return sum(Q(x, i+1) for i, x in enumerate(p))


def zero(p):
    return trim(p) == (Q(0),)


def run_case(a, b):
    """a ist die ausgeführte Amplitude, b die andere mögliche Amplitude."""
    check(0 < a < 1 and 0 < b < 1 and a != b, "Amplituden")
    r = (Q(0), Q(1))
    w = mul(a, r)
    s = mul(-a, r, r, r)
    v = mul(-1, w)
    u = add(v, s)
    speed, acc = dt(s), dt(dt(s))
    check(all(p[0] == 0 for p in (w, s, v, speed, u)), "Gleiche Nullpräparation")
    check(sum(s) == sum(v) == -a and sum(speed) == 0 and sum(u) == -2*a, "Endzustand")
    check(all(x <= 0 for x in u) and sum(u) > -2, "Zulässiger Bereich")
    g = lambda c: add(mul(1/(c*c), v, v, v), mul(-1, s))
    ga, gb = g(a), g(b)
    P = mul(ga, gb)
    Pv = add(mul(3/(a*a), v, v, gb), mul(3/(b*b), v, v, ga))
    Ps = mul(-1, add(ga, gb))
    check(zero(ga) and zero(P), "Verschwindender Zusatz am alten Anschluss")
    check(zero(add(w, v, mul(P, Pv))), "Neue Uhr")
    # Ableitung nach s bei festem u, also d(v)/d(s)=-1.
    U_s = add(s, mul(-1, v), mul(P, add(Ps, mul(-1, Pv))))
    check(zero(add(mul(Q(1, 6), acc), mul(Q(5, 6), speed), U_s)), "Speicherdynamik")
    energy = add(mul(Q(1, 12), speed, speed), mul(Q(1, 2), v, v),
                 mul(Q(1, 2), s, s), mul(Q(1, 2), P, P))
    # Pro r statt pro tau wird der Verlust (5/6)(1-r)(ds/dr)^2.
    loss = mul(Q(5, 6), (1, -1), dr(s), dr(s))
    work = mul(-1, w, dr(u))
    full_work = mul(u, dr(w))
    check(zero(add(dr(energy), loss, mul(-1, work))), "Leistungsbilanz")
    check(zero(add(dr(add(energy, mul(w, u))), loss, mul(-1, full_work))),
          "Bilanz samt Wechselwirkung")
    check((integral(work), integral(loss), sum(energy), integral(full_work)) ==
          (5*a*a/4, a*a/4, a*a, -3*a*a/4), "Arbeitsintegrale")
    h = a*(1-a*a/(b*b))
    p, q = sum(Pv), sum(Ps)
    check((p, q) == (3*h, -h), "Gradient im Endzustand")
    # Lineare Antwort bei vollständiger statischer Relaxation.
    aa, ab, bb = 1+p*p, p*q, 1+q*q
    det = aa*bb - ab*ab
    check(det == 1+10*h*h and det > 0, "Positivität")
    dv, ds = (ab-bb)/det, (ab-aa)/det
    response = -p*dv - q*ds
    check(response == 2*h/det and response != 0, "Anschlussantwort")
    return {"amplitude": str(a), "u_ende": str(sum(u)), "s_ende": str(sum(s)),
            "arbeit": str(integral(work)), "verlust": str(integral(loss)),
            "energie": str(sum(energy)), "arbeit_mit_lastterm": str(integral(full_work)),
            "ableitung_bei_festem_s": str(p/(1+p*p)),
            "ableitung_nach_relaxation": str(response)}


def run():
    a, b = Q(1, 64), Q(1, 32)
    return {"status": "OK", "profile": [run_case(a, b), run_case(b, a)]}


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, ensure_ascii=False))
