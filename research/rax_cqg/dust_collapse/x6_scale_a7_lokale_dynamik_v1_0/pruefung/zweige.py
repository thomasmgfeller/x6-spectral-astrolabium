# SPDX-License-Identifier: Apache-2.0
"""Paarimpuls als Unbekannte. Ableitungen aus S1, Kontraktion in den freien
Koordinaten. Die Dezimalinverse ist nur ein Vorschlag. Prüfung rational."""
from pathlib import Path
from fractions import Fraction as Q
from decimal import Decimal as Dec, localcontext
import json,sys
from math import lcm
ROOT=Path(__file__).resolve().parent
SRC=ROOT/'quellen'
sys.path.insert(0,str(SRC))
import kontrollweg as kw
import versuch as s2
if not __debug__:raise RuntimeError('Bitte ohne -O ausführen.')
K=2**22
eps=Q(1,10**11)
H=Q(1901,10**6)*eps/K
R=Q(1,10**58)
model,tab=json.loads((SRC/'Modell.json').read_bytes())
tau=list(map(Q,tab['H']['32']))
assert tau[1]==tau[2]==Q(39,8) and H==s2.WIDTH
rows=json.loads((SRC/'Zeugen.json').read_bytes())
def system(n,s,edge):
    # s ist ein zu prüfender Ast des symmetrischen Geräts. Die Rollen
    # werden im S2-Modell bestimmt. Die Indizes hier sind Prüfkoordinaten.
    assert n in (25,26) and s in (-1,0,1) and len(edge) in (4,7)
    graph=model[str(n)]['E']
    rel=set(map(tuple,graph))
    pair,r,other=s2.roles(rel,(0,1,2),(3,7))
    assert pair=={17,20} and r==18 and (17,18) not in other and (20,18) not in other
    c=s2.kernel(rel,other)
    assert c==kw.kopplungen(n,graph)|{(17,18):Q(1)}
    c[17,18]-=(1+s)*eps/2
    c[20,18]-=(1-s)*eps/2
    poly=kw.wirkung(n,c,tau,2049,K)
    if s==0:
        # I bei festem sigma=0. Das volle Modell stimmt bei x=0 bis zum
        # ersten Differential damit überein, i.A. nicht in zweiter Ordnung.
        for i,v in ((18,1),(17,Q(-1,2)),(20,Q(-1,2))):
            poly[i,n+18]+=eps*H*v/4
    T=n-1
    wt=[n+i for i in (4,5,6,11,12,13,14,16,18,19,21,*range(23,T))]
    jt=[i for i in range(3,T) if i not in (8,9,10)]
    im=list(range(2*n,2*n+4))
    eq=im+wt+jt
    free=jt+wt+([n+8,n+9,n+10,2*n+2] if len(edge)==4 else im)
    assert len(eq)==len(set(free))==2*n-16
    b=dict(zip((8,9,10,T,n+8,n+9,n+10),map(Q,edge)))
    return poly,b,eq,free,c

def preconditioner(A):
    '''Pivotierte Gauss-Jordan-Rechnung analog S4.'''
    def dec(x):return Dec(x.numerator)/Dec(x.denominator)
    n=len(A);scale=10**81
    with localcontext() as ctx:
        ctx.prec=110
        rows=[[dec(k) for k in r]+[Dec(i==j) for i in range(n)] for j,r in enumerate(A)]
        for j in range(n):
            k=max(range(j,n),key=lambda i:abs(rows[i][j]))
            rows[k],rows[j]=rows[j],rows[k]
            v=rows[j][j]; rows[j]=[a/v for a in rows[j]]
            for i in range(n):
                if i==j or not rows[i][j]:continue
                q=rows[i][j];rows[i]=[a-q*b for a,b in zip(rows[i],rows[j])]
        return [[int(x*scale) for x in row[n:]] for row in rows],scale
