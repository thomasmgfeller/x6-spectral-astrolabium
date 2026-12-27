# SPDX-License-Identifier: Apache-2.0
"""N149–153. Exact second variation of the N146 action with and without boundary data."""
from fractions import Fraction as Q
from collections import Counter
from itertools import product
from math import prod

if not __debug__:
    raise SystemExit("Run without -O")
z = Q(1062, 137)
n = 41
free = [4, 5, 14]                       # F, A1, B1
weights = list(range(4, n))
ends = [13, 22]                         # A9, B9
coeff = Counter()
for a, b, c in product(range(3), repeat=3):
    row = (1, -2, 1)
    coeff[5+a+c, 5+b+2-c] += row[a]*row[b]*row[c]


def matrix(h, w):
    return [[Q(0)]*w for _ in range(h)]


def block(H, indices):
    return [[H[i][j] for j in indices] for i in indices]


def reduced(A, B, js):
    return [[A[i][k] - sum(B[i][j]*B[k][j] for j in js)/2048
             for k in range(n)] for i in range(n)]


def ldl(M):
    # Use congruences with determinant +/-1 to obtain scalar pivots.
    # A zero tail contributes only zero eigenvalues.
    R = [r[:] for r in M]
    pivots = []
    for j in range(len(R)):
        if not R[j][j]:
            k = next((a for a in range(j+1,len(R)) if R[a][a]), j)
            R[j], R[k] = R[k], R[j]
            for r in R:
                r[j], r[k] = r[k], r[j]
            if not R[j][j]:
                # Simultaneously add another row and column to j.
                k = next((a for a in range(j+1,len(R)) if R[j][a]), None)
                if k is not None:
                    R[j] = [x+y for x,y in zip(R[j],R[k])]
                    for r in R:
                        r[j] += r[k]
        p = R[j][j]
        if p:
            for i in range(j+1, len(R)):
                if R[i][j]:
                    a = R[i][j]/p
                    for k in range(j+1, len(R)):
                        R[i][k] -= a*R[j][k]
        else:
            assert not any(R[j][j:])
        pivots.append(p)
    inertia = tuple(sum((p > 0)-(p < 0) == sign for p in pivots) for sign in [1,-1,0])
    return inertia, prod(pivots)


def traces(H):
    # First three spectral power sums, including zero directions.
    m = len(H)
    square = matrix(m, m)
    for i, r in enumerate(H):
        for j, x in enumerate(r):
            if x:
                for k, y in enumerate(H[j]):
                    if y:
                        square[i][k] += x*y
    def tr(M):
        return sum(M[i][i] for i in range(m))
    def inner(X, Y):
        return sum(x*y for r,s in zip(X,Y) for x,y in zip(r,s) if x and y)
    return tr(H), tr(square), inner(H, square)


def recover(E, A, pairs):
    # Causal predecessor ranks 5 to 9. A5 is site 9 and B5 is site 18.
    # R = L N L^T. Descending both indices gives a triangular solve.
    L = [[(5-k)*(1,-9,16,-8)[i-k] if 0 <= i-k < 4 else 0
          for i in range(5)] for k in range(5)]
    assert prod(L[i][i] for i in range(5)) == 120
    N = matrix(5, 5)
    R = [[-E[9+k][18+l]*2048/z**2 for l in range(5)] for k in range(5)]
    for k in reversed(range(5)):
        for l in reversed(range(5)):
            assert A[9+k][18+l] == 0
            tail = sum(L[k][i]*L[l][j]*N[i][j]
                       for i in range(k,5) for j in range(l,5) if (i,j) != (k,l))
            N[k][l] = (R[k][l]-tail)/(L[k][k]*L[l][l])
            assert N[k][l] == pairs.count((5+k,5+l))
    print('scaled cross block -2048 E_AB/z^2')
    for row in R:
        print(*row)
    print('reconstructed multiplicities')
    for row in N:
        print(*row)


