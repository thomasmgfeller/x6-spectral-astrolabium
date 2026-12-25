# SPDX-License-Identifier: Apache-2.0
"""I1.37: Was kann Ereignis 19 aus w16 ablesen, wenn auch a unbekannt ist?"""
from fractions import Fraction as Q
from pathlib import Path
import sys
if not __debug__:
    raise SystemExit('Ohne -O starten.')
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from a36.test import box


def bounds(p, F, r, q, param):
    """Ableitung nach einer normierten Koordinate des Parameterwürfels."""
    k, = [ix[0] for ix in p if ix and ix[0] >= 0]
    assert p[(k,)] == 1 and all(len(ix)<=1 for ix in p)
    assert all(len(ix)<=2 for row in F for ix in row)
    slope = p.get((param,),Q())
    part = [sum(abs(a)*ix.count(param)*(r[ix[-1]] if ix[-1]>=0 else 1)
                for ix, a in row.items() if param in ix) for row in F]
    norm = max(u/v for u,v in zip(part,r,strict=True))/(1-q)
    err = part[k]+q*r[k]*norm
    return slope-err, slope+err


def test(s):
    w,F,r,q = box(s)
    xa,xd,ya,yd = [bounds(w[i], F, r, q, j) for i in (16,19) for j in (-2,-3)]
    assert all(v[0] > 0 for v in (xa,xd,ya,yd))
    low = xa[0]*yd[0]/xd[1]-ya[1]
    high = xa[1]*yd[1]/xd[0]-ya[0]
    # x(alpha, ±1/20) liegt auf je einer Seite von x(0,0).
    assert 20*xa[1] < xd[0]
    # Gleitkommazahlen spielen auch für den Bitvergleich keine Rolle.
    left, right = ('1.5160e-10','1.5163e-10') if s < 0 else ('1.5249e-10','1.5251e-10')
    assert Q(left) < low <= high < Q(right)
    eps = Q('1e-11')
    assert 15*eps < low and high < 16*eps
    print('N'+str(25 if s<0 else 26),'| rank 2 | fixed w16 | -dy/dalpha in',
          left, right, '| eps=1e-11 | 16 symbols, 4 bits')


if __name__ == '__main__':
    for sign in (-1,1):
        test(sign)
