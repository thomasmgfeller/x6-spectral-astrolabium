"""X6 · N16 · Prüfung mit Python 3.10 oder neuer, ohne Zusatzpakete."""
from fractions import Fraction as F
from math import sin
from itertools import permutations

order = [0,1,2,3,4,5,6,11,12,13,14,15,7,8,9,10]
Y = dict(zip(order, [-5,-4,-3,F(-7,4)] +
             [F(-97+30*k,64) for k in range(8)] + [2,3,4,5]))
J = [12,13,14,15]
v = [8,9,9,-26]
D = 3.75*(3/722)**0.25
h = F(1,8)
def b(i,j):
    k = order.index(j)-order.index(i)
    return (1,-9,16,-8)[k-1] if 1<=k<=4 else 0
def det(m):
    out = 0
    for p in permutations(range(len(m))):
        term = 1
        for i,j in enumerate(p):
            term *= m[i][j]*(-1)**sum(t>j for t in p[:i])
        out += term
    return out
A = [[1]*4, [b(6,j) for j in J], [b(6,j)*Y[j] for j in J]]
assert det([row[:3] for row in A]) == -195
assert det(A+[[b(5,j) for j in J]]) == 420
assert all(sum(a*x for a,x in zip(row,v))==0 for row in A)
assert all(abs(F(x,32768)) < F(1,800) for x in v)
assert all(b(i,j)==0 for i in range(4) for j in J)
def c(j):
    return -F(1,2)-sum(b(i,j)*(Y[j]-Y[i])**2 for i in order)/38
assert all(c(j)==-F(799,2048) for j in J)
# Rebuild the whole action S/D. Common fixed weights outside J
# cancel, so their specific values are immaterial to the difference.
def action(sign,i,t):
    x = {j:F(1,8) for j in order}
    for j,a in zip(J,v):
        x[j] += sign*F(a,32768)
    assert sum(x[j] for j in order[4:12])==1
    total = -sum(x.values())/2
    for k,j in enumerate(order):
        for l in range(max(0,k-4),k):
            r = order[l]
            delta = Y[j]-Y[r]-(t if r==i and k>=8 else 0)
            total -= (1,-9,16,-8)[k-l-1]*x[j]*delta**2/38
    return total
def diff(i,t):
    return action(1,i,t)-action(-1,i,t)
def contrast(i):
    return diff(i,h)-diff(i,-h)
# A quadratic polynomial is fixed by three distinct samples.
for t in (-h,0,h):
    assert diff(6,t)==0
    assert diff(4,t)==t*(4*t-15)/38912
for i in (4,5,6,11):
    p = (1+abs(sin(D*float(contrast(i))/2)))/2
    print(i,contrast(i),f"{100*p:.9f}%")
for n in (-1,0,1):
    d = F(n,1000)
    Y[13] += d
    assert contrast(6)/contrast(4)==-F(6,5)*d
    Y[13] -= d
print("PASS")
