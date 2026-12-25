# SPDX-License-Identifier: Apache-2.0
"""Reads only the early measurements from standard input."""
from decimal import Decimal as D, localcontext, ROUND_HALF_EVEN
import json
import sys


def forecast(rows):
    with localcontext() as ctx:
        ctx.prec = 80
        out = []
        for key,x,y,z in rows:
            r,s,u = (D(i).scaleb(-9) for i in (x,y,z))
            a = 64*(2*s-r-u)
            m_d = a*s*s
            m_y = D(32)/9*(r*r.sqrt()-u*u.sqrt())**2
            assert min(m_d,m_y) >= 0
            for t in (1,4,8):
                k = 8*t
                line = r + 4*t*(u-r)
                parabola = r + k*(s-r) - k*(k-1)*a/128
                estimates = [(line,D(0)),(parabola,a)]
                for m in (m_d,m_y):
                    ordinate = r*r.sqrt() - 3*t*(2*m).sqrt()/2
                    assert ordinate > 0
                    radius = ordinate**(D(2)/3)
                    estimates.append((radius,m/radius**2))
                out.append([key,t]+[int(q.scaleb(n).to_integral_value(rounding=ROUND_HALF_EVEN))
                                     for pair in estimates for q,n in zip(pair,(9,12))])
        return (json.dumps(out,separators=(',',':'))+'\n').encode('ascii')


if __name__ == '__main__':
    sys.stdout.buffer.write(forecast(json.load(sys.stdin)))
