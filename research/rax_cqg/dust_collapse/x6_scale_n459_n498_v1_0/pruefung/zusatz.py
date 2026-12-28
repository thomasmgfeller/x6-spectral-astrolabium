# SPDX-License-Identifier: Apache-2.0
"""N478. Test the additional parent calculation against the full incidence kernel."""
import json
import sys
from pathlib import Path
from copy import copy
sys.path.insert(0,str(Path(__file__).resolve().parent))
from kern import A, B, L, Order, Q, q, r, ell, v

def run():
    base = Order()
    for _ in range(2):
        base.stem(6)
    base.check()
    pins = [i for group in base.pins for i in group[1:]]
    z = (r - 9*q + 32*ell - 16*v)*Q(1,8)
    rows = []
    for mask in range(1,63):
        chosen = [i for a,i in enumerate(pins) if (mask>>a)&1]
        n = len(chosen)
        if not (mask & 7 and mask & 56):
            continue
        for add in range(64):
            if add & mask:
                continue
            extra = [i for a,i in enumerate(pins) if (add>>a)&1]
            j = len(extra)
            c = 1 - 9*n + 8*j
            b = n*(9*(z-r)+16*(q-ell))
            f = A+n*(-9*(z-r)**2+16*(z-q)**2-16*(z-ell)**2)+j*B(z)
            if c > 0:
                assert c>1 and (f-b**2*Q(1,c)).b < 0
            # Algebraic identities also outside admissible weights.
            for h,k in [(0,1),(1,2),(1,3)]:
                g = copy(base)
                for key,value in vars(base).items():
                    if isinstance(value,list):
                        setattr(g,key,value.copy())
                d,u = Q(h,10), Q(k,10)
                X = g.add('X',z+d,chosen)
                Y = g.add('Y',z+u,[X]+extra)
                m = f+d*d+c*u*u-2*(b+d)*u
                mx = A+n*B(z+d)
                for diff in (L*g.w[Y]-m, L*g.w[X]-mx,
                             g.R[Y]+m*(c*u-b-d),
                             g.R[X]+8*n*mx*d-m*(u-d)):
                    assert diff.zero() and diff.mag()<10**36
            rows.append([mask,add,n,j,c,(f-b*b*Q(1,c)).dec(7) if c>0 else None])
    return rows

if __name__ == '__main__':
    print(json.dumps(run(),separators=(',',':')))
