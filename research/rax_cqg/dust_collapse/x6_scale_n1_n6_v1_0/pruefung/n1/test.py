# SPDX-License-Identifier: Apache-2.0
"""N1. Recompute the stationarity boxes, then vary a local test action."""
from pathlib import Path
import sys
from fractions import Fraction as Q

if not __debug__:
    raise SystemExit("Optimierung ausschalten")
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ref"))
from a36.test import box, point, Poly, sym, sub


def derivative(p, j):
    return Poly({k[:k.index(j)]+k[k.index(j)+1:]: k.count(j)*v
                 for k,v in p.items() if j in k})


def verify_probe():
    # At fixed C a generic dust term and generic scalar pair (plus mass)
    # do not contain one another's field.
    w, q0, q1, p, ti, tj, fi, fj = map(sym, range(8))
    b,c,mu2,volume=16,-9,1,1
    matter_w = -(19+c*(tj-ti)*(tj-ti))*Q(1,2)
    scalar = -volume*(b*(fj-fi)*(fj-fi)+mu2*fj*fj)*Q(1,2)
    for v in (6,7):
        assert not derivative(matter_w,v)
        for u in (0,4,5):
            assert not derivative(derivative(scalar,v),u)
    # Independent unit interval. Positive mass. Read q1.
    count = 0
    for m in (Q(1,2),Q(1),Q(2)):
        for load in (Q(0),Q('1e-6'),-Q('1e-6')):
            bare = p*(q1-q0-w)-p*p*(1/(2*m))
            total = bare - load*q1
            path = {1:Q(0),2:w+load/m,3:load}
            assert all(not sub(derivative(total,j),path) for j in (2,3))
            assert sub(derivative(total,1),path)==Poly(-load)
            assert sub(derivative(total,0),path)==Poly(-load)
            assert sub(derivative(bare,2),path)==Poly(load)
            assert sub(bare,path)==Poly(load**2/(2*m))
            reduced = sub(bare,{3:m*(q1-q0-w)})
            assert reduced==m*Q(1,2)*(q1-q0-w)*(q1-q0-w)
            assert derivative(derivative(reduced,2),2)==Poly(m)
            assert derivative(derivative(reduced,0),2)==Poly(-m)
            count+=1
    print("S1 cross derivatives = 0 | extra probe |", count,
          "symbolic tests | additional weight response = -load")


def study(s):
    w,F,r,q = box(s)
    (a,b),(c,d) = [point(w,F,r,q,k)[0] for k in (-1,1)]
    assert 0 < a <= b < c <= d < 1
    small, large = Q('4e-7'), Q('5e-7')
    assert b+small < c-small and a+large > d-large
    # Even the best estimate of the endpoint gap can only differ by
    # the tiny enclosure uncertainty. Bounds below face outwards.
    print("gap x 10^14 in", (c-b)*10**14//1, -(-(d-a)*10**14//1),
          "| errors +/-4e-7 separated | +/-5e-7 overlap")
    assert (c-b) > Q('8.4e-7') and (d-a) < Q('8.6e-7')


if __name__ == "__main__":
    verify_probe()
    for sign in (-1,1):
        study(sign)
    print("PASS N1 | prepared classical readout only | P3 HOLD")
