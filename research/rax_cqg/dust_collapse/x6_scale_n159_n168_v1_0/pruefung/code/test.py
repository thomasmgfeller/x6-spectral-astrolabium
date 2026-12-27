# SPDX-License-Identifier: Apache-2.0
"""N162–N163. Exact finite calculations on 25 indexed coordinates."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb

if not __debug__:
    raise SystemExit("Ohne -O ausführen.")

ranks = range(5, 10)
cells = tuple(product(ranks, repeat=2))
pairs = ((0, 1), (0, 2), (1, 2))
targets = (82, 172, 270, 188, 98)
g = lambda i, j: 4*(i+j)-11


def generate(i, remaining, row=()):
    if len(row) == 5:
        if not remaining:
            yield row
        return
    cost = g(i, 5+len(row))
    for n in range(remaining//cost + 1):
        yield from generate(i, remaining-cost*n, row+(n,))


def possible():
    rows = [list(generate(i, r)) for i, r in zip(ranks, targets)]
    for grid in product(*rows):
        if all(sum(g(i,j)*n for i,n in zip(ranks,col)) == r
               for j,col,r in zip(ranks, zip(*grid), targets)):
            yield sum(grid, ())


# Reconstruct candidates from the old loads alone. Order by M88, as in N158.
low, middle, high = sorted(possible(), key=lambda x: x[18])
words = (low, high, middle)
assert all(sum(x) == 18 and all(0 <= v < 7 for v in x) for x in words)
assert [x[12] for x in words] == [0,6,4]
for label,x in zip(("I","II","III"), words):
    print(label, "/".join("".join(map(str,x[t:t+5])) for t in range(0,25,5)))


def distances(code):
    return tuple(sum(a != b for a,b in zip(code[i],code[j])) for i,j in pairs)


def min_readout(code, t):
    # Each coordinate adds a 3-bit vector of pairwise inequalities.
    hist = Counter(tuple(int(x[i]!=x[j]) for i,j in pairs) for x in zip(*code))
    feasible = []
    for counts in product(*(range(m+1) for m in hist.values())):
        if all(sum(v[k]*n for v,n in zip(hist,counts)) >= 2*t+1 for k in range(3)):
            feasible.append(sum(counts))
    return min(feasible, default=None)


assert distances(words) == (19,9,15)
assert [min_readout(words,t) for t in range(6)] == [1,3,5,9,13,None]
print("N162 Zellen | Abstände", distances(words), "| Mindestanzahl",
      [min_readout(words,t) for t in range(5)])


def prefix_dist(a,b):
    # After h cells, d[p,q] is the least distance at the two partial sums.
    d = {(0,0): 0}
    for u,v in zip(a,b):
        z = {}
        for (p,q),cost in d.items():
            for x,y in product(range(u+1),range(v+1)):
                key = (p+x,q+y)
                z[key] = min(z.get(key,26),cost+(x!=y))
        d = z
    return [d[k,k] for k in range(19)]


rows = [prefix_dist(words[i],words[j]) for i,j in pairs]
for row,(i,j) in zip(rows,pairs):
    assert row[-1] == sum(x!=y for x,y in zip(words[i], words[j]))
    assert row.count(0)-1 == sum(map(min,words[i],words[j]))
    print("N162 Präfixdistanz", (i+1,j+1), row)
worst = list(map(min,zip(*rows)))
assert worst == [0]*11+[2,2,3,3,5,6,8,9]
threshold = [next(k for k in range(19) if min(worst[k:]) > 2*t) for t in range(5)]
assert threshold == [11,13,15,17,18]
print("N162 Mindeststand k bei 0–4 Fehlern", threshold)

# Old loads withheld, total count still known. Even at k=18, a single
# substitution admits two indistinguishable nonnegative count vectors.
u = list(low)
v = list(low)
v[2],v[3] = 0,1
u[2] = 0
assert sum(v)==sum(low) and v!=list(low) and tuple(v) not in words
assert all(sum(s!=t for s,t in zip(u,x))==1 for x in (low,v))
# Count tip types shared by two possible completions.
shared = [sum(x*y>0 for x,y in zip(words[i],words[j])) for i,j in pairs]
assert shared == [0,8,3]
print("N162 Gemeinsame Einzeltypen", shared, "| ohne Lastprofil keine Garantie")


def c(n):
    return (1,-9,16,-8)[n] if 0<=n<=3 else 0


def probe(m,a,b):
    # Independent finite four-point test on the reduced local potentials.
    # Base chain terms cancel by separability; only tips can mix the arms.
    z, h = Q(1062,137), Q(1,256)
    total = 0
    for sig,tau in product((-1,1),repeat=2):
        s = 0
        for n,(i,j) in zip(m,cells):
            if not n:
                continue
            d = sum(c(r)*((10-i+r-h*sig*(a==i-r))**2 +
                          (10-j+r-h*tau*(b==j-r))**2) for r in range(4))
            w = (531+z*d)/4096
            assert 0<w<1
            s += n*(1024*(w-Q(1,8))**2-w*(19+z*d)/2)
        total += sig*tau*s
    res = 2048*total/(4*h*h*z*z)
    assert res == -(10-a)*(10-b)*sum(n*c(i-a)*c(j-b) for n,(i,j) in zip(m,cells))
    return int(res)


probes = [tuple(probe(m,a,b) for a,b in cells) for m in words]
assert distances(probes)==(22,16,20)
assert sum(len(set(entry))==3 for entry in zip(*probes))==14
assert [r[18] for r in probes]==[0,-8,-4]
assert [r[1] for r in probes]==[-8020,19240,26280]
assert [min_readout(probes,t) for t in range(9)]==[1,3,5,7,9,11,13,16,None]
print("N162 Antwort | Abstände", distances(probes), "| Mindestanzahl",
      [min_readout(probes,t) for t in range(8)])
for label,r in zip(("I","II","III"), probes):
    print("Antwort", label, r)

# Puncture to 13 cells. The first four extra coordinates are chosen
# in transpose pairs to keep the selection invariant under arm exchange.
keep = [h for h,(i,j) in enumerate(cells)
        if low[h]!=middle[h] or (min(i,j),max(i,j)) in ((5,7),(5,8))]
inner = [tuple(m[h] for h in keep) for m in words]
assert len(keep)==13 and min(distances(inner))==9
assert [x[keep.index(12)] for x in inner] == [0,6,4]
print("N163 Auswahl", [cells[h] for h in keep], "| Abstände", distances(inner))
for code in (words, inner):
    for i,j in product(range(3),repeat=2):
        diff = tuple((a-b)%7 for a,b in zip(code[i],code[j]))
        assert sum(x!=0 for x in diff) > 8 if i!=j else not any(diff)
    print("N163 Verschiebungen einschliesslich Identität", len(code[0]),
          sum(comb(len(code[0]),t)*6**t for t in range(5)))
    assert [1-2*(m[12 if len(m)==25 else keep.index(12)]==0) for m in code]==[-1,1,1]

# Verify the local Fourier overlaps symbolically: 1 + omega + omega^2 = 0.
# A compression on a block with <=8 occupied registers is diagonal, so
# it suffices to test the 3 coordinate projectors and the unoccupied block.
def cyclo(exponents):
    n = Counter(k%3 for k in exponents)
    return (n[0]-n[2], n[1]-n[2])


for j,k in product(range(3),repeat=2):
    assert cyclo([(k-j)*r for r in range(3)]) == (3*(j==k),0)
    for r in range(3):
        if j==k:
            assert cyclo([(k-j)*r])==(1,0)
    # Diagonal phase on one register of every block maps k to k+1.
    assert cyclo([(k+1-j)*r for r in range(3)])==(3*(j==(k+1)%3),0)
for count in (3,9):
    # Enumerate all compressed tensor supports below the claimed distance.
    cases = 0
    for mask in product((0,1), repeat=count):
        if sum(mask)>=count:
            continue
        assert max(mask)*8 < min(distances(inner)) and 0 in mask
        cases += 3**sum(mask)
    assert cases == 4**count-3**count
    print("N163 Fourierblöcke",count,"| komprimierte Tensorterme",cases,
          "| Distanz",count)
print("PASS N162–N163 | drei vorgegebene Klassen | keine physische Auslese")
