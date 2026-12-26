# SPDX-License-Identifier: Apache-2.0
from fractions import Fraction as Q
from itertools import product
from math import comb

if not __debug__:
    raise SystemExit("assertions required")


def p(x, k):
    return x+k*x*(1-x)*(2*x-1)


if __name__ == '__main__':
    # p(0)=0, p(1)=1, p(x)+p(1-x)=1, equate coefficients
    for degree in range(4):
        def admissible(c):
            return (c[0] == 0 and sum(c) == 1 and
                    all(c[j] + (-1)**j*sum(comb(i,j)*c[i] for i in range(j,len(c)))
                        == int(j == 0) for j in range(len(c))))
        choices = [c for c in product(range(-4,5), repeat=degree+1) if admissible(c)]
        for c in choices:
            k = 1-c[1]
            assert c+(0,)*(4-len(c)) == (0,1-k,3*k,-2*k)
        assert len(choices) == [0,1,1,3][degree]
        print("degree", degree, "integer box", choices)
    grid = [Q(i,32) for i in range(33)]
    for k in (-2, 0, 1):
        line = [p(x,k) for x in grid]
        assert sorted(line) == line and line[0] == 0 and line[-1] == 1
        for x,y in zip(grid,line):
            assert p(1-x,k) == 1-y
            # A finite common random seed for this grid, one token routed at root.
            assert (32768*y).denominator == 1
            assert sum(Q(j,32768) < y for j in range(32768)) == y*32768
        print("k",k,"at 1/4,1/2,3/4:",line[8],line[16],line[24])
    assert p(grid[1],2)<0 and p(grid[15],-3)>p(grid[16],-3)
    assert sum(1 for a,b in product([0,1],repeat=2) if a+b!=1)==2
    print("PASS N33 | 33 shares | independent fair bits fail with probability 1/2")
