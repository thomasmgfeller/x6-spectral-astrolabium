"""N12, classical reference only. No prediction files are read."""
from decimal import Decimal as D, localcontext, ROUND_HALF_EVEN
from fractions import Fraction as F
from hashlib import sha256
import json
from pathlib import Path
from random import Random

ROOT = Path(__file__).resolve().parent
Q = 10**9


def cases():
    seed = (ROOT / 'seed.txt').read_text().strip()
    assert len(seed) == 64
    rng = Random(int(seed, 16))
    m = [rng.randint(150_000_000_000, 1_800_000_000_000) for _ in range(12)]
    m.append(0)
    rng.shuffle(m)
    return [('C%02d' % i, D(v).scaleb(-12)) for i, v in enumerate(m, 1)]


def ticks(m, k):
    with localcontext() as ctx:
        ctx.prec = 80
        y = D(1000).sqrt() - D(3)*k*(2*m).sqrt()/16
        assert y > 0
        r = y**(D(2)/3)
        z = int((r*Q).to_integral_value(rounding=ROUND_HALF_EVEN))
    # Compare R^3 = 1000 + H - 2 sqrt(1000 H) to both half-tick cubes.
    h = F(9*k*k, 128) * F(m)
    assert 0 <= h < 1000
    lo = 1000 + h - F(2*z-1, 2*Q)**3
    hi = 1000 + h - F(2*z+1, 2*Q)**3
    assert lo > 0 and lo**2 > 4000*h
    assert hi < 0 or hi**2 < 4000*h
    return z


def rows(early):
    ans = []
    for key, m in cases():
        row = [key] if early else [key, format(m, '.12f')]
        row.extend(ticks(m, k) for k in ((0, 1, 2) if early else (4, 6, 8)))
        ans.append(row)
    return (json.dumps(ans, separators=(',', ':')) + '\n').encode('ascii')


def commitment():
    names = ['Referenzplan.md', 'seed.txt', 'generator.py', 'inputs.json']
    return ''.join(sha256((ROOT/n).read_bytes()).hexdigest()+'  '+n+'\n'
                   for n in names).encode('ascii')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run without -O')
    assert commitment() == (ROOT/'commitment.txt').read_bytes()
    assert rows(True) == (ROOT/'inputs.json').read_bytes()
    assert rows(False) == (ROOT/'targets.json').read_bytes()
    print('N12 reference PASS | commitment | 13 cases | 78 exact rounding checks')
