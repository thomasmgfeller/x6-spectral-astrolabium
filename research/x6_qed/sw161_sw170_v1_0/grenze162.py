"""Bound the W-only transition with exact rationals, no chip parameters inferred."""
from fractions import Fraction as Q
from math import factorial
import json

t=Q(426,1000)
err=Q(1,10**26)


def log_ratio(x):
    z=(x-1)/(x+1)
    assert 0<z<Q(3,5)
    # Atanh remainder below 2 z^151 / (151 (1-z^2)).
    return 2*sum(z**n/n for n in range(1,151,2))


def ex(x):
    assert abs(x)<2
    return sum(x**n/factorial(n) for n in range(51))


def area(x,j,p):
    lam=j/50
    left=1+lam-p
    right=p+lam
    a=log_ratio((1+lam)/left)
    b=log_ratio(right/lam)
    assert min(abs(x+t*a),abs(x-t*b))>err
    if x < -t*a:
        return -(1+lam)*t*a+t*p
    if x > t*b:
        return t*p-lam*t*b
    if x<=0:
        return (1+lam)*x+left*t*(ex(-x/t)-1)
    return -lam*x+right*t*(1-ex(-x/t))


def corners(j,p):
    out=[]
    for a in (Q('.4'),Q('.6')):
        for r in (Q('-.01525'),Q('.18475')):
            m=(area(r+a/2,j,p)-area(r-a/2,j,p))/a
            if p==Q('.5'):
                assert m-err>Q('.25')
            elif a==Q('.6'):
                assert m+err<Q('.25')
            out.append(dict(a=float(a),r=float(r),mean=round(float(m),12)))
    if p>Q(".5"):
        assert (area(Q(".38"),j,p)-area(Q("-.22"),j,p))/Q(".6")>Q(".25")+err
    return out


if __name__=='__main__':
    assert 8*2**51*10**28<factorial(51)
    print(json.dumps(dict(guarantee=corners(Q('10.315'),Q('.5')),
                          miss=corners(Q('10.316'),Q('.5000001'))),
                     sort_keys=True,indent=2))
