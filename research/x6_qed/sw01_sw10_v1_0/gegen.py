"""SW03. Independent rank-one Kraus expansion. Python standard library only."""
from fractions import Fraction as Q
from itertools import product
import json


def unit(row, col):
    return tuple(int((i, j) == (row, col)) for i, j in product(range(2), repeat=2))


I = (1, 0, 0, 1)
Z = (1, 0, 0, -1)
FLIP = (unit(1, 0), unit(0, 1))
READ = (unit(0, 0), unit(1, 1))


def mul(a, b):
    return tuple(sum(a[2*i+k]*b[2*k+j] for k in range(2))
                 for i, j in product(range(2), repeat=2))


def choi(ensemble):
    # Reference first. All operators in this independent representation are real.
    return [[sum((w*k[u]*k[v]/2 for w, k in ensemble), Q(0))
             for v in (0, 2, 1, 3)] for u in (0, 2, 1, 3)]


def scale(d, a):
    return [[d*x for x in row] for row in a]


def require(ok):
    if not ok:
        raise ArithmeticError("SW03 matrix check failed")


def check():
    half = Q(1, 2)
    phi = choi([(Q(1), I)])
    flipped = choi([(Q(1), k) for k in FLIP])
    read = choi([(Q(1), k) for k in READ])
    require(flipped == [[half if i == j and i in (1, 2) else 0
                         for j in range(4)] for i in range(4)])
    require(read == [[half if i == j and i in (0, 3) else 0
                      for j in range(4)] for i in range(4)])
    out = {}
    for mode in ("XY", "AB", "BA", "mix", "dephase", "IZ"):
        branches = {"+": [], "-": []}
        slots = READ if mode == "IZ" else FLIP
        for a, b in product(slots, repeat=2):
            ab, ba = mul(b, a), mul(a, b)
            if mode in ("AB", "BA", "mix"):
                # Orthogonal route records are read in X, each outcome weighs 1/2.
                items = {"AB": [ab], "BA": [ba], "mix": [ab, ba]}[mode]
                for arr in branches.values():
                    arr.extend((Q(1, 2*len(items)), k) for k in items)
            else:
                phases = (1, -1) if mode == "dephase" else (1,)
                for phase in phases:
                    for sign, name in ((1, "+"), (-1, "-")):
                        k = tuple((x + sign*phase*y)*half for x, y in zip(ab, ba))
                        branches[name].append((Q(1, len(phases)), k))

        record = {}
        combined = []
        for label, terms in branches.items():
            terms = [(w, mul(I if label == "+" else Z, k)) for w, k in terms]
            combined.extend(terms)
            j = choi(terms)
            prob = sum(j[i][i] for i in range(4))
            expected = half if mode != "IZ" else Q(label == "+")
            require(prob == expected)
            require(j == scale(prob, phi if mode == "XY" else read))
            record[label] = {"p": prob, "J_unnormalized": j,
                             "J_normalized": scale(1/prob, j) if prob else None}
        j = choi(combined)
        require(all(sum(j[2*u+k][2*v+k] for k in range(2)) == half*(u == v)
                    for u, v in product(range(2), repeat=2)))
        fe = sum(j[r][s] for r, s in product((0, 3), repeat=2))/2
        f = (2*fe+1)/3
        require(f == (1 if mode == "XY" else Q(2, 3)))
        out[mode] = {"branches": record, "J": j, "Fe": fe, "F": f}
    return {"order": "RT", "J_A": flipped, "J_B": flipped, "cases": out}


if __name__ == "__main__":
    print(json.dumps(check(), default=str, sort_keys=True, ensure_ascii=True))
