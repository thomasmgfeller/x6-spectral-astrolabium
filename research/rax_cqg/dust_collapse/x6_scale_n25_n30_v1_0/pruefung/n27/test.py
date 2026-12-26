# SPDX-License-Identifier: Apache-2.0
"""N27. Synthetic surfaces, independent of the N15 birth rule."""
from collections import defaultdict
from itertools import combinations, product
from math import isqrt
from fractions import Fraction

if not __debug__:
    raise SystemExit("Please run without -O")

TICK = 10**12


def edge(x, y):
    return (x, y) if x < y else (y, x)


def shell(cells):
    exposed = {}
    for p in cells:
        for a, side in product(range(3), range(2)):
            b, c = (a + 1) % 3, (a + 2) % 3
            corners = []
            for u, v in ((0, 0), (1, 0), (1, 1), (0, 1)):
                q = list(p)
                q[a] += side
                q[b] += u
                q[c] += v
                corners.append(tuple(q))
            face = tuple(corners if side else reversed(corners))
            key = frozenset(face)
            if key in exposed:
                del exposed[key]
            else:
                exposed[key] = face
    points = sorted(set().union(*exposed))
    ids = {p: i for i, p in enumerate(points)}
    return [tuple(ids[p] for p in f) for f in exposed.values()], points


def connected(adjacency):
    if not adjacency:
        return False
    seen, stack = set(), [next(iter(adjacency))]
    while stack:
        x = stack.pop()
        if x not in seen:
            seen.add(x)
            stack.extend(adjacency[x] - seen)
    return len(seen) == len(adjacency)


def topology(faces):
    uses = defaultdict(list)
    links = defaultdict(lambda: defaultdict(set))
    dual = {i: set() for i in range(len(faces))}
    for i, f in enumerate(faces):
        assert len(f) == len(set(f)) == 4
        for j, v in enumerate(f):
            u, w = f[j-1], f[(j+1) % 4]
            uses[edge(v, w)].append((i, v, w))
            links[v][u].add(w)
            links[v][w].add(u)
    oriented = True
    for entries in uses.values():
        if len(entries) != 2:
            oriented = False
            continue
        (i, a, b), (j, c, d) = entries
        oriented &= a == d and b == c
        dual[i].add(j)
        dual[j].add(i)
    circular = all(connected(link) and all(len(n) == 2 for n in link.values())
                   for link in links.values())
    return (oriented, circular, connected(dual)), (len(links), len(uses), len(faces))


def readings(faces, points, n, s):
    denominator = 128 * n**3
    intervals = {}
    for f in faces:
        for i, j in combinations(f, 2):
            a, b = edge(i, j)
            delta = [x - y for x, y in zip(points[a], points[b])]
            value = 128*n * sum((x*w)**2 for x, w in zip(delta, (s, 1, 1)))
            centre = value + (1 if (3*a + 5*b) % 7 < 3 else -1)
            intervals[a, b] = (centre - 2, centre + 2)
    return intervals, denominator


def triangle(x, y, z, denominator):
    # All squared lengths have a common denominator.
    (a, b), (c, d), (e, f) = x, y, z
    if not (0 < a <= b and 0 < c <= d and 0 < e <= f):
        raise ValueError("bad length interval")
    left, right = a + c - f, b + d - e
    lo = 4*a*c - max(left**2, right**2)
    hi = 4*b*d - max(0, left, -right)**2
    if lo <= 0:
        raise ValueError("nonpositive lower Gram bound")
    # Output ticks of 1/(TICK * denominator) square units.
    low = isqrt(lo*TICK*TICK) // 4
    high = isqrt(hi*TICK*TICK - 1) // 4 + 1
    return low, high


def area(faces, data, denominator):
    lower = upper = 0
    for f in faces:
        side = [data[edge(f[j], f[(j+1) % 4])] for j in range(4)]
        # Each possible diagonal divides the convex face into two triangles.
        halves = [triangle(side[j-1], side[j], data[edge(f[j-1], f[(j+1) % 4])],
                           denominator) for j in range(4)]
        a = max(halves[j][0] + halves[j+2][0] for j in range(2))
        b = min(halves[j][1] + halves[j+2][1] for j in range(2))
        if a > b:
            raise ValueError("inconsistent diagonals")
        lower += a
        upper += b
    return lower, upper


def display(ticks):
    return f"{ticks//TICK}.{ticks%TICK:012}"


def main():
    pinched, _ = shell([(0, 0, 0), (1, 1, 1)])
    assert topology(pinched)[0] == (True, False, False)
    print("pinch: incidences pass, vertex link and face connectivity fail")
    print("tunnel n V E F chi s lower upper target")
    for tunnel in (0, 1):
        widths = {}
        for n in (1, 2, 4, 8):
            cells = ((i, j, k) for i, j, k in product(range(4*n), range(3*n), range(2*n))
                     if not (tunnel and n <= i < 2*n and n <= j < 2*n))
            faces, points = shell(cells)
            tests, (v, e, f) = topology(faces)
            chi = v - e + f
            assert all(tests) and chi == 2 - 2*tunnel
            assert f == (52 + 6*tunnel)*n*n and e == 2*f
            assert not topology(faces[1:])[0][0]
            rename = [37 - 11*i for i in range(v)]
            other = [tuple(rename[i] for i in face) for face in reversed(faces)]
            assert topology(other) == (tests, (v, e, f))
            previous = 0
            for s in (1, 2):
                data, den = readings(faces, points, n, s)
                lo, hi = area(faces, data, den)
                target = 40*s + 12 + tunnel*(2*s+4)
                assert previous < lo <= target*TICK*den <= hi
                width = Fraction(hi-lo, den*TICK)
                assert 0 < width < widths.get(s, 1000)
                widths[s] = width
                previous = hi
                changed = {edge(rename[i], rename[j]): pair
                           for (i, j), pair in data.items()}
                assert area(other, changed, den) == (lo, hi)
                scaled = {k: (4*a, 4*b) for k, (a, b) in data.items()}
                a, b = area(faces, scaled, den)
                assert 0 <= a-4*lo <= 6*f and 0 <= 4*hi-b <= 6*f
                i, _, j, _ = faces[0]
                data[edge(i, j)] = (100*den, 100*den)
                try:
                    area(faces, data, den)
                except ValueError as err:
                    assert str(err) == "nonpositive lower Gram bound"
                else:
                    raise AssertionError("bad diagonal accepted")
                print(tunnel, n, v, e, f, chi, s, display(lo//den), display((hi+den-1)//den), target)
    print("PASS N27 | 8 meshes, 16 interval trials | synthetic only | P3 HOLD")


if __name__ == "__main__":
    main()
