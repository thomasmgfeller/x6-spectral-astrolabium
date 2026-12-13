"""Archived free rows on an extended strict order; all enclosures are rational."""
from fractions import Fraction as F
from math import isqrt
import json
from pathlib import Path
from quellen.brueche import I
from quellen.n23_modell import COLLAR, DEVICE, FREE, POS, ZERO

ROOT = Path(__file__).resolve().parent
A,B = 23,24
LAYERS=(1,-9,16,-8)
FREE25=(*FREE,A,B)
POS25=(*POS,A,B)


def inputs():
    def read(name):
        return json.loads((ROOT/'quellen'/name).read_bytes())
    n22,n23=read('N22.json'),read('N23.json')
    graph=set(map(tuple,n22['relation']))
    graph.update((i,22) for i in n23['Vergangenheit_22'])
    graph.update((22,j) for j in n23['Zukunft_22'])
    data=read('PR437_Restfaelle.json')
    return graph,n22,n23,{s:data[s]['Verbleibend'] for s in ('heavy','light')}


def extended(graph,case):
    return (graph | {(i,A) for i in case['P']} | {(A,j) for j in case['U']}
            | {(i,B) for i in case['Q']} | {(A,B)})


def kernel(graph,width):
    assert all(i!=j for i,j in graph)
    assert all((i,k) in graph for i,j in graph for h,k in graph if j==h)
    result={}
    size=1+max(max(pair) for pair in graph)
    for i,j in sorted(graph):
        depth=sum((i,m) in graph and (m,j) in graph for m in range(size))
        value=I(LAYERS[depth] if depth<len(LAYERS) else 0)
        if (i,j) in DEVICE:
            value-=F(1,10**11)
        if (i,j) in [(22,21),(22,7)]:
            value+= (100 if j==21 else -F(89,8)) + I(-width,width)
        if value.l or value.h:
            result[i,j]=value
    return result


def square(x):
    return I(0 if x.l<=0<=x.h else min(x.l*x.l,x.h*x.h),x.mag()**2)


def sqrt_box(x):
    assert x.h>=0
    grid=10**15
    def lower(v):
        return F(isqrt((max(v,0)*grid**2)//1),grid)
    return I(lower(x.l),lower(x.h)+F(1,grid))


def intersection(x,y):
    if max(x.l,y.l)>min(x.h,y.h):
        return None
    return I(max(x.l,y.l),min(x.h,y.h))


def quadratic_roots(K,M,C):
    """Roots of K*x^2-2*M*x+C. None denotes no finite enclosure obtained."""
    assert K.l==K.h
    if K.l==0:
        if M.l<=0<=M.h:
            if M.l==M.h==0 and not C.l<=0<=C.h:
                return []
            return None
        return [C/(2*M)]
    disc=square(M)-K*C
    if disc.h<0:
        return []
    r=sqrt_box(disc)
    return [(M-r)/K,(M+r)/K]


def terminal_roots(y,edges,origin):
    terms=[(k,y[i]-origin) for (i,j),k in edges.items() if j==B and i!=A]
    n=sum((k for k,_ in terms),I())
    link=edges.get((A,B),I())
    m=sum((k*v for k,v in terms),I())
    c=19+sum((k*square(v) for k,v in terms),I())
    roots=quadratic_roots(link*n,link*m,(n+link)*c-square(m))
    return None if roots is None else [v+origin for v in roots]


def first_times(y,edges,p,origin=0):
    terms=[(k,y[i]-origin) for (i,j),k in edges.items() if j==A]
    K=sum((k for k,_ in terms),I())
    assert K.l==K.h
    M=sum((k*v for k,v in terms),I())
    C=19+sum((k*square(v) for k,v in terms),I())
    roots=quadratic_roots(K,M,C)
    if roots is None:
        return None
    return [r+origin for r in roots if r.h+origin>max(y[i].l for i in p)]


def clock_box(n22,n23,side,case,edges,delta,fix_collar=True):
    row=n23['Randpraeparationen'][side]['Zwei_Links_Parameterrechteck']
    y=[I(F(lo)-delta,F(hi)+delta) for lo,hi in row['rohe_Uhren']]
    if fix_collar:
        for i in COLLAR:
            y[i]=intersection(y[i],I(*n22[side]['clock_box'][i]))
            assert y[i] is not None
    p=case['P']
    initial=first_times(y,edges,p)
    if initial is None:
        lower=max(y[i].l for i in p)
        initial=terminal_roots(y,edges,lower)
        if initial is None:
            if not case['U']:
                return None
            upper=min(y[i].h for i in case['U'])
            initial=[I(lower,upper)] if lower<upper else []
    possible=[]
    for bound in initial:
        refined_roots=first_times(y,edges,p,bound.mid())
        for refined in [bound] if refined_roots is None else refined_roots:
            t=intersection(bound,refined)
            if t is None or t.h<=max(y[i].l for i in p):
                continue
            if fix_collar and delta==F(1,128):
                lower=max(t.l, max(y[i].l for i in p))
                upper=min([t.h]+[y[i].h for i in case['U']])
                if upper<lower:
                    continue
                t=I(lower,upper)
            ys=y+[t]
            terms=[(k,ys[i]) for (i,j),k in edges.items() if j==B]
            total=sum((k for k,v in terms),I())
            assert total.l==total.h and total.l!=0
            s=sum((k*v for k,v in terms),I())/total
            if s.h>max(ys[i].l for i in [A]+case['Q']) and all(t.l<y[i].h for i in case['U']):
                possible.append(ys+[s])
    return possible


def clock_columns(edges,clocks):
    zero=[I() for _ in range(25)]
    rows={i:zero.copy() for i in FREE25}
    for (i,j),k in edges.items():
        coeff=k*(clocks[j]-clocks[i])
        if i in rows:
            rows[i][j]+=coeff
        if j in rows:
            rows[j][j]-=coeff
    return rows
