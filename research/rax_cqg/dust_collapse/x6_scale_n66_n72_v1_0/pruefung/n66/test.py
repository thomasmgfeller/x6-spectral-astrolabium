# SPDX-License-Identifier: Apache-2.0
"""N66. Exakte Koeffizientenrechnung in Q[a,b,c,d,...] ohne Zusatzpakete."""
import ast
from fractions import Fraction as Q
from hashlib import sha256
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
SOURCE = HERE / 'X6_Kettenschranke.py'


def require(test, what):
    if not test:
        raise ArithmeticError(what)


# Ein sortiertes Wort codiert jedes Monom. Beispielsweise steht 'aac' für a²c.
class Poly:
    def __init__(self, data):
        if isinstance(data, Poly):
            data = data.c
        elif isinstance(data, str):
            data = {data: 1}
        elif not isinstance(data, dict):
            data = {'': data}
        self.c = {k: Q(v) for k, v in data.items() if v}

    def __add__(self, other):
        result = self.c.copy()
        for k, v in Poly(other).c.items():
            result[k] = result.get(k, 0) + v
        return Poly(result)

    __radd__ = __add__

    def __neg__(self):
        return Poly({k: -v for k, v in self.c.items()})

    def __sub__(self, other):
        return self + (-Poly(other))

    def __rsub__(self, other):
        return Poly(other) + (-self)

    def __mul__(self, other):
        result = {}
        right = Poly(other)
        for i, x in self.c.items():
            for j, y in right.c.items():
                k = ''.join(sorted(i+j))
                result[k] = result.get(k, 0) + x*y
        return Poly(result)

    __rmul__ = __mul__

    def __pow__(self, n):
        require(n == 2, 'Nur Quadrate erwartet')
        return self*self

    def diff(self, v):
        return Poly({k.replace(v, '', 1): k.count(v)*x for k, x in self.c.items() if v in k})

    def put(self, **values):
        result = Poly(0)
        for k, x in self.c.items():
            term = Poly(x)
            for v in k:
                term *= values.get(v, Poly(v))
            result += term
        return result


def equal(x, y, what):
    require(Poly(x).c == Poly(y).c, what)


def split(node, op):
    if isinstance(node, ast.BinOp) and isinstance(node.op, op):
        return split(node.left, op) + split(node.right, op)
    return [node]


def read_polynomial(node):
    if isinstance(node, ast.Constant) and type(node.value) is int:
        return Poly(node.value)
    if isinstance(node, ast.Name) and node.id in ('a', 'b', 'c', 'd'):
        return Poly(node.id)
    if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.USub):
        return -read_polynomial(node.operand)
    if isinstance(node, ast.BinOp):
        left = read_polynomial(node.left)
        if isinstance(node.op, ast.Pow):
            return left**ast.literal_eval(node.right)
        right = read_polynomial(node.right)
        return {ast.Add: Poly.__add__, ast.Sub: Poly.__sub__, ast.Mult: Poly.__mul__}[type(node.op)](left, right)
    raise ValueError(ast.dump(node))


def certificate():
    tree = ast.parse(SOURCE.read_bytes())
    fn, = [f for f in tree.body if isinstance(f, ast.FunctionDef) and f.name == 'S_num']
    ret, = [r for r in fn.body if isinstance(r, ast.Return)]
    rows = []
    for node in split(ret.value, ast.Add):
        *prefix, sq = split(node, ast.Mult)
        require(isinstance(sq, ast.BinOp) and isinstance(sq.op, ast.Pow)
                and ast.literal_eval(sq.right) == 2, 'Quadrat erwartet')
        coeff = ast.literal_eval(prefix[0])
        require(type(coeff) is int and coeff > 0, 'positiver ganzzahliger Vorfaktor')
        require(all(isinstance(t, ast.Name) and t.id in ('a', 'b', 'c', 'd')
                    for t in prefix[1:]), 'Lückenmonom')
        var = ''.join(sorted(t.id for t in prefix[1:]))
        q = read_polynomial(sq.left)
        require(q.c and 2*max(map(len, q.c))+len(var) <= 4, 'Gesamtgrad')
        rows.append((coeff, var, q))
    require(len(rows) == 33, 'Zeilenzahl')
    return rows


