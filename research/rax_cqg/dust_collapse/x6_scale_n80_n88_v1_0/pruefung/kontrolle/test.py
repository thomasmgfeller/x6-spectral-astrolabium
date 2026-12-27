# SPDX-License-Identifier: Apache-2.0
"""Independent rational differentiation of the reduced action in N80."""
from fractions import Fraction as Q

assert __debug__
scale = 10**10
step = scale // 10**7
h = Q(step, scale)
r = Q(1,10**8)
# Same inputs as the main test, F, A, B, then free probe clocks.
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


def norm_inverse(M):
    # Symmetric bordering from the lower right. Test -M positive definite.
    P = []
    for i in reversed(range(len(M))):
        col = M[i][i+1:]
        x = [sum(a*b for a,b in zip(row,col)) for row in P]
        pivot = -M[i][i] - sum(a*b for a,b in zip(col,x))
        assert pivot > 0
        P = [[1/pivot] + [z/pivot for z in x]] + [
            [y/pivot]+[a+y*z/pivot for a,z in zip(row,x)] for y,row in zip(x,P)]
    for i,row in enumerate(P):
        for j,b in enumerate(M):
            assert sum(a*c for a,c in zip(row,b)) == -(i==j)
    return max(sum(map(abs,row)) for row in P)


for (n,anchor,delta), values in boxes.items():
    t = [-5*scale//4, 0, scale, 2*scale, values[0]]
    for a in values[1:3]:
        t += [a]+[scale*i for i in range(5,9)]
    t += values[3:]+[scale*i for i in range(n+5,n+9)]
    t[-1] += scale//100*delta
    free = [4,5,10] + list(range(15,15+n))
    # Paths written as ordered lists rather than inferring intervals.
    trunk = list(range(5))
    paths = [trunk+list(range(5,10)),trunk+list(range(10,15)),
             list(range(anchor+1))+list(range(15,len(t)))]
    predecessors = {}
    for path in paths:
        for pos,j in enumerate(path):
            pred = path[:pos][::-1][:4]
            assert predecessors.setdefault(j,pred)==pred

    def twice_U_times_scale_squared(x,j):
        d = sum(c*(x[j]-x[i])**2 for c,i in zip([1,-9,16,-8],predecessors[j]))
        return 137*scale**2 + 2*d

    def value(x):
        # 16 scale^4 times S/(Z*k), additive constant removed.
        return -sum(twice_U_times_scale_squared(x,j)**2 for j in range(4,len(x)))

    base = value(t)

    def derivatives(direction):
        def moved(z):
            x = t.copy()
            for i in direction:
                x[i] += z*step
            return value(x)-base
        a,b,c,d = map(moved,(-2,-1,1,2))
        factor = Q(1,12*16*scale**4)
        return (a-8*b+8*c-d)*factor/h, (-a+16*b+16*c-d)*factor/h**2

    first,diag=zip(*(derivatives([i]) for i in free))
    J = [[diag[i] if i==j else (derivatives([l,m])[1]-diag[i]-diag[j])/2
          for j,m in enumerate(free)] for i,l in enumerate(free)]
    assert all(J[i][j]==J[j][i] for i in range(len(J)) for j in range(i))
    A = norm_inverse(J)
    # Tighter row bound counting only actual free columns for each term.
    # |g|<=170, |dg|<=68r, |U-U0|<=680r and |K|<=34.
    count = [0]*len(free)
    for j in range(4,len(t)):
        assert all(2*r < Q(t[j]-t[i],scale) < 5-2*r for i in predecessors[j])
        assert 1 < Q(twice_U_times_scale_squared(t,j),2*scale**2) < 70
        support = [i for i,l in enumerate(free) if l==j or l in predecessors[j]]
        for i in support:
            count[i] += len(support)
    q = A*max(count)*(4*170*68 + 680*34)*r
    b = A*max(map(abs,first))
    assert q < Q(1,100) and b+q*r < r
    ratio = Q(twice_U_times_scale_squared(t,19),99*scale**2)
    margin = Q(2,99)*680*r
    assert ratio-margin > Q(99,100) if anchor==5 else ratio+margin < Q(9,10)
    print('n anchor offset',n,anchor,delta,'upper bounds x 10^6 for q and b/r',
          (10**6*q)//1+1, (10**6*b/r)//1+1)
print('PASS N80 independent action differences | 6 boxes | clock Hessian and Y5')
