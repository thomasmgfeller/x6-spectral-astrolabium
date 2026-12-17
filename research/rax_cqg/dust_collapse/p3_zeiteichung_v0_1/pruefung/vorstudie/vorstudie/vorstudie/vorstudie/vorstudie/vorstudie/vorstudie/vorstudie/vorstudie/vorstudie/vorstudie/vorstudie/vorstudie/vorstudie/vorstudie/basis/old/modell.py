# SPDX-License-Identifier: Apache-2.0
"""X6, P3. Volles stationäres System. Eigenständige Umsetzung nach #536 und #540."""
from fractions import Fraction as Q
from decimal import Decimal as D, getcontext
from pathlib import Path
import re, json, hashlib
from functools import lru_cache
getcontext().prec=108
HERE=Path(__file__).resolve().parent
Z=(15,17,20,22)
K=2097152
S=Q(786361718748578919257229775609,2*10**32)
TAU=(Q(196609,65536),Q(39,8),Q(39,8),Q(3103509814784168160466873,604462909807314587353088))
def dec(x):
    if isinstance(x,D):return x
    x=Q(x)
    return D(x.numerator)/D(x.denominator)
def graph(n):
    txt=(HERE/'quellen/Zertifikat.lean').read_text()
    scale=int(re.search(r'def D : ℤ := (\d+)',txt)[1])
    r={}
    for c,j,i,t in re.findall(r'flow \((-?\d+)\) n%d_w(\d+) n%d_t(\d+) n%d_t(\d+)'%(n,n,n),txt):
        assert j==t
        p=int(i),int(j)
        val=Q(int(c),scale)
        assert r.setdefault(p,val)==val
    for i,t in zip(Z,TAU):
        a=int(re.search(r'def n%d_z%d : ℤ := n%d_t%d-\((\d+)\)'%(n,i,n,i),txt)[1])
        assert abs(t-Q(a,scale))<Q(1,10**40)
    # J0, J1, J2 sind nicht frei. Die Anfangskette ergänzen.
    r.update({(0,1):1,(1,2):1,(0,2):-9})
    E=set(r)
    for l in range(n):
        E.update({(i,j) for i,k in E for h,j in E if k==h==l})
    assert not any((i,i) in E for i in range(n))
    corr={(15,16):-Q(1,10**11),(16,18):-Q(1,10**11),(17,18):-Q(1,10**11),
          (18,7):-Q(1,10**11),(22,7):-Q(89,8),(22,21):Q(19969,256)}
    for i,j in sorted(E):
        a=sum((i,k) in E and (k,j) in E for k in range(n))
        assert r.get((i,j),0)==(1,-9,16,-8,0)[min(4,a)]+corr.get((i,j),0), (i,j)
    return tuple(sorted(E)),tuple((i,j,Q(v)) for (i,j),v in sorted(r.items()))
def norm(x):return max(map(abs,x))
def op(M):return max(sum(map(abs,row)) for row in M)
def solve(A,B):
    """Mehrere rechte Seiten, Zeilenpivotisierung."""
    n=len(A)
    P=[a+b for a,b in zip(A,B,strict=True)]
    for j in range(n):
        h=max(range(j,n),key=lambda i:abs(P[i][j]))
        P[j],P[h]=P[h],P[j]
        v=P[j][j];assert v
        L=[(k,t/v)for k,t in enumerate(P[j]) if k>j and t]
        for k,y in L:P[j][k]=y
        P[j][j]=1
        for i,row in enumerate(P):
            c=row[j]
            if not c or i==j:continue
            for k,v in L:row[k]-=c*v
            row[j]=0
    return [row[n:] for row in P]
def inv(A):
    return solve(A,[[D(i==j) for j in range(len(A))] for i in range(len(A))])
def mv(A,x):return [sum(u*v for u,v in zip(row,x,strict=True) if u and v) for row in A]
def trans(M):return list(map(list,zip(*M,strict=True)))
def mm(A,B):return trans([mv(A,col) for col in trans(B)])
def controls(x):
    z=[x[i]-(dec(t) if isinstance(x[i],D) else t) for i,t in zip(Z,TAU)]
    m=sum(z)/5
    return [K*(v-m) for v in z]
def force_der(d):
    z=[d[i] for i in Z]
    s=sum(z)/5
    return [K*(v-s) for v in z]
