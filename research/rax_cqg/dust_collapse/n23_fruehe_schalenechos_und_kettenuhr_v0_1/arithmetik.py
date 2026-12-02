"""Nach aussen gerundete Wurzeln rationaler Zahlen."""
from fractions import Fraction as F
from functools import lru_cache
from math import isqrt

SCALE=10**14

@lru_cache(maxsize=150000)
def root(x,power):
    x=F(x)
    assert x>=0 and power in (2,3)
    a=(x.numerator*SCALE**power)//x.denominator
    if power==2:
        n=isqrt(a)
    elif a==0:
        n=0
    else:
        n=1<<((a.bit_length()+2)//3)
        while True:
            nxt=(2*n+a//(n*n))//3
            if nxt>=n:break
            n=nxt
    assert n**power<=a<(n+1)**power
    lo=F(n,SCALE)
    return lo,lo if lo**power==x else F(n+1,SCALE)

STAR=tuple(F(5,6)*z for z in root(F(5),2))

def pack(pair):
    return list(map(str,pair))

def bounds(lo,hi):
    assert 0<lo<=hi
    return {'Intervall':pack((lo,hi)),'Schaetzer':str(2*lo*hi/(lo+hi)),
            'relativer_Fehler_hoechstens':str((hi-lo)/(hi+lo))}
