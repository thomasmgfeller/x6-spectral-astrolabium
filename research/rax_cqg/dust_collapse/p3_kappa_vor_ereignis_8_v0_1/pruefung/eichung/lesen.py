# SPDX-License-Identifier: Apache-2.0
"""Eichung ohne Eingabe der Ordnung, des Materials oder des Zielzustands."""
import sys,json
from pathlib import Path
from fractions import Fraction as Q
from functools import lru_cache
from math import floor,ceil
# Einzige lokale Quelle ist die geprüfte, fallunabhängige Modellstruktur.
PARAM=json.loads(Path(__file__).with_name('struktur.json').read_text())
K=PARAM['K'];S=Q(PARAM['s']);Z=tuple(PARAM['Z']);TAU=tuple(map(Q,PARAM['tau']))
from dataclasses import dataclass
PRE=(0,1,2,3,4,5,6,7,11,12,13,14,15,16,17,18,19,20,22)
TIMES=PRE[3:]
WEIGHTS=(4,11,12,13,14,16,18,19)
ROWS=(4,11,12,13,14,15,16,17,18,19,22)
GROUP=(8,9,10,21,23)
FIX=Q(1,2**20)
BIN=10**52
def roundout(x):
    return Box(Q(floor(x.a*BIN),BIN),Q(ceil(x.b*BIN),BIN))
@dataclass(frozen=True)
class Box:
    a:Q
    b:Q
    def __post_init__(self):
        assert isinstance(self.a,Q) and isinstance(self.b,Q) and self.a<=self.b
    def __add__(self,y):
        y=box(y);return Box(self.a+y.a,self.b+y.b)
    __radd__=__add__
    def __neg__(self):return Box(-self.b,-self.a)
    def __sub__(self,y):return self+(-box(y))
    def __rsub__(self,y):return -self+y
    def __mul__(self,y):
        y=box(y);v=[i*j for i in (self.a,self.b) for j in (y.a,y.b)]
        return Box(min(v),max(v))
    __rmul__=__mul__
    def __truediv__(self,y):
        y=box(y)
        if y.a<=0<=y.b:raise ValueError('Nenner enthält null')
        return roundout(self*Box(1/y.b,1/y.a))
    def mid(self):return (self.a+self.b)/2
    def width(self):return self.b-self.a
    def radius(self):return self.width()/2
    def overlap(self,y):return max(self.a,y.a)<=min(self.b,y.b)
    def intersect(self,y):return Box(max(self.a,y.a),min(self.b,y.b))
    def pack(self,places=37):
        m=10**places
        return [floor(self.a*m),ceil(self.b*m)]
def box(x,r=Q(0)):
    if isinstance(x,Box):return x
    x=Q(x);return Box(x-r,x+r)
def dot(a,b):return sum(x*y for x,y in zip(a,b,strict=True) if x)
def inverse(M):
    return invrows(tuple(tuple(row)for row in M))
@lru_cache(maxsize=128)
def invrows(key):
    M=list(map(list,key))
    n=len(M);a=[row[:]+[Q(i==j)for j in range(n)]for i,row in enumerate(M)]
    for i in range(n):
        pivot=next((j for j in range(i,n)if a[j][i]),None)
        if pivot is None:return None
        a[i],a[pivot]=a[pivot],a[i]
        u=a[i][i]
        a[i]=[v/u for v in a[i]]
        for j in range(n):
            if j!=i and a[j][i]:
                h=a[j][i];a[j]=[c-h*v for c,v in zip(a[j],a[i])]
    return [row[n:]for row in a]
@lru_cache(None)
def structure(n):
    G=[(i,j,Q(c))for i,j,c in PARAM[str(n)]]
    causal={(i,j)for i,j,c in G}
    for l in range(n):causal.update({(a,j) for a,k in causal for h,j in causal if k==l==h})
    assert sorted(i for i,j in causal if j==8)==list(PRE)
    T=n-1
    assert (22,T)in causal
    assert set(range(n))-set(PRE)==set(GROUP)|{T}|({24} if n==26 else set())
    assert not any(i==10 for i,j,c in G)
    out={};early={};links={j:[]for j in (8,9,10)}
    for a,j,c in G:
        if j in links:links[j].append((a,c))
        if j in PRE:assert a in PRE
    for i in ROWS:
        early[i]=[(a,j,c*((a==i)-(j==i)))for a,j,c in G if j in PRE and i in (a,j)]
        assert all(j in WEIGHTS or j in Z or j in (0,1,2,3,7) for a,j,c in early[i])
        o={j:c for a,j,c in G if a==i and j not in PRE}
        if n==26:assert o.get(23,0)==o.get(24,0)
        out[i]=[o.get(j,Q(0))for j in (*GROUP,T)]
    return out,early,links

