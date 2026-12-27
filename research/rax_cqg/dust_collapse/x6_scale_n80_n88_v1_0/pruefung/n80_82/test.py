# SPDX-License-Identifier: Apache-2.0
"""N80–N82. Local certificates for coupled X6 boundary problems."""
from fractions import Fraction as Q

assert __debug__
Z = Q(1062, 137)
k = Z / 4096
W = k * Q(99, 2)
C = (1, -9, 16, -8)
rad = Q(1, 10**8)
# Sorted as F, A1, B1, Y1..Yn, in units of 10^(-10).
# (number of free Y clocks, parent of Y1, last clock offset in hundredths)
boxes = {
    (5, 5, 0): [29876462300, 39847107778, 39917367935, 49855905070,
                59868925472, 69897523441, 79934951792, 89972683717],
    (5, 4, 0): [30225799081, 40150621516, 40150621516, 41444574047,
                53148919421, 65033263872, 76954743741, 88753977109],
    (6, 5, 0): [29875949765, 39845191355, 39917024781, 49847127087,
                59851643757, 69873483613, 79906796887, 89941755448, 99975795914],
    (6, 4, 0): [30161219506, 40107597681, 40107597681, 41141771045,
                52549863503, 64162973302, 75875028059, 87528574832, 99006678284],
    (5, 5, 1): [29876138728, 39845942633, 39917151296, 49850796670,
                59859642373, 69885296263, 79920190380, 89960378552],
    (5, 4, 1): [30225246499, 40150253565, 40150253565, 41442095878,
                53144267364, 65026745155, 76946690814, 88747036079],
}


def inverse(J):
    d = len(J)
    A = [row + [Q(i == j) for j in range(d)] for i, row in enumerate(J)]
    for i in range(d):
        v = A[i][i]
        assert v < 0  # Sylvester: negative definite
        A[i] = [x/v for x in A[i]]
        for j in range(d):
            if j != i:
                A[j] = [a-A[j][i]*b for a, b in zip(A[j], A[i])]
    return [row[d:] for row in A]


def calculate(t, parent, free):
    R, w, past, cols = [Q(0)]*len(t), [], [], []
    J = [[Q(0) for _ in free] for _ in free]
    moment = 0
    for j, par in enumerate(parent):
        past.append(set() if par == -1 else past[par] | {par})
        col = {}
        for i in sorted(past[j]):
            m = sum(i in past[u] for u in past[j])
            if m < 4:
                col[i] = C[m]
                assert 2*rad < t[j]-t[i] < 5-2*rad
        cols.append(col)
        D = sum(c*(t[j]-t[i])**2 for i, c in col.items())
        w.append(Q(1, 8) if j < 4 else (531+Z*D)/4096)
        U = w[j]/k
        assert 1 < U < 70
        moment -= w[j]*D
        g = [Q(0)]*len(t)
        for i, c in col.items():
            g[j] += c*(t[j]-t[i])
            g[i] -= c*(t[j]-t[i])
        for i in range(len(t)):
            R[i] -= w[j]*g[i]
        if j >= 4:
            for a, l in enumerate(free):
                for b, h in enumerate(free):
                    K = sum(c*((j == l)-(i == l))*((j == h)-(i == h))
                            for i, c in col.items())
                    J[a][b] -= 2*g[l]*g[h]+U*K
    assert sum(R) == 0 and sum(ti*ri for ti, ri in zip(t, R)) == moment
    # Exact central differences in the original uneliminated quadratic action.
    def S(z, v):
        out = Q(0)
        for j, col in enumerate(cols):
            D = sum(c*(z[j]-z[i])**2 for i, c in col.items())
            out += -v[j]*(19+Z*D)/2+1024*(v[j]-Q(1, 8))**2
        return out
    def shift(t, i, delta):
        u = t.copy()
        u[i] += delta
        return u
    for i, r in enumerate(R):
        assert S(shift(t,i,1),w)-S(shift(t,i,-1),w) == 2*Z*r
        if i >= 4:
            assert S(t,shift(w,i,1)) == S(t,shift(w,i,-1))
    if len(t) > 15:
        assert set(cols[19]) == {15,16,17,18}
    return R, w, J


p0 = [-1,0,1,2,3,4,5,6,7,8,4,10,11,12,13]
t0 = list(map(Q, [Q(-5,4),0,1,2,3]+2*list(range(4,9))))
free0 = [4,5,10]
R0, w0, _ = calculate(t0, p0, free0)
assert all(R0[i] == 0 for i in free0)
assert sum(R0[:4]) == -38*W
print('N68 reference: sum(left) = -38 W')
states = {}
for (n, parent, offset), center in boxes.items():
    t = t0 + list(map(Q, range(5,n+9)))
    t[-1] += Q(offset,100)
    p = p0 + [parent] + list(range(15,len(t)-1))
    free = free0+list(range(15,15+n))
    assert len(free) == len(center) <= 9 and len(t)-4 <= 21
    for i, a in zip(free,center):
        t[i] = Q(a,10**10)
    R, w, J = calculate(t,p,free)
    A = inverse(J)
    b = max(abs(sum(u*R[j]/k for u,j in zip(row,free))) for row in A)
    # Infinity norm bounds, see Herleitung.md
    err = 21*9*(2*68*340+681*34)*rad
    q = max(sum(map(abs,row)) for row in A)*err
    assert q < Q(1,100) and b < rad/100
    assert b+q*rad < rad
    assert 681*rad < 1 and 71*k < 1
    # Each scaled reaction varies by at most 21*(681*170+70*68)*rad.
    dr = 21*(681*170+70*68)*rad
    assert abs(sum(R[:4])-sum(R0[:4])) > 4*k*dr
    if parent == 5:
        assert w[19]-k*681*rad > W*Q(99,100)
    else:
        assert w[19]+k*681*rad < W*Q(90,100)
    assert abs(t[4]-3) > rad
    states[n,parent,offset] = t[4], w[19]
    print('n,parent,offset',n,parent,offset,'F',f'{float(t[4]):.10f}',
          'w5/W',f'{float(w[19]/W):.8f}')
    print('R/k (centers, order L,F,A,B,Y):',' '.join(f'{float(r/k):.5f}' for r in R))
for par in (4,5):
    for n,offset in ((5,1),(6,0)):
        t1,w1 = states[5,par,0]
        t2,w2 = states[n,par,offset]
        assert abs(t1-t2) > Q(3,100000)+2*rad
        assert abs(w1-w2) > k*2*681*rad
print('PASS N80–82 | 6 local roots | q < 1/100 | Y5 separation | boundary sensitivity')
