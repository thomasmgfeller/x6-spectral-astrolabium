"""QQ factor source, exact sparse re-expansion and natural interval extension."""
from fractions import Fraction as Q
from math import gcd, lcm
import json, sys
from pathlib import Path
from collections import Counter

LIMIT=200000
def fmt(x):
    return f'{x.numerator}/{x.denominator}'
def check(a):
    if len(a)>LIMIT: raise OverflowError('term budget')
def polynomial(terms,d):
    r={}
    for e,c in terms:
        assert len(e)==d and all(type(i) is int and i>=0 for i in e)
        assert tuple(e) not in r and Q(c) and fmt(Q(c))==c
        r[tuple(e)]=Q(c)
        check(r)
    assert export(r)==terms
    return r
def export(r):
    check(r)
    return [[list(e),fmt(r[e])] for e in sorted(r)]
def pack(T):
    assert T and any(T[-1][0])
    assert len(T)<=LIMIT
    L=lcm(*(Q(c).denominator for e,c in T))
    nums=[int(Q(c)*L) for e,c in T]
    s=Q(gcd(*nums)*(1 if nums[-1]>0 else -1),L)
    key=tuple((tuple(e),int(Q(c)/s)) for e,c in T)
    return s,key
def norm(f,data,g,raw):
    gamma=Q(g)
    assert gamma and fmt(gamma)==g and raw
    records=[]; mult=Counter()
    for T,m in raw:
        assert type(m) is int and m>0
        polynomial(T,len(data['names']))
        s,key=pack(T)
        prim=[[list(e),fmt(Q(v))] for e,v in key]
        records.append(dict(terms=T,m=m,content=fmt(s),primitive=prim))
        mult[key]+=m
        gamma*=s**m
    factors=[dict(terms=[[list(e),fmt(Q(v))] for e,v in key],m=mult[key]) for key in sorted(mult)]
    return dict(family=f,names=data['names'],ref=data['ref'],raw_gamma=g,raw=records,gamma=fmt(gamma),factors=factors)
def factor(f,data):
    import sympy as sp
    names=data['names']
    X=tuple(sp.Symbol(n) for n in names)
    coeffs=polynomial(data['terms'],len(X))
    assert len(coeffs)==48 and len(set(X))==len(X)=={'N25':46,'N26':48}[f]
    p=sp.Poly.from_dict(coeffs,*X,domain=sp.QQ)
    assert p.gens==X and p.domain==sp.QQ
    g,raw=sp.polys.polytools.factor_list(p,*X,domain=sp.QQ,polys=True)
    def get(poly,m):
        assert poly.gens==X and poly.domain==sp.QQ and int(m)==m
        a={}
        for e,c in poly.terms():
            a[e]=Q(int(c.p),int(c.q));check(a)
        return export(a),int(m)
    return norm(f,data,fmt(Q(int(g.p),int(g.q))),[get(poly,m) for poly,m in raw])
def multiply(a,b):
    p={}
    for i,u in a.items():
        for j,v in b.items():
            e=tuple(x+y for x,y in zip(i,j,strict=True))
            value=p.get(e,0)+u*v
            if value:p[e]=value
            else:p.pop(e,None)
            check(p)
    return p
def symbol(f,data,src):
    assert norm(f,data,src['raw_gamma'],[(a['terms'],a['m']) for a in src['raw']])==src
    d=len(data['names'])
    p={(0,)*d:Q(src['gamma'])}; log=[]
    for j,F in enumerate(src['factors']):
        b=polynomial(F['terms'],d)
        for n in range(1,F['m']+1):
            p=multiply(p,b)
            log.append(dict(j=j,power=n,terms=export(p)))
    assert p==polynomial(data['terms'],d)
    return dict(family=f,names=data['names'],ref=data['ref'],gamma=src['gamma'],factors=src['factors'],products=log,terms=export(p),status='PASS')
def ipow(I,n):
    x,y=I
    assert type(n) is int and n>0 and x<=y
    a=x**n;b=y**n
    return (Q(0) if n%2==0 and x<=0<=y else min(a,b),max(a,b))
def mul(I,J):
    L=[x*y for x in I for y in J]
    return min(L),max(L)
def dump(I):
    return [fmt(x) for x in I]
def verdict(I):
    a,b=I
    if a>b:raise ValueError('invalid interval')
    if a>0 or b<0:return 'RANK_6'
    if a==b==0:return 'ZERO_WITNESS'
    return 'OPEN'
def interval(f,data,src):
    assert src['family']==f and src['names']==data['names'] and src['ref']==data['ref']
    entries=[]
    for C in data['cases']:
        box=[tuple(map(Q,t)) for t in C['box']]
        assert len(box)==len(data['names']) and all(a<=b for a,b in box)
        g=(Q(src['gamma']),)*2
        obj={k:C[k] for k in ('id','state_hash','old')}
        obj.update(start=dump(g),factors=[],zero=[])
        for j,F in enumerate(src['factors']):
            accum=(Q(0),Q(0))
            trace=[]
            for index,(e,c) in enumerate(F['terms']):
                p=(Q(c),)*2
                steps=[]
                for i,n in enumerate(e):
                    if n:
                        v=ipow(box[i],n)
                        p=mul(p,v)
                        steps.append(dict(i=i,n=n,base=dump(box[i]),pow=dump(v),prod=dump(p)))
                accum=(accum[0]+p[0],accum[1]+p[1])
                trace.append(dict(index=index,coef=c,powers=steps,value=dump(p),sum=dump(accum)))
            v=ipow(accum,F['m'])
            g=mul(g,v)
            obj['factors'].append(dict(j=j,terms=trace,range=dump(accum),m=F['m'],pow=dump(v),prod=dump(g)))
            if accum[0]<=0<=accum[1]:obj['zero'].append(j)
        obj.update(result=dump(g),verdict=verdict(g))
        entries.append(obj)
    return dict(family=f,ref=data['ref'],cases=entries,status='PASS')
def controls():
    assert ipow((Q(-3),Q(2)),2)==(0,9)
    assert ipow((Q(-3),Q(-1)),2)==(1,9)
    assert ipow((Q(-3),Q(2)),3)==(-27,8)
    assert mul((Q(-3),Q(2)),(Q(-2),Q(1)))==(-4,6)
    assert [verdict(x) for x in [(1,2),(-3,-2),(-2,0),(0,0),(0,1),(-1,1)]]==['RANK_6','RANK_6','OPEN','ZERO_WITNESS','OPEN','OPEN']
    raw=[([[[0],'1/3'],[[1],'-2/3']],2),([[[0],'-1/1'],[[1],'2/1']],1)]
    ex=norm('T',{'names':['x'],'ref':'test'},'-3/1',raw)
    assert ex['gamma']=='-1/3' and len(ex['factors'])==1 and ex['factors'][0]['m']==3
    assert multiply({(0,):Q(1),(1,):Q(1)},{(0,):Q(1),(1,):Q(-1)})=={(0,):Q(1),(2,):Q(-1)}
    return dict(status='PASS',tests=['odd/even powers','cross product','six verdicts','signed content and merging','cancellation'])
if __name__=='__main__':
    assert __debug__
    if sys.argv[1]=='controls': out=controls()
    else:
        op,f=sys.argv[1:]
        data=json.loads(Path('eingang/Daten.json').read_text())['families'][f]
        if op=='factor':out=factor(f,data)
        else:out={'interval':interval,'symbol':symbol}[op](f,data,json.loads(Path('Arbeit/Faktor_'+f+'.json').read_text()))
    print(json.dumps(out,sort_keys=True,ensure_ascii=False,separators=(',',':')))