class Model:
    def __init__(self,n):
        self.n=n
        self.E,self.r=graph(n)
        self.rd=[(i,j,dec(c)) for i,j,c in self.r]
        self.idx=list(range(3,n))+[n+i for i in range(4,n-1) if i not in (*Z,7)]+list(range(2*n,2*n+4))
        assert len(self.idx)==2*n-9
        l=[Q(0)]*(2*n+4)
        for i,j,b in self.r:
            for u in (i,j,n+j):l[u]+=4*abs(b)
        self.L=max(l)
    def seed(self):
        n=self.n
        x=[D(0)]*(2*n+4)
        x[:4]=[D(0),D(1),2+D(32)/K,D(19)/6]
        x[n:n+4]=[D(1)/8]*4
        for i,t in zip(Z,TAU):x[i]=dec(t)
        for i in range(7,11):x[i]=D(i);x[n+i]=dec(S)
        x[n-1]=D(10);x[2*n-1]=D(1)/(2**20)
        F=[i for i in range(4,n-1) if i not in (*Z,7,8,9,10)]
        for i,v in zip(F,['3.87']*3+['4.73','4.93','4.81','6.34','4','5.02','5','5.227']+['6.45']*(n-24),strict=True):
            x[i]=D(v);x[n+i]=D('.01')
        if n==26:x[21]+=D('.0002')
        return x
    def eq(self,x,p,W,cal=False):
        n=self.n;N=2*n+4;I=self.idx
        k,m,a,b,c=p
        rat=isinstance(x[0],Q)
        one=Q(1) if rat else D(1)
        zero=one*0
        s=S if rat else dec(S)
        g=[zero]*N
        H=[[zero]*N for _ in range(N)]
        J=[[zero]*5 for _ in range(N)]
        for i in range(n):g[n+i]=-19*one/2
        for i,j,h in self.r if rat else self.rd:
            u=x[j]-x[i];v=h*x[n+j];z=h*u
            g[i]+=v*u;g[j]-=v*u;g[n+j]-=z*u/2
            H[i][i]-=v;H[j][j]-=v;H[i][j]+=v;H[j][i]+=v
            H[i][n+j]+=z;H[j][n+j]-=z;H[n+j][i]+=z;H[n+j][j]-=z
        for i,u in ((3,19*one/6),(7,7)):
            g[i]-=K*(x[i]-u);H[i][i]-=K
        g[3]+=W-2048
        for i,v in zip(Z,controls(x)):
            g[i]-=v
            for j in Z:H[i][j]+=K*one/5-(K if i==j else 0)
        for h,l in enumerate([8,9,10,n-1]):
            q=2*n+h
            d={q:one} if h in (0,3) else {q:one,q-1:-one}
            e={q:one,l:-one,l-1:one} if h!=3 else {q:one,l:-one/8,0:one/8}
            f={q:one,n+l:-one/s} if h!=3 else {q:one}
            for A,r,L in ((k*m,0,d),(-k,1,e),(-k,int(h!=3),f)):
                v=r+sum(x[i]*t for i,t in L.items())
                for i,t in L.items():
                    g[i]+=A*v*t
                    J[i][0]+=(m if L is d else -1)*v*t
                    if L is d:J[i][1]+=k*v*t
                    for j,z in L.items():H[i][j]+=A*z*t
        for l,z,h in ((2*n,a,2),(2*n+2,b,3),(2*n+3,c,4)):
            g[l]-=k*m*z;J[l][0]-=m*z;J[l][1]-=k*z;J[l][h]-=k*m
        G=[g[i] for i in I]
        A=[[H[i][j] for j in I] for i in I]
        B=[J[i] for i in I]
        if cal:
            G.extend(x[i]-(TAU[z] if rat else dec(TAU[z])) for i,z in [(15,0),(22,3)])
            G.append(x[17]+x[20]-39*one/4)
            A=[u+v[2:] for u,v in zip(A,B)]
            for t in ([15],[22],[17,20]):A.append([one*int(i in t) for i in I]+[zero]*3)
            B=[v[:2] for v in B]+[[zero]*2 for _ in range(3)]
        return G,A,B
    def solve(self,p,W=2048,seed=None,cal=False):
        x=self.seed() if seed is None else seed[:]
        p=list(map(dec,p))
        if len(p)==2:p += [D(0)]*3
        for it in range(24):
            G,A,B=self.eq(x,p,W,cal)
            y=[a[0] for a in solve(A,[[v] for v in G])]
            if norm(y)<D('1e-86'):return x,p
            for i,t in zip(self.idx,y):x[i]-=t
            if cal:p[2:]=[a-b for a,b in zip(p[2:],y[-3:])]
        raise ValueError((p,W,norm(y)))
    def padded(self,A):
        out=[[D(0)]*len(A[0]) for i in range(2*self.n+4)]
        for i,a in zip(self.idx,A):out[i]=a
        return out
    def deriv(self,x,p,W,cal=False):
        g,A,B=self.eq(x,p,W,cal)
        Dp=solve(A,[[-v for v in row] for row in B])
        C=trans([force_der(c) for c in trans(self.padded(Dp))])
        return C,Dp
