# SPDX-License-Identifier: Apache-2.0
"""Separate N139–148 checks via series inversion and delay histories."""
from fractions import Fraction as F
from itertools import permutations

def mul(p, q, length):
    res = [F(0)]*length
    for i, a in enumerate(p[:length]):
        for j, b in enumerate(q[:length-i]):
            res[i+j] += a*b
    return res

def filters(row):
    # D is normalized. Newton doubling computes D^(-1) modulo x^8.
    d = [F(t,128) for t in row+row[-2::-1]]
    b = [1/d[0]]
    for size in (2,4,8):
        err = [-x for x in mul(d,b,size)]
        err[0] += 2
        b = mul(b,err,size)
    assert mul(d,b,8) == [1]+[0]*7
    b = b[:7]
    c = mul(d,b,15)
    c[0] -= 1
    assert not any(c[:7]) and all(c[7:])
    return b, c, mul(d,c,23)

def check(row, p, bits=0, original=False):
    b,c,v = filters(row)
    error = {}
    z = [F(0)]*2
    sent = {(1,-3):F(1)}
    income = [F(0)]*2
    paid = F(0)
    for j in range(32):
        def apply(k):
            return p*(k[j] if j<len(k) else 0)
        def residual(k):
            return sum(k[i]*error.get(j-i,0) for i in range(7,len(k)))
        x = apply(b) + residual(c)
        u = apply(c) + residual(v)
        if j+4 < 32: assert abs(x)<=F(1,16)
        if bits:
            error[j] = F(round(x*2**bits),2**bits)-x
        ratios = []
        for i in range(2):
            r = sent.get((1-i,j-3),F(0))
            sent[i,j] = (3*r-4*z[i])/5
            h = (3*z[i]+4*r)/5
            if j==7:
                ratios.append(1024*h*h)
            factor = F(3,5) if original and u else 1/(F(1)+1024*u*u)
            z[i] = h*factor
            income[i] += (1-factor)*(1+factor)*h*h/2
        if j==7 and not bits and not original and p==F(1,5000) and row == plus:
            print('j=7 lim g/u²',*ratios)
        flight = sum(x*x for (i,k),x in sent.items() if j-3<k<=j)
        assert 2*sum(income)+flight+sum(x*x for x in z)==1
        assert abs(u)<=1
        bad = ''.join('AB'[i] for i,g in enumerate(income) if g<paid+u*u)
        if bad:
            return j, bad
        paid += u*u
    if original:
        return tuple(2*int(n*paid) for n in (256,128))
    return 32,'ok'

plus = [-73240,-154481,80682,-8261,310600]
minus = [219720,-136431,82980,-14105,318216]
OK = (32,'ok')
for label,a,exact,rounded in (
        ('+',F(1,5000),(12,'A'),(8,'AB')),
        ('+',F(1,4096),(10,'A'),(8,'AB')),
        ('+',F(1,16384),OK,(9,'AB')),
        ('+',F(0),OK,OK),
        ('-',F(1,5000),OK,OK),
        ('-',F(49,500),OK,OK),
        ('-',F(1,16384),OK,(28,'B')),
        ('-',F(0),OK,OK)):
    d = plus if label=='+' else minus
    obs = check(d,a),check(d,a,20)
    assert obs == (exact,rounded)
    print(label,a,*obs)
for bits,expected in [(0,(6,2)),(24,(98,48))]:
    marks = check(plus,F(1,16384),bits,True)
    assert marks == expected
    print('N137',bits,marks)

assert check(plus,F(1,5000),0,True)==(10,"A")
assert check(minus,F(49,500),0,True)==(9,"B")
print("N138 old switch +1/5000 A10 | -49/500 B9")

def invariant_ideals(order):
    group = [p for p in permutations(range(3)) if
             {(p[i],p[j]) for i,j in order}==order]
    assert len(group)==2
    ideals = [{i for i in range(3) if m & (1<<i)} for m in range(8)]
    ideals = [s for s in ideals if all(b not in s or a in s for a,b in order)]
    fixed = [s for s in ideals if all({p[i] for i in s}==s for p in group)]
    return ideals,fixed

for r,a,b in permutations(range(3)):
    ideals,fixed = invariant_ideals({(r,a),(r,b)})
    assert len(ideals)==5 and len(fixed)==3
    assert all((a in s)==(b in s) for s in fixed)
    assert {r,a} in ideals and {r,b} in ideals
print('N146 relabelings 6 | ideals 5 | fixed 3 | fixed with one tip 0')
print('PASS Kontrolle | first deficits, N137, fork symmetry')
