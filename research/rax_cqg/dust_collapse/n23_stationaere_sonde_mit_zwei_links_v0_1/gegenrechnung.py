"""Zweite frühe Überdeckung mit Brüchen, verschobenem Ursprung und Drittelzellen."""
from collections import Counter
from fractions import Fraction as F
from math import isqrt
from brueche import I

K=(-8,16,-9,1)
def shifted(vals,k):
    z=[v+1 for v in vals]
    return (sum((n*v for n,v in zip(k,z,strict=True)),I()),
            19+sum((n*square(v) for n,v in zip(k,z,strict=True)),I()))

def square(v):
    return I(0 if v.l<=0<=v.h else min(v.l*v.l,v.h*v.h),v.mag()**2)

def root(v):
    g=10**12
    def low(x):
        return isqrt((x.numerator*g*g)//x.denominator)
    return I(F(low(max(0,v.l)),g),F(low(v.h)+1,g))

def decide(a,y,t):
    h0,k0=shifted([y[i] for i in (0,1,2)],(-8,16,-9))
    v=a+1
    disc=(square(v)+2*h0*v-k0)*F(10**11,10**11-1)
    if disc.h<0:
        return 'D16'
    u=a-root(disc)
    lo=max(y[2].l,u.l);hi=min(a.h,u.h)
    if hi<lo:
        return 'Ordnung15'
    u=I(lo,hi)
    h,d=shifted((y[1],y[2],u,a),K)
    b=I(a.l,y[7].h)
    if h.l*h.h>0:
        tmp=d/(2*h)-1
        lo=max(b.l,tmp.l); hi=min(b.h,tmp.h)
        if hi<lo:
            return 'Ordnung19'
        b=I(lo,hi)
    else:
        residual=d-2*h*(b+1)
        if residual.l*residual.h>0:
            return 'D19'
    # H + 3(Y21-Y19) >= max(H, H + 3(t-Y19)).
    # Evaluate the two alternatives directly, collecting the shared Y19.
    core=-8*y[2]+16*u-9*a
    coeff=max((core+b).l,(core-2*b+3*t).l)
    if b.l>-1 and h.l>F(1,4) and coeff>F(1,4):
        return 'Positiv'
    return None

def verify(field,scale):
    y,w=([I(*ab) for ab in field[k]] for k in ('clock_box','weight_box'))
    t=y[3]+I(F(15,32),F(17,32))*(y[7]-y[3])
    start,end=y[0].l,y[7].h
    stack=[(start,end)]
    length=F(0);counts=Counter()
    while stack:
        l,r=stack.pop()
        label=decide(I(l,r),y,t)
        if label is None:
            if r-l<F(1,10**8):
                raise ArithmeticError('Drittelzelle offen',l,r)
            p=(2*l+r)/3; q=(l+2*r)/3
            stack.extend(((l,p),(p,q),(q,r)))
        else:
            counts[label]+=1
            length+=r-l
    assert length==end-start and counts['Positiv']>0
    # Collect the collar current into intercept and slope.
    def affine(coeff):
        return (sum((c*w[j]*y[j] for j,c in coeff),I()),
                -sum((c*w[j] for j,c in coeff),I()))
    b,db=affine([(7,16),(8,-8)])
    f,df=affine([(7,1),(8,-9),(9,16),(10,-8)])
    assert db.h<0 and df.l>0
    bound=2*(b+db*t.h)+(f+df*t.l)+3*(f-df)
    assert bound.l>F(1,256*scale)
    return {'Blaetter':dict(sorted(counts.items())),'Kragen_Untergrenze':str(bound.l)}
