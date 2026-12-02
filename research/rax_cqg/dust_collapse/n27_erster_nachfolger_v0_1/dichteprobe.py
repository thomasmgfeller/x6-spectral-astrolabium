"""Finite projections and rational interval checks for the remaining mixed chains."""
from functools import lru_cache
from fractions import Fraction as F
from itertools import product
from math import floor, ceil, comb

from system_n25 import I, B, square


def projections(rows):
    """Exact outer projections of a rational polyhedron, allowing infinite endpoints."""
    def compress(entries):
        result = {}
        for a,b in entries:
            scale = next((abs(k) for k in a if k),None)
            if scale is None:
                if b>0:
                    return None
            else:
                key=tuple(k/scale for k in a)
                result[key]=max(result.get(key,b/scale),b/scale)
        return list(result.items())
    limits=[]
    for keep in range(3):
        perm=[i for i in range(3) if i!=keep]+[keep]
        active=[(tuple(a[i] for i in perm),b) for a,b in rows]
        for _ in range(2):
            pos=[(a,b) for a,b in active if a[0]>0]
            neg=[(a,b) for a,b in active if a[0]<0]
            reduced=[(a[1:],b) for a,b in active if a[0]==0]
            for (a,b),(v,h) in product(pos,neg):
                reduced.append((tuple(a[0]*u-v[0]*t for t,u in zip(a[1:],v[1:])),a[0]*h-v[0]*b))
            active=compress(reduced)
            if active is None:
                return None
        lower=max((b/a[0] for a,b in active if a[0]>0),default=None)
        upper=min((b/a[0] for a,b in active if a[0]<0),default=None)
        if lower is not None and upper is not None and lower>upper:
            return None
        limits.append((lower,upper))
    return limits


ZERO = (0,0,0)
NAMES = ("D_c","D_d","Uhr_c","Ordnung_a","Ordnung_x","Ordnung_v","Zeit_e","Zeit_c","Zeit_d",
         "Uhr_c_unten","Uhr_c_oben","Uhr_d_unten","Uhr_d_oben")

def linear(constant, coeffs):
    out={ZERO:I(constant) if not isinstance(constant,I) else constant}
    for j,k in enumerate(coeffs):
        if k:
            key=tuple(int(i==j) for i in range(3))
            out[key]=I(k)
    return out

def add(*parts):
    out={}
    for factor,pol in parts:
        for t,w in pol.items():
            out[t]=out.get(t,I())+factor*w
    return {t:w for t,w in out.items() if w.l or w.h}

def mul(p,q):
    out={}
    for t,w in p.items():
        for u,v in q.items():
            k=tuple(i+j for i,j in zip(t,u))
            out[k]=out.get(k,I())+w*v
    return out

def polynomials(rows,c,d,y):
    x=linear(0,(0,1,0)); v=linear(0,(0,0,1)); xv=add((1,x),(1,v))
    def incoming_profile(row,shift):
        # For i=b the constant s-Y_i vanishes identically.
        h=I(); value=I(19); ksum=0
        for i,k in row.items():
            if i>B:
                continue
            diff=I() if i==B else y[B]-y[i]
            h+=k*diff
            value+=k*square(diff)
            ksum+=k
        density=add((1,linear(value,(0,0,0))),(2*h,shift),(ksum,mul(shift,shift)))
        moment=add((1,linear(h,(0,0,0))),(ksum,shift))
        return density,moment
    dc,mc=incoming_profile(c,linear(0,(1,1,0)))
    dd,_=incoming_profile(d,linear(0,(1,1,1)))
    return [add((1,dc),(1,mul(x,x))),add((1,dd),(-9,mul(xv,xv)),(1,mul(v,v))),
            add((9,mul(xv,add((1,mc),(1,x)))),(-1,mul(x,v)))] + [linear(-b,a) for a,b in rows]

def mono_coeff(n,m,i,lo,hi):
    # Coefficient of N(t)^m D(t)^(n-m) in the Bernstein basis.
    # z=N/D. For an infinite upper endpoint use N=lo*(1-t)+t, D=1-t.
    right=1 if hi is None else hi
    dr=0 if hi is None else 1
    return sum(F(comb(m,j)*comb(n-m,i-j),comb(n,i))*lo**(m-j)*right**j*dr**(i-j)
               for j in range(max(0,i-n+m),min(m,i)+1))

GRID=10**10

