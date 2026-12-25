# SPDX-License-Identifier: Apache-2.0
"""I1.36: unabhängiger numerischer Lösungsweg auf den gemeinsamen Rohgleichungen."""
from decimal import Decimal as D, localcontext
from fractions import Fraction as Q
from pathlib import Path
from itertools import product
import sys
if not __debug__:
    raise SystemExit("Ohne -O starten.")
ref = Path(__file__).resolve().parents[1] / 'ref'
(source,) = ref.rglob('lokal20/fest.py')
sys.path.insert(0, str(source.parent))
from fest import system, sym, schalte, S, Z
from lokal import quelle


def dec(v):
    return D(v.numerator) / v.denominator


def solve(jac, rhs):
    """Gausssche Elimination mit Spaltenmaximum als Zeilenpivot."""
    rows = [row + [v] for row, v in zip(jac, rhs, strict=True)]
    n = len(rows)
    for k in range(n):
        idx = max(range(k, n), key=lambda i: abs(rows[i][k]))
        rows[k], rows[idx] = rows[idx], rows[k]
        pivot = rows[k][k]
        assert pivot
        rows[k] = [x / pivot for x in rows[k]]
        for i in range(k+1, n):
            u = rows[i][k]
            if u:
                rows[i] = [x - u*y for x, y in zip(rows[i], rows[k], strict=True)]
    out = [D(0)] * n
    for i in reversed(range(n)):
        out[i] = rows[i][-1] - sum(rows[i][k]*out[k] for k in range(i+1, n))
    return out


def value_jac(rows, x):
    value = []
    jac = []
    for row in rows:
        g = [D(0)] * len(x)
        total = D(0)
        for k, v in row:
            if not k:
                total += v
            elif len(k) == 1:
                g[k[0]] += v
                total += v * x[k[0]]
            else:
                i, j = k
                total += v * x[i] * x[j]
                g[i] += v * x[j]
                g[j] += v * x[i]
        value.append(total)
        jac.append(g)
    return value, jac


def compile_rows(polys):
    return [[(k, dec(v)) for k, v in p.items()] for p in polys]


def response(s, d, a, k):
    delta = Q(k, 10**14)
    m = schalte('L', d, s, 0)
    assert m[-1] == 2049
    e, c, f, t, w, h, seed, signs = system(s, m[:3], d, a, Q(2049), sym(35+s)-3)
    h.append(t[e+1]-8+delta)
    seed.append(Q())
    n = len(h)
    assert n == len(seed) == 36+s
    rows = compile_rows(h)
    x = list(map(dec, seed))
    for _ in range(15):
        value, jac = value_jac(rows, x)
        if max(map(abs, value)) < D('1e-62'):
            break
        y = solve(jac, value)
        x = [v-du for v, du in zip(x, y, strict=True)]
    else:
        raise ArithmeticError("Newton")
    tangent = solve(jac, [D(0)]*(n-1)+[D(-1)])
    tv = value_jac(compile_rows(t[i] for i in range(e+3)), x)[0]
    wv, wg = value_jac(compile_rows(w[i] for i in range(e+3)), x)
    time = [v/wv[i] if i in (8,9,10) else v for i,v in enumerate(tv)]
    # Gegenprüfung direkt in physikalischen Variablen inklusive X_i / w_i.
    assert all(v == 0 if i in Z else 0 < v < 1 for i, v in enumerate(wv))
    assert all(time[j] > time[i] for i,j in c)
    res = [time[e+1]-8+dec(delta), time[e+2]-8-dec(delta)]
    impulse = [D(0)]*(e+3)
    density = [D(19)]*(e+3)
    slope = [D(0)]*(e+3)
    for (i,j), coeff in c.items():
        span = time[j]-time[i]
        inc = dec(coeff)*span
        density[j] += inc*span
        slope[j] += inc
        impulse[i] += inc*wv[j]
        impulse[j] -= inc*wv[j]
    for i in f:
        assert slope[i]*signs[i] > 0
        res.append(density[i])
    for i,v in enumerate(m[:3]):
        impulse[i] -= dec(v)
    impulse[3] += 1-S*(time[3]-D(19)/6)
    impulse[7] -= S*(time[7]-7)
    for i in Z:
        impulse[i] -= dec(quelle(i,d,a))
    res.extend(impulse[i] for i in range(e) if i not in (8,9,10))
    assert len(res) == n and max(map(abs,res)) < D('1e-60')
    return [(wv[i],sum(u*v for u,v in zip(wg[i],tangent,strict=True))) for i in (16,19)]


def main():
    for s, k in ((-1,896),(1,505)):
        for d, a in [(Q(1941),Q())]+list(product([Q(1941),Q('1942.75')], [Q('-1.5e-9'),Q('1.5e-9')])):
            results = [response(s,d,a,k+i) for i in (-1,0,1)]
            for i, j in enumerate((16,19)):
                (lo,_), (mid,slope), (hi,_) = [r[i] for r in results]
                sec = (hi-lo)*D('5e13')
                assert lo < mid < hi and abs(sec-slope) < D("1e-12")*slope
                bound = (D("4.23e7"), D("4.30e7")) if j==16 else (D("1.04e6"), D("1.06e6"))
                assert all(bound[0] < row[i][1] < bound[1] for row in results)
                print(f'N{25 if s<0 else 26} D={d} a={a} w{j} {lo:.20f} {mid:.20f} {hi:.20f} tangent={slope:.12E} secant={sec:.12E}')
    print('PASS | 30 Newton solves | 35 or 37 physical residuals < 1e-60 | numerical cross-check')


if __name__ == '__main__':
    with localcontext() as ctx:
        ctx.prec = 85
        main()
