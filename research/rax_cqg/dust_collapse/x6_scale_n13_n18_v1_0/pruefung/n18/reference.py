# SPDX-License-Identifier: Apache-2.0
"""Classical control. Run with early or late, then the path of seed.txt."""
from decimal import Decimal as D, localcontext, ROUND_HALF_EVEN
from pathlib import Path
from random import Random
import json
import sys


def make(seed, early):
    rng = Random(int(seed,16))
    band = 68_750_000_000
    cases = [150_000_000_000 + j*band + rng.randrange(band) for j in range(24)]
    cases.append(0)
    rng.shuffle(cases)
    rows = []
    with localcontext() as ctx:
        ctx.prec = 80
        for i,v in enumerate(cases,1):
            m = D(v).scaleb(-12)
            row = [f'S{i:02}'] if early else [f'S{i:02}',v]
            for t in ((0,D(1)/8,D(1)/4) if early else (1,4,8)):
                y = D(1000).sqrt() - 3*t*(2*m).sqrt()/2
                assert y > 0
                r = y**(D(2)/3)
                row.append(int(r.scaleb(9).to_integral_value(rounding=ROUND_HALF_EVEN)))
                if not early:
                    row.append(int((m/(r*r)).scaleb(12).to_integral_value(rounding=ROUND_HALF_EVEN)))
            rows.append(row)
    return (json.dumps(rows,separators=(',',':'))+'\n').encode('ascii')


if __name__ == '__main__':
    assert sys.argv[1] in ('early','late')
    sys.stdout.buffer.write(make(Path(sys.argv[2]).read_text().strip(),sys.argv[1]=='early'))
