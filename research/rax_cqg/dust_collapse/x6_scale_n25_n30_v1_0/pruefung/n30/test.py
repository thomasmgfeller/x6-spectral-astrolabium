from fractions import Fraction as Q
from decimal import Decimal,getcontext
if not __debug__: raise SystemExit('Run without optimization')
getcontext().prec=40
def square(m,a,b):
    assert min(a,b)>2*m>=0
    return (1-2*m/a)/(1-2*m/b)
def show(x):
    return (Decimal(x.numerator)/Decimal(x.denominator)).sqrt()
print('M | Schwarzschild | absolute | first order | half gaps | separated absolute and first order at .001 then .01')
for m in map(Q,['0','1/4','1','4']):
    r=square(m,10,20)
    assert square(m,10,15)*square(m,15,20)==r==square(7*m,70,140)
    assert r*square(m,20,10)==1
    first=1-m/20
    assert (r==1)==(m==0) and r<=first**2
    rivals=[Q(1),first]
    separated=[int((a-2*e)**2>r and a>2*e) for e in (Q(1,1000),Q(1,100)) for a in rivals]
    print(m,f'{show(r):.9f}',1,first,*[f'{(show(a*a)-show(r))/2:.9f}' for a in rivals],separated)
print('PASS | static exterior controls only | P3 HOLD')