def main():
    require(sha256(SOURCE.read_bytes()).hexdigest() ==
            'fd917a511fce9072fe4dce201461ce3124fd050411002a1243d91c0ac60e4ca2', 'Quellhash')
    print('Originalrechnung', flush=True)
    subprocess.run([sys.executable, '-IBS', str(SOURCE)], check=True)
    print('Unabhängige Koeffizientenrechnung')
    h = Q(19, 3528)
    ell2 = 531/(57*h)
    C = ell2*531/(57*4096)
    maximum2 = (722*C)**2/ell2
    require(maximum2 == Q(2445447753, 524288), 'Pmax')
    require(maximum2 == ell2*(19*(531-19*h*ell2)/4096)**2, 'Gitterwert')
    require(Q(6582, 100)+Q(873, 100)*Q(57, 200) > Q(683, 10)
            and Q(683, 10)**2 > maximum2, 'N63')
    # Ableitungen der Zusatzwirkung und vollständige Reaktionsbilanz je Spalte.
    link = (-8, 16, -9, 1)
    require(sum(link) == 0, 'Koeffizientensumme')
    sites = 'ijkl'
    v = list(map(Poly, sites))
    x, w = map(Poly, 'xw')
    D = sum(t*(x-u)**2 for t, u in zip(link, v))
    action = -Q(1, 2)*w*(19+h*D) + 1024*(w-Q(1, 8))**2
    equal(2*action.diff('w'), 4096*w-531-h*D, 'Gewichtsvariation')
    r = [action.diff(i)*(1/h) for i in sites]
    for ri, t, u in zip(r, link, v):
        equal(ri, t*w*(x-u), 'alte Reaktion')
    new = action.diff('x')*(1/h)
    equal(new, w*sum(t*u for t, u in zip(link, v)), 'neue Reaktion')
    p = [-r[0], *map(Poly, 'pqr')]
    P = sum(p)
    after = [pi+ri for pi, ri in zip(p[1:], r[1:])] + [new]
    equal(p[0], 8*w*(x-v[0]), 'Freigabe')
    equal(sum(after), P, 'Erhaltung')
    def centered(times, reactions):
        return sum((u-times[-1])*pi for u, pi in zip(times, reactions))
    delta_B = centered(v[1:]+[x], after)-centered(v, p)
    equal(delta_B, -w*D-P*(x-v[-1]), 'Moment')
    print('PASS | N61-Variation, Freigabe, Erhaltung und Moment | Pmax² =', maximum2)
    a, b, c, d = map(Poly, 'abcd')
    displacements = [a+b+c+d, a+b+c, a+b, a]
    f = -D.put(x=0, **dict(zip(sites, [-t for t in displacements])))
    equal(f.put(a=1, b=1, c=1, d=1), 19, 'Normierte Gitterlücken')
    weight = Q(1, 4096)*(531-h*ell2*f)
    equal(weight*ell2*f, C*(57*f-f**2), 'Normiertes Moment')
    F = f**2 - 57*f + 722*a
    rows = certificate()
    for j, mon, expected in [(1, '', b*b-b*c-b*d+d), (12, '', a*b-a*c-c*c+c*d),
                             (15, 'a', d-1), (31, 'd', 2*a+b+d-4),
                             (32, 'd', a+b+c+2*d-5), (33, 'd', a+d-2)]:
        _, m, q = rows[j-1]
        require(m == mon, 'Nullstellenfaktor')
        equal(q, expected, 'Nullstellenzeile')
    S = sum(Q(k, 114829656)*Poly(m)*q*q for k, m, q in rows)
    # Umgekehrte Richtung zur Vorlage. Monome ohne a stammen am
    # rechten Ende ihrer Verschiebungsklasse aus -G(b,c,d). Ihre
    # Rückverschiebung liefert schrittweise die Koeffizienten von G.
    pending = F-S
    G = Poly(0)
    for _ in range(3):
        right = Poly({k: v for k, v in pending.c.items() if 'a' not in k})
        chunk = -right.put(b=a, c=b, d=c)
        G += chunk
        pending = pending-chunk-right
    equal(pending, 0, 'Restkoeffizienten')
    delta_G = G-G.put(a=b, b=c, c=d)
    equal(F, S+delta_G, 'Quadratsummenidentität')
    # Normierter Term y steht für P*ell. Pmax*ell = 722*C.
    y = Poly('y')
    equal((y-722*C)*a+C*S, -(weight*ell2*f-y*a+C*delta_G), 'Teleskop')
    for val in (0, 1):
        equal(S.put(a=val, b=val, c=val, d=val), 0, 'Nullstelle von S')
    print('PASS |', len(rows), 'gewichtete Quadrate |', len(G.c), 'Monome in G | Teleskop exakt')
    K = -a*a-8*c*c-16*a*c-16*b*c
    equal(f, a*a+2*a*b+16*a*d+K-K.put(a=b, b=c, c=d), 'zweite Identität')
    equal(24*(a*a+b*b+c*c)+K, 15*a*a+16*b*b+8*(a-c)**2+8*(b-c)**2, 'K-Schranke')
    require(24/(24-Q(1, 2)) == Q(48, 47), 'Wachstumsfaktor')
    print('PASS | zweite Identität und K-Schranke | Faktor 48/47')
    print('Analytische Grenzübergänge und Gleichheitsfall siehe Herleitung.md.')


if __name__ == '__main__':
    main()