def study(sign):
    pairs = sorted((+coeff if sign == 1 else -coeff).elements(), key=sum)
    print('order', 'I' if sign == 1 else 'II')
    t = [Q(-5, 4), 0, 1, 2, 3] + list(range(4, 13))*2 + [13]*18
    parents = [[]] + [[k] for k in range(4)]
    for first in (5, 14):
        parents.extend([[4]]+[[k] for k in range(first, first+8)])
    parents.extend([[4+i, 13+j] for i,j in pairs])
    past = []
    for ps in parents:
        past.append(set(ps).union(*(past[i] for i in ps)))
    assert len(past) == len(t) == n
    A, B = matrix(n, n), matrix(n, n)
    S = 0
    gt, gw, ws = [Q(0)]*n, [], []
    for j in range(n):
        c = {}
        for i in past[j]:
            assert t[i] < t[j]
            h = sum(i in past[k] for k in past[j])
            if h < 4:
                c[i] = (1, -9, 16, -8)[h]
        D = sum(v*(t[j]-t[i])**2 for i,v in c.items())
        if j >= 23:
            assert not set(free).intersection(c)
            assert D == 2*sum(pairs[j-23])-74
        b = (19+z*D)/2
        w = Q(1, 8) + (b/2048 if j in weights else 0)
        assert 0 < w < 1
        ws.append(w)
        gw.append(2048*(w-Q(1,8))-b)
        S += 1024*(w-Q(1,8))**2 - w*b
        for i,v in c.items():
            h = z*v
            A[i][i] -= w*h
            A[j][j] -= w*h
            A[j][i] += w*h
            A[i][j] += w*h
            B[i][j] += h*(t[j]-t[i])
            B[j][j] -= h*(t[j]-t[i])
            gt[i] += w*h*(t[j]-t[i])
            gt[j] -= w*h*(t[j]-t[i])
    assert all(gt[j] == 0 for j in free)
    assert all(gw[j] == 0 for j in weights)
    H = [a+b for a,b in zip(A,B)]
    H += [list(b)+[Q(2048)*(i==j) for i in range(n)] for j,b in enumerate(zip(*B))]
    assert H == list(map(list,zip(*H)))
    assert all(sum(row[:n]) == 0 for row in H)
    E = reduced(A, B, weights)
    G = reduced(A, B, range(n))
    fixed = block(A, free)
    K = block(E, free)
    Hf = block(H, free+[n+j for j in weights])
    H78 = block(H, list(range(n))+[n+j for j in weights])
    print('S', S)
    plus, minus = (4,36) if sign == 1 else (5,35)
    expected = {'A3':(1,1,1), 'K':(0,3,0), 'Hf':(37,3,0),
                'E':(plus,minus,1), 'G':(plus,minus,1),
                'A':(15,16,10) if sign == 1 else (15,14,12),
                'H82':(plus+41,minus,1), 'H78':(plus+37,minus,1)}
    for name,M in [('A3',fixed), ('K',K), ('Hf',Hf), ('E',E), ('G',G), ('A',A),
                   ('H82',H), ('H78',H78)]:
        inertia, det = ldl(M)
        assert inertia == expected[name]
        print(name, inertia, det)
        if len(M)==3:
            for r in M:
                print(*r)
    assert ldl(Hf)[1] == 2048**37*ldl(K)[1]
    assert all(M[k][i] == 0 for k in ends for i in free for M in (A, E))
    # Exploratory response between clocks on the original arms.
    assert A[13][18] == 0
    old = E[13][18]*2048/z**2
    assert old == (-85 if sign == 1 else 90)
    print('A9 B5 normalized',old)
    recover(E, A, pairs)
    ts = {'H':traces(H),'A':traces(A),'E':traces(E)}
    for key in ts:
        print('traces', key, *ts[key])
    for s in range(12,17):
        group = [23+k for k,ij in enumerate(pairs) if sum(ij)==s]
        W = z*(2*s-Q(11,2))/4096
        assert group and all(ws[j] == W for j in group)
        u,v = [sum(M[i][j] for i in ends for j in group)/(z*W) for M in (A,E)]
        assert u == sum(ij.count(9) for ij in pairs if sum(ij)==s)
        assert v == u*(1-2*z/(2048*W))
        print('response', s, u, v)
    return (S,gt,gw,ws,Hf), ts


a,x = study(1)
b,y = study(-1)
assert a == b
assert x['H'][:2] == y['H'][:2] and x['H'][2] != y['H'][2]
assert x['A'][:2] == y['A'][:2] and x['A'][2] != y['A'][2]
assert x['E'][0] == y['E'][0] and x['E'][1] != y['E'][1]
for key in x:
    print('trace differences',key,*[i-j for i,j in zip(x[key],y[key])])