def parse(packet):
    fields={'zeiten','gewichte','zeitfehler','gewichtsfehler'}
    if set(packet) not in (fields,fields|{'kraefte','kraftfehler'}):raise ValueError('Nur definierte Messkanäle')
    t={0:box(0),1:box(1),2:box(2+Q(32,K))}
    w={j:box(Q(1,8))for j in range(4)}
    w.update({j:box(0)for j in Z});w[7]=box(S)
    for key,err,nodes,result in [('zeiten','zeitfehler',TIMES,t),('gewichte','gewichtsfehler',WEIGHTS,w)]:
        obj=packet[key]
        if set(obj)!={str(i)for i in nodes}:raise ValueError('Falsche Ereignisse')
        e=Q(packet[err])
        if e<0:raise ValueError('Negativer Fehler')
        result.update({i:box(Q(obj[str(i)]),e)for i in nodes})
    if 'kraefte' not in packet:return t,w,None
    e=Q(packet['kraftfehler'])
    if set(packet['kraefte'])!={'15','17','22'}or e<0:raise ValueError('Kraftkanäle')
    return t,w,{int(i):box(Q(y),e) for i,y in packet['kraefte'].items()}

def system(n,t,w,force):
    out,early,links=structure(n)
    z={i:t[i]-a for i,a in zip(Z,TAU)}
    # Stellerkraft in affiner Form, keine doppelte Unsicherheit für z_i.
    P={i:K*sum((Q(i==j)-Q(1,5))*z[j]for j in Z) for i in Z}
    if force is not None:P=force
    M=[];b=[];err=[]
    for i in ROWS:
        v=P.get(i,box(0))-sum(c*w[j]*(t[j]-t[a]) for a,j,c in early[i])
        v+=FIX*out[i][-1]*t[i]
        b.append(v.mid());err.append(v.radius())
        M.append(out[i]+[-c*t[i].mid() for c in out[i][:5]])
    R=inverse(M)
    if R is None:return None
    # Die Inverse ist exakt. Der Vorwärtsfehler benutzt den unbekannten
    # w-Vektor nur in seiner vorgegebenen Schranke 0 < w < 1 je Ereignis.
    center=[dot(r,b)for r in R]
    limits=[Q(1)]*4+[Q(1 if n==25 else 2)]
    def step(lim):
        e=[er+t[i].radius()*dot(list(map(abs,out[i][:5])),lim)for er,i in zip(err,ROWS)]
        return [roundout(box(y,dot(list(map(abs,r)),e))) for y,r in zip(center,R)]
    first=step(limits)
    if any(a.b<=0 or a.a>=h for a,h in zip(first[6:],limits)):return 'Gewichtsgrenze'
    sol=step([min(a.b,h) for a,h in zip(first[6:],limits)])
    if sol[5].b<=FIX*t[22].a:return 'Ordnung'
    return sol

def one(n,t,w,force):
    sol=system(n,t,w,force)
    if isinstance(sol,str):return None,sol
    prior=Box(Q(50),Q(160))
    if sol is None:return prior,'Rang offen'
    if any(a.a<=0 for a in sol[6:9]):return prior,'Gewichte offen'
    ti=t.copy();wi=w.copy()
    for j in (8,9,10):
        wi[j]=sol[6+j-8]
        ti[j]=sol[j-8]/wi[j]
    links=structure(n)[2]
    # Teleskopierte Gleichungen ab jeder der drei Randstufen.
    k=prior
    for i in (10,9,8):
        d=wi[i]*Q(1,S)-ti[i]+ti[i-1]
        E=19+sum(c*(ti[i]-ti[a])*(ti[i]-ti[a])for a,c in links[i])
        num=sum(wi[j]*c*(ti[j]-ti[a])for j in range(i,11)for a,c in links[j]if a not in range(i,j))-S*E*Q(1,2)
        if d.a<=0<=d.b:continue
        k0=num/d
        if not k.overlap(k0):return None,'Feldgleichung'
        k=k.intersect(k0)
    return k,'Kandidat'

def read(packet):
    t,w,force=parse(packet)
    tests={n:one(n,t,w,force)for n in (25,26)}
    ok=[a for a,_ in tests.values()if a is not None]
    return (Box(min(x.a for x in ok),max(x.b for x in ok)) if ok else None),{str(n):s for n,(_,s)in tests.items()}

if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions erforderlich.')
    b,details=read(json.load(sys.stdin,parse_float=str))
    print(json.dumps(dict(kappa_1e_minus37=b.pack()if b else None,tests=details),indent=2))