def dot(a,b):return sum(x*y for x,y in zip(a,b,strict=True))
def certify(n,x,eq,free,poly,part):
    _,g,M,L=kw.ableiten(poly,x)
    A=[[M[i][j]-(M[i][2*n+1] if j==2*n+2 and part else 0) for j in free] for i in eq]
    f=[g[i] for i in eq]
    B,scale=preconditioner(A)
    D=lcm(*(a.denominator for a in f),*(v.denominator for row in A for v in row))
    def toint(a):return a.numerator*(D//a.denominator)
    f=list(map(toint,f)); cols=list(zip(*[list(map(toint,r)) for r in A]))
    den=scale*D
    step=[Q(dot(row,f),den) for row in B]
    err=max(map(abs,step))
    eta=max(Q(sum(abs(int(i==j)*den-dot(row,col)) for j,col in enumerate(cols)),den) for i,row in enumerate(B))
    # Jede ursprüngliche Koordinate ändert sich höchstens um R.
    # L_i ist die absolute Summe aller dritten Ableitungen der Wirkung in Zeile i.
    lip=max(Q(dot(map(abs,row),[L[j] for j in eq]),scale) for row in B)
    return step,err,eta,lip

def seed(n):
    # Explorative Geometrievorlage. Alle Paarzeiten vor dem Lösen gleich.
    row=next(r for r in rows if r['n']==n and Q(r['d'])==Q(2001,10**6))
    x=[Q(round(Q(i,10**72)*10**7),10**7) for i in row['center']]+[Q(0)]*4
    x[:3]=[Q(0),Q(1),2+Q(32,2**21)]
    for i in (0,1,2,3,7):
        x[n+i]=Q(model[str(n)]['fixed'][str(n+i)])
    x[2*n-1]=Q(1,2**20)
    for i,u in zip(kw.Z,tau):x[i]=u
    assert x[17]==x[20] and x[2*n:]==[0]*4
    return x

def solve(n,s,edge,start=None):
    poly,b,eq,free,c=system(n,s,edge)
    part=len(edge)==4
    x=seed(n) if start is None else start.copy()
    for i,v in b.items():x[i]=v
    for it in range(11):
        step,e,eta,lip=certify(n,x,eq,free,poly,part)
        if e<Q(1,10**71):break
        for j,z in zip(free,step):x[j]=Q(round((x[j]-z)*10**78),10**78)
        if part:x[2*n+1]=-x[2*n+2]
    else:raise ArithmeticError("Keine zertifizierbare Näherung")
    q=eta+R*lip
    assert q<1 and e+q*R<R
    t,w,p=x[:n],x[n:2*n],x[2*n:]
    assert all(x[i]==v for i,v in b.items())
    assert t[:3]==[0,1,2+Q(32,2**21)]
    assert w[:4]==[Q(1,8)]*4 and w[7]==Q(786361718748578919257229775609,2*10**32) and w[-1]==Q(1,2**20)
    assert all(w[i]==0 for i in kw.Z)
    if part:assert p[0]==p[3]==p[1]+p[2]==0
    assert max(map(abs,p))+R<Q(1,10**7)
    assert min(t[j]-t[i] for i,j in c)>Q('0.08')+2*R
    # Gegenrechnung der gesamten ersten Variation aus der S2-Hüllkurve.
    _,g,_,_=kw.ableiten(poly,x)
    cc=c|{(17,18):Q(1),(20,18):Q(1)}
    F,J=s2.differences(t,w,cc,2049,dict(zip(kw.Z,p)),H)
    assert g[:n]==J and g[n:2*n]==[-v/2 for v in F]
    assert g[2*n:]==[z-t[i]+(a+sum(p))/K for i,z,a in zip(kw.Z,tau,p)]
    if s:
        assert s*(t[20]-t[17])>H+2*R and s*(p[2]-p[1])>K*H+2*R
    else:
        assert t[17]==t[20] and p[1]==p[2]
    D=t[18]-(t[17]+t[20])/2
    L=sum(w[j]*a for (i,j),a in cc.items() if i==20)
    B=K+L-eps*w[18]/2
    assert abs(L)<67 and B>0
    hc=eps*w[18]*D/B
    assert eps*(w[18]-R)*(D-2*R)>(B+68*R)*H
    assert eps*(w[18]+R)*(D+2*R)<(B-68*R)*H*Q('1.07')
    valid=all(R<w[i]<1-R for i in range(n) if i not in kw.Z)
    if not valid:assert w[6]<-R
    return x,{'steps':it,'e':e,'eta':eta,'lip':lip,'q':q,'ratio':hc/H,'min_w':min(w[i] for i in range(n) if i not in kw.Z),
              'P':p[2]-p[1],'w16':w[16],'w18':w[18],'w6':w[6],'J_T':J[-1],'max_abs_pi':max(map(abs,p)),'valid':valid}

def run():
    cases=[]; centers={}
    for n,te in [(25,'10.96'),(25,'10.98'),(25,'11'),(26,'8.43'),(26,'8.44'),(26,'8.45')]:
        edge=['8.55','12','22.5',te]
        for kind in [4,7]:
            branch={}
            for s in (1,0,-1):
                x,a=solve(n,s,edge)
                branch[s]=x
                assert a['valid']==(te!='8.45')
                key=f'{n}_{te}_{kind}_{s:+d}'
                cases.append(dict(id=key,N=n,mode=kind,s=s,edge=edge[:],**a))
                centers[key]=[str(z) for z in x]
                if not a['valid']:break
            if not a['valid']:break
            flip=branch[1].copy()
            for i,j in ((17,20),(n+17,n+20),(2*n+1,2*n+2)):flip[i],flip[j]=flip[j],flip[i]
            assert flip==branch[-1]
            if kind==4:
                for i in (8,9,10):edge.append(str(Q(round(branch[1][n+i]*10**12),10**12)))
    return cases,centers
if __name__=='__main__':
    for a in run()[0]:
        print(a['id'],*[float(a[k]) for k in ('P','ratio','w16','w18','w6','max_abs_pi','e','q')])