@lru_cache(None)
def indices(shape):
    return tuple(product(*(range(n+1) for n in shape)))

def bernstein(pol,bounds):
    pol=pol or {ZERO:I()}
    degrees=tuple(max(t[j] for t in pol) for j in range(3))
    idx=indices(degrees)
    data=[]
    for k in idx:
        coefficient=I()
        for t,v in pol.items():
            factor=F(1)
            for j,(l,h) in enumerate(bounds):
                factor*=mono_coeff(degrees[j],t[j],k[j],l,h)
            coefficient+=factor*v
        data.append((floor(GRID*coefficient.l),ceil(GRID*coefficient.h)))
    return degrees,data

def reject(polys,open_face):
    for j,(shape,tab) in enumerate(polys):
        signs=(-1,1) if j<3 else (-1,)
        for sign in signs:
            lo=[l if sign==1 else -h for l,h in tab]
            if min(lo)>0:
                return NAMES[j]
            if min(lo)>=0 and open_face is not None and all(b>0 for k,b in zip(indices(shape),lo) if k[open_face]==0):
                return NAMES[j]
    return None

@lru_cache(None)
def lines(shape,axis):
    idx=indices(shape);which={t:i for i,t in enumerate(idx)}
    groups=[]
    for key in idx:
        if key[axis]==0:
            groups.append(tuple(which[tuple(j if k==axis else key[k] for k in range(3))]
                            for j in range(shape[axis]+1)))
    return groups

def split(table,axis):
    shape,values=table
    if shape[axis]==0:
        return table,table
    a=list(values); b=list(values)
    for group in lines(shape,axis):
        row=[values[i] for i in group]
        for depth in range(len(group)):
            a[group[depth]]=row[0]
            b[group[-depth-1]]=row[-1]
            row=[((u[0]+v[0])//2,(u[1]+v[1]+1)//2) for u,v in zip(row,row[1:])]
    return (shape,a),(shape,b)

def certify(tables,depth,open_face):
    reason=reject(tables,open_face)
    if reason:
        return reason
    if depth==12:
        return None
    axis=depth%3
    both=[split(table,axis) for table in tables]
    left=certify([a for a,b in both],depth+1,None if open_face==axis else open_face)
    if left is None:
        return None
    right=certify([b for a,b in both],depth+1,open_face)
    if right is None:
        return None
    return [left,right]

def check_bernstein_point(bounds,tables,rows,c,d,clocks):
    # Compare two interior points against the original, unexpanded field rows.
    for fractions in ((F(1,3),F(1,2),F(2,3)),(F(3,4),F(1,4),F(1,2))):
        abc=[l+t/(1-t) if h is None else l+(h-l)*t for (l,h),t in zip(bounds,fractions)]
        a,x,v=abc
        times=[q.mid() for q in clocks]
        times.extend([times[B]+a,times[B]+a+x,times[B]+a+x+v])
        densities=[19+sum(k*(times[j]-times[i])**2 for i,k in row.items()) for j,row in ((26,c),(27,d))]
        m=sum(k*(times[26]-times[i]) for i,k in c.items())
        direct=densities+[9*(x+v)*m-x*v]+[sum(i*j for i,j in zip(coeff,abc))-b for coeff,b in rows]
        for value,(shape,table) in zip(direct,tables,strict=True):
            low=high=F(0)
            for idx,(l,h) in zip(indices(shape),table,strict=True):
                weight=F(1,GRID)
                for n,i,t in zip(shape,idx,fractions):
                    weight*=comb(n,i)*t**i*(1-t)**(n-i)
                low+=weight*l
                high+=weight*h
            for (_,h),t,n in zip(bounds,fractions,shape):
                if h is None:
                    value*=(1-t)**n
            assert low<=value<=high

def probe(rows,c,d,clocks):
    bounds=projections(rows)
    assert bounds is not None and all(l is not None and l>=0 for l,h in bounds)
    infinity=[j for j,(l,h) in enumerate(bounds) if h is None]
    assert len(infinity)<=1
    tables=[bernstein(p,bounds) for p in polynomials(rows,c,d,clocks)]
    check_bernstein_point(bounds,tables,rows,c,d,clocks)
    witness=certify(tables,0,infinity[0] if infinity else None)
    return dict(Projektion=[[str(l),None if h is None else str(h)] for l,h in bounds],
                Status="AUSGESCHLOSSEN" if witness is not None else "OFFEN",Zeuge=witness)
