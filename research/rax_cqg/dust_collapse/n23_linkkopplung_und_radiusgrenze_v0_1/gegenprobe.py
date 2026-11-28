"""Zweitrechnung mit exakten Brüchen und separat eingeschlossenen Quadratwurzeln."""
from collections import Counter
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent/'vorarbeit'))
from uhrtest import add, mul, plus, sq, sub, wrap

SHIFT = wrap(F(-1))
WEIGHTS = (-8,16,-9,1)

def scale(c, interval):
    return mul(wrap(F(c)), interval)

def sqrt_outer(value):
    # Floor/ceil at 12 decimal places; no floating operations.
    grid = 10**12
    def lower(v):
        return isqrt((v.numerator*grid*grid)//v.denominator)
    return (F(lower(max(F(0),value[0])),grid), F(lower(value[1])+1,grid))

def shifted(values, weights):
    diffs=[sub(v,SHIFT) for v in values]
    linear=plus(scale(k,x) for k,x in zip(weights,diffs,strict=True))
    const=add(wrap(F(19)),plus(scale(k,sq(x)) for k,x in zip(weights,diffs,strict=True)))
    return linear,const

def decide(interval, data, probe):
    y0,y1,y2,y7=data
    lin,con=shifted((y0,y1,y2),(-8,16,-9))
    t=sub(interval,SHIFT)
    # Sum of the three layer weights is -1; recenter the quadratic at -1.
    rad=scale(-F(10**11,10**11-1),sub(sub(con,scale(2,mul(t,lin))),sq(t)))
    if rad[1]<0:
        return "D16"
    u=sub(interval,sqrt_outer(rad))
    u=(max(u[0],y2[0]),min(u[1],interval[1]))
    if u[0]>u[1]:
        return "Ordnung15"
    h,c=shifted((y1,y2,u,interval),WEIGHTS)
    b=(interval[0],y7[1])
    if h[0]*h[1]>0:
        quot=mul(c,(1/(2*h[1]),1/(2*h[0])))
        root=add(SHIFT,quot)
        b=(max(b[0],root[0]),min(b[1],root[1]))
        if b[0]>b[1]:
            return "Ordnung19"
    else:
        residual=sub(c,scale(2,mul(h,sub(b,SHIFT))))
        if residual[0]*residual[1]>0:
            return "D19"
    H,K=shifted((y2,u,interval,b),WEIGHTS)
    if H[0] <= -F(9,4):
        return None
    budget=1-H[0]
    if budget<=0:
        return "G21"
    y21=add(probe,(F(0),budget/17))
    # For d_i=Y21-Y_i, i=17,20: 9*(d17+d20)<=18*budget/17,
    # max(d17,d20)<=budget/9. The two discarded squared terms cost <=2*budget²/17.
    base=sub(K,scale(2,mul(H,sub(y21,SHIFT))))
    if base[0]-2*budget**2/17 > F(1,2):
        return "D21"
    return None

def verify(field):
    clocks=[tuple(map(F,v)) for v in field['clock_box']]
    data=[clocks[i] for i in (0,1,2,7)]
    probe=add(clocks[3],mul((F(15,32),F(17,32)),sub(clocks[7],clocks[3])))
    start,end=clocks[0][0],clocks[7][1]
    stack=[(start,end)]
    count=Counter()
    covered=F(0)
    while stack:
        a,b=stack.pop()
        reason=decide((a,b),data,probe)
        if reason is None:
            if b-a<F(1,10**8):
                raise ArithmeticError("Offene Zelle",a,b)
            u=(2*a+b)/3
            v=(a+2*b)/3
            stack.extend(((a,u),(u,v),(v,b)))
        else:
            count[reason]+=1
            covered+=b-a
    assert covered==end-start and count["D21"]>0
    return dict(sorted(count.items()))
