# SPDX-License-Identifier: Apache-2.0
"""Auslese aus der Vergangenheit von 10 und der Zeit an 10 bei gegebener Steifigkeit."""
import sys, json
from pathlib import Path
from fractions import Fraction as Q
from functools import lru_cache
HERE=Path(__file__).resolve().parent
BASE=HERE.parent/'vorstudie'
sys.path.insert(0,str(BASE/'t3'))
from path import S,ref,Model,raw
from math import floor,ceil
from dataclasses import dataclass

@dataclass(frozen=True)
class I:
    a: Q
    b: Q
    def __post_init__(self):
        assert self.a<=self.b and isinstance(self.a,Q) and isinstance(self.b,Q)
    def __neg__(self):return I(-self.b,-self.a)
    def __add__(self,y):
        y=const(y)
        return I(self.a+y.a,self.b+y.b)
    __radd__=__add__
    def __sub__(self,y):return self+(-y)
    def __rsub__(self,y):return -self+y
    def __mul__(self,y):
        y=const(y)
        v=[x*z for x in (self.a,self.b)for z in (y.a,y.b)]
        return I(min(v),max(v))
    __rmul__=__mul__
    def __truediv__(self,y):
        y=const(y)
        assert y.a>0
        return self*I(1/y.b,1/y.a)
    def result(self):
        return [floor(self.a*10**35),ceil(self.b*10**35),
                '+' if self.a>0 else '-' if self.b<0 else '?']
def const(x):return x if isinstance(x,I) else I(Q(x),Q(x))
def cell(x,e):
    assert e>=0
    return I(Q(x)-e,Q(x)+e)

@lru_cache(None)
def mask():
    graphs=[]
    for n in (25,26):
        q=Model(n)
        E=tuple((a,j,c) for a,j,c in q.r if j in (8,9,10))
        assert all(j in (8,9,10) for a,j,c in q.r if a in (8,9,10))
        sensors=sorted({a for a,j,c in E}|{8,9,10})
        assert all((i,10) in q.E for i in sensors if i!=10)
        graphs.append((E,tuple(sensors)))
    assert graphs[0]==graphs[1] and len(sensors)==14
    return graphs[0]

def lesen(times,kappa):
    # Die Eingabe besteht ausschliesslich aus 14 Zeitintervallen und κ.
    links,nodes=mask()
    t=dict(zip(nodes,times,strict=True))
    h=const(S)/kappa
    g={(a,j):c*(t[j]-t[a]) for a,j,c in links}
    E={j:19+sum(g[a,l]*(t[l]-t[a])for a,l,c in links if l==j) for j in (8,9,10)}
    w={};diags=[]
    for i in (10,9,8):
        diag=1-h*sum(v for (a,j),v in g.items()if j==i)
        diags.append(diag)
        # Summe der Zeilen i bis 10. Die inneren gerichteten Beiträge heben sich auf.
        rhs=S*(t[i]-t[i-1])-h*(S*E[i]*Q(1,2))
        for j in range(i+1,11):
            rhs+=h*w[j]*sum(v for (a,l),v in g.items()if l==j and a not in range(i,j))
        w[i]=rhs/diag
    return w,diags

def rounded(x,r,d):
    s=10**d;y=Q(round(x*s),s);e=Q(1,2*s)
    assert abs(x-y)+r<e,(x,r,d)
    return cell(y,e)

def cases():
    for k,(u,_,r) in sorted(ref().items()):
        yield k,u['n'],list(map(Q,u['X'][3])),Q(u['params'][0]),r,r if u['group'] in ('Fix','Time') else Q(0)
    z=json.loads((HERE.parent/'gegenprobe'/'contrast.json').read_text())
    for k,u in sorted(z.items()):
        yield k,u['n'],list(map(Q,u['X'][2])),Q(u['p'][0]),Q(u['radius']),Q(0)
def run():
    nodes=mask()[1];results={}
    # Standardisierte Kombinationen, Nachkommastellen der Zeiten und der Steifigkeit.
    configs=([(d,d) for d in range(8,21)]+[(17,k) for k in [None,3,6,9,12,15]]+
             [(19,k) for k in [12,13,14,15,16,17,18]]+
             [(20,k) for k in [None,6,9,12,13,14,15,16,17,18,19]])
    assert len(configs)==len(set(configs))
    tallies={}
    min_d=Q(1);max_d=Q(1)
    for name,n,x,kappa,r,kr in cases():
        obs=[x[i]for i in nodes]
        # Vorzeichen und Zustände werden erst nach der jeweiligen Auslese verglichen.
        zero,diags=lesen([cell(t,r)for t in obs],cell(kappa,kr))
        for i,v in zero.items():
            assert v.a<=x[n+i]<=v.b and v.b-v.a<Q('1e-33')
        D=x[n+9]-x[n+8];assert abs(D)>2*r
        row={}
        for d,k in configs:
            tag=f'{d}/'+(str(k)if k is not None else 'frei')
            tm=[rounded(t,r,d) for t in obs]
            ka=rounded(kappa,kr,k)if k is not None else I(Q(50),Q(160))
            w,diags=lesen(tm,ka)
            min_d=min(min_d,*(v.a for v in diags));max_d=max(max_d,*(v.b for v in diags))
            interval=w[9]-w[8]
            res=interval.result();s=res[-1]
            assert interval.a<=D-2*r<D+2*r<=interval.b
            assert s=='?' or (s=='+')==(D>0)
            row[tag]=res
            bucket='C'if name.startswith('C')else '51'
            t=tallies.setdefault(tag,{'C':0,'51':0})
            t[bucket]+=int(s!='?')
        results[name]=row
    assert len(results)==55
    return dict(W=2051,events=nodes,unit='1e-35',counts=tallies,
       diagonal_1e_minus6=[floor(min_d*10**6),ceil(max_d*10**6)],cases=results)
if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions erforderlich.')
    if sys.argv[1:]==['--lesen']:
        z=json.load(sys.stdin,parse_float=str)
        ts=[cell(Q(a),Q(z['zeitfehler'])) for a in z['zeiten']]
        weights,diags=lesen(ts,cell(Q(z['kappa']),Q(z['kappafehler'])))
        print(raw(dict(events=mask()[1],D_1e_minus35=(weights[9]-weights[8]).result())))
    else:
        r=run()
        print(r['counts'],r['diagonal_1e_minus6'])
        f=HERE/'kette.json'
        if sys.argv[1:]==['--generate']:f.write_text(raw(r))
        assert f.read_bytes()==raw(r).encode()
        print('PASS 14 Zeitmarken, 51 Geschichten und 4 neue Gegenbeispiele')
