# SPDX-License-Identifier: Apache-2.0
from fractions import Fraction as F


def prognose(links, mitte, rechts, s, delta):
    assert s > 0 and delta >= 0
    q = 4*(1-(links-2*mitte+rechts)/s**2)
    radius = 4*(F(41,105)*s + 4*delta/s**2)
    lo, hi = q-radius, q+radius
    return lo, hi, (1 if lo > 0 else -1 if hi < 0 else 0)
