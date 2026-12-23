"""X6-QGC · unabhängige atomare Rechnung. Liest nur den historischen Plan."""
from fractions import Fraction as Q
from itertools import combinations,product
from hashlib import sha256
from pathlib import Path
from dataclasses import dataclass
from math import prod
import json
ROOT=Path(__file__).resolve().parent
PLAN='01597b51c463b22c0f4302676009d2563966ba2ac7f900c4c9238b413fa82a83'

@dataclass(frozen=True)
class Z:
    r:Q=Q(0)
    i:Q=Q(0)
    def __add__(a,b):
        b=as_z(b)
        return Z(a.r+b.r,a.i+b.i)
    __radd__=__add__
    def __neg__(a):return Z(-a.r,-a.i)
    def __sub__(a,b):return a+-as_z(b)
    def __rsub__(a,b):return as_z(b)+-a
    def __mul__(a,b):
        b=as_z(b)
        return Z(a.r*b.r-a.i*b.i,a.i*b.r+a.r*b.i)
    __rmul__=__mul__
    def __truediv__(a,b):
        if not isinstance(b,(Q,int)): raise TypeError('Nur reelle rationale Nenner')
        return Z(a.r/b,a.i/b)
    def conj(a):return Z(a.r,-a.i)
    def __complex__(a):return complex(float(a.r),float(a.i))
    def pair(a):return [str(a.r),str(a.i)]

def as_z(b):return b if isinstance(b,Z) else Z(Q(b))
ZERO=Z()
I=range(3)
def mat(f):return [[f(i,j) for j in I] for i in I]
def sub(a,b):return mat(lambda i,j:a[i][j]-b[i][j])
def diag(p):return mat(lambda i,j:as_z(p[i]) if i==j else ZERO)
def sum_all(m):
    a=sum((sum(row,ZERO) for row in m),ZERO)
    assert not a.i
    return a.r

def gram_rows(m):
    """Exact M = sum h^* h / d with d>0. Row count is the rank."""
    assert all(m[i][j]==m[j][i].conj() for i in I for j in I)
    rows=[]
    for k in I:
        d=m[k][k].r
        if d<0 or (not d and any(e!=ZERO for e in m[k])):
            raise ValueError('nicht positiv semidefinit')
        if not d: continue
        h=m[k]
        rows.append((d,h))
        m=mat(lambda i,j:m[i][j]-h[i].conj()*h[j]/d)
    assert m==diag([0]*3)
    return rows

def relations(n):
    # Compute the closures of all directed subsets in clock order, deduplicate.
    edges=list(combinations(range(1,n+1),2))
    found=set()
    for bits in product((0,1),repeat=len(edges)):
        e={(0,j) for j in range(1,n+1)}|{a for a,b in zip(edges,bits) if b}
        for k in range(1,n+1):
            e |= {(a,b) for a,y in e for z,b in e if y==k==z}
        found.add(tuple(sorted(e)))
    return sorted(found)

def records(params):
    signals=tuple(map(Q,params['grid_clock_values']))
    dens=tuple(map(Q,params['grid_density_values']))
    tau=Q(params['past_event_cut'])
    B=(1,-9,16,-8)
    for n in range(params['grid_count_cap']+1):
        rel=relations(n)
        assert len(rel)==(1,1,2,7,40)[n]
        for e in rel:
            layer={(i,j):B[sum((i,k) in e and (k,j) in e for k in range(i+1,j))]
                   for i,j in e}
            G=n-sum(layer.values())
            for dates in combinations(signals,n):
                t=(Q(-2),)+dates
                count=sum(x<=tau for x in dates)
                # 32 Sd, accumulate one coefficient per independent mass.
                coef=[-16-8*sum(b*(t[j]-t[i])**2 for (i,j),b in layer.items() if j==k)
                      for k in range(1,n+1)]
                for masses in product(dens,repeat=n):
                    u=sum((a*b for a,b in zip(masses,coef)),Q(0))
                    assert u.denominator==1
                    yield n,count,G,int(u)

def compute(with_numbers=False):
    data=(ROOT/'original/plan.json').read_bytes()
    if sha256(data).hexdigest()!=PLAN:raise ValueError('Falscher Plan')
    c=json.loads(data)['controls']
    r=list(records(c))
    assert len(r)==921
    quarter=[as_z(1),Z(Q(0),Q(1)),as_z(-1),Z(Q(0),Q(-1))]
    cases=[]
    for alpha in c['alpha_values']:
        m=Q(c['grid_clock_atom_weight'])*Q(c['grid_density_atom_weight'])
        raw=[m**n/2**(alpha*n*(n-1)//2) for n,_,_,_ in r]
        z=sum(raw); weights=[v/z for v in raw]
        total=[sum(w for w,x in zip(weights,r) if x[0]==n) for n in range(5)]
        p=[sum(w for w,x in zip(weights,r) if x[1]==i) for i in I]
        assert sum(p)==sum(total)==1 and min(p+total)>0
        for g,d in c['phase_indices']:
            W=[[ZERO]*5 for _ in I]
            for (n,i,G,u),q in zip(r,weights):
                W[i][n]+=quarter[(g*G+d*u)%4]*q
            v=[sum(w,ZERO) for w in W]
            A=mat(lambda i,j:v[i].conj()*v[j])
            B=mat(lambda i,j:sum((W[i][n].conj()*W[j][n]/total[n] for n in range(5)),ZERO))
            P=diag(p); D=sub(B,A); C=sub(P,B); N=sub(P,A)
            ranks=[len(gram_rows(x)) for x in (A,N,B,C,D)]
            AB=mat(lambda i,j:sum((A[i][k]*B[k][j]/p[k] for k in I),ZERO))
            commute=all(AB[i][j]==AB[j][i].conj() for i in I for j in I)
            ma,na,mb,nb,md=ranks
            sizes=[ma+na,mb+nb,ma+md+nb,3 if commute else 4]
            assert sizes==([3,5,5,3] if (g,d)==(0,0) else [4,6,7,4])
            blocks=[mat(lambda i,j:W[i][n].conj()*W[j][n]/total[n]) for n in range(5)]
            case=(alpha,g,d,p,A,B,ranks,sizes)
            cases.append(case+(blocks,) if with_numbers else case)
    return cases

def encode(cases):
    def cells(x):return [[z.pair() for z in row] for row in x]
    return [{'alpha':a,'kg':g,'kd':d,'p':list(map(str,p)),'A':cells(A),'B':cells(B),
             'P_A':str(sum_all(A)),'P_B':str(sum_all(B)),'P_middle':str(sum_all(sub(B,A))),
             'ranks_A_PA_B_PB_BA':r,'ports_A_B_joint_random':s}
        for a,g,d,p,A,B,r,s in cases]

if __name__=='__main__':
    import sys
    if not __debug__:raise SystemExit('Ohne -O starten')
    cases=compute()
    if '--json' in sys.argv: print(json.dumps(encode(cases),indent=2))
    else:
        for a,g,d,p,A,B,r,s in cases:
            print(a,g,d,str(sum_all(A)),str(sum_all(B)),r,s)
