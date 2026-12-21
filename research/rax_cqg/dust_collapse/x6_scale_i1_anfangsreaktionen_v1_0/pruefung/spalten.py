# SPDX-License-Identifier: Apache-2.0
"""Unabhängige Kontrolle der stationären Gleichungen und der ganzen Boxen.

python3 -IBS spalten.py Ordner_mit_intervall.py
Verwendet als Daten Modell.json, Kerne.json und die öffentliche Teilung PARTS.
Die Funktion system dient ausschliesslich dem Vergleich der Koeffizienten.
Die separate Kontraktionsrechnung arbeitet auf den eigenen Ganzzahlspalten.
"""
from fractions import Fraction as Q
from hashlib import sha256
from itertools import combinations
from math import gcd,lcm
from pathlib import Path
from sys import argv,path
import json
if not __debug__:
    raise RuntimeError("Ohne Optimierungsoptionen starten.")
root=Path(argv[1]).resolve() if len(argv)>1 else Path(__file__).resolve().parent
path.insert(0,str(root))
from intervall import system,PARTS
raw=(root/'Modell.json').read_bytes()
assert sha256(raw).hexdigest()=='785552f24efe425bea60fc159e3a3c70e9a8b6fb46916f0ce32041d465006ea3'
M,tau=json.loads(raw)
anchors=json.loads((root/'Kerne.json').read_bytes())
C,S=10**11,2**21
Z=(15,17,20,22)
out=(8,9,10)
def dot(a,b):
    return sum(x*y for x,y in zip(a,b,strict=True))

def inverse_integer(M):
    """Berechne für die ganze Matrix M exakte Y und h mit YM=hI.

    Zeilenweise Teiler werden bei der Elimination sofort gekürzt.
    Die Matrixidentität wird anschliessend vollständig nachgerechnet.
    """
    L = len(M)
    A = [list(row)+[int(i==j) for j in range(L)] for i,row in enumerate(M)]
    for k in range(L):
        p = min((i for i in range(k,L) if A[i][k]),key=lambda i:abs(A[i][k]))
        A[p],A[k] = A[k],A[p]
        x = A[k][k]
        for i,row in enumerate(A):
            if i==k or not row[k]:
                continue
            g = gcd(x,row[k])
            a,b = x//g,row[k]//g
            v = [a*r-b*t for r,t in zip(row,A[k],strict=True)]
            common = gcd(*v)
            A[i] = [z//common for z in v]
    h = lcm(*(v[i] for i,v in enumerate(A)))
    Y = [[a*(h//v[i]) for a in v[L:]] for i,v in enumerate(A)]
    cols = list(zip(*M,strict=True))
    assert h>0 and all(dot(y,col)==h*int(i==j)
        for i,y in enumerate(Y) for j,col in enumerate(cols))
    return Y,h

def given(mode,n,k):
    # Eingabe k in Millionstel, Vorgaben an den beiden Intervallenden.
    assert isinstance(k,Q) and n in (25,26)
    d=k/10**6
    p={15:Q(),17:-d/(2*C),20:d/(2*C),22:Q()}
    fixed={0:Q(),1:Q(1),2:2+Q(32,S),2*n-1:Q(1,2**20)}
    for i,t in zip(Z,tau['H']['32'],strict=True):
        fixed[i]=Q(t)+p[i]/(2*S)
    for i in (*range(4),7,*Z):
        fixed[n+i]=Q(M[str(n)]['fixed'][str(n+i)])
    j={0:Q(-187,1000),1:Q(3465,1000),**p}
    if mode in ('W','B'):
        h=(k-1901)/149
        j[0]=-(56644+94265*h)/100000
        j[1]=(403906+135873*h)/100000
    if mode in ('F','W'):
        fixed[n+10]=Q(45,100000)
    elif mode=='B':
        j[2]=((10694800-40129636*h) if n==25 else (16669408-40051784*h))/Q(10**8)
    elif mode in ('L','U'):
        u=k-1941 if mode=='L' else 0
        j[2]=((32865500+631950*u) if n==25 else (38839400+640040*u))/Q(10**8)
    else:
        raise ValueError(mode)
    z=[Q(a,10**48)for a in anchors[f'{mode}{n}/{k}']]
    for i,t in fixed.items():z[i]=t
    return z,j,sorted(set(range(2*n))-fixed.keys())

def independent(mode,n,left,right):
    a,ja,X=given(mode,n,left)
    b,jb,Y=given(mode,n,right)
    assert X==Y and ja.keys()==jb.keys()
    D=2*lcm(6,*(x.denominator for x in [*a,*b,*ja.values(),*jb.values()]))
    def pair(x,y):return int((x+y)*D/2),int((y-x)*D/2)
    z=[pair(x,y) for x,y in zip(a,b,strict=True)]
    wanted={i:pair(ja[i],jb[i]) for i in ja}
    E={tuple(edge) for edge in M[str(n)]['E']}
    assert all(i not in out or j in out for i,j in E)
    special={(15,16):-1,(16,18):-1,(17,18):-1,(18,7):-1,
             (22,7):-89*C//8,(22,21):19969*C//256}
    edges=[]
    for i,j in E:
        r=sum(1 for k in range(n) if (i,k) in E and (k,j) in E)
        c=C*(1,-9,16,-8,0)[min(r,4)]+special.get((i,j),0)
        if c and i not in out:edges.append((i,j,c))
    density=[4,5,6,11,12,13,14,16,18,19,21,*range(23,n-1)]
    time=sorted(set(range(n-1))-set(out)-({2} if 2 not in ja else set()))
    N=len(X)
    assert N==len(time)+len(density)
    def values(*directions,sign=1):
        u=sign if -1 in directions else 0
        v=[x+y*u for x,y in z]
        for i in directions:
            if i>=0:v[X[i]]+=D*sign
        f=[19*C*D*D]*n
        j=[0]*n
        g=[0]*n
        for i,k,c in edges:
            diff=v[k]-v[i]
            g[k]+=c*diff
            f[k]+=c*diff*diff
            flux=c*(D*v[k]-v[i]*v[n+k] if k in out else diff*v[n+k])
            j[i]+=flux
            j[k]-=flux
        j2=j[2]
        j[3]+=C*D*(D+S*(19*D//6-v[3]))
        j[7]+=C*D*S*(7*D-v[7])
        for i,(p,q) in wanted.items():j[i]-=C*D*(p+q*u)
        result=[f[i] for i in density]+[j[i] for i in time]+[j2]+[g[i] for i in density]
        result+=v
        # Strikte Zeitordnung, auch bei z_j=t_j*w_j. Nenner sind positiv.
        m=[v[n+i] if i in out else D for i in range(n)]
        result.extend(v[k]*m[i]-v[i]*m[k] for i,k in sorted(E))
        result.extend([(2*n-51)*(250000*v[n+19]-6300*v[n+16]-1369*D),
                       v[n+16]-v[n+19],D-8*v[n+16]])
        return result
    # Die skalierten Gleichungen sind höchstens quadratisch. Werte an
    # 0, ±e_i und e_i+e_j bestimmen jede Potenz und jedes Mischglied.
    base=values()
    cols={():base}
    plus={i:values(i) for i in range(-1,N)}
    for i,a1 in plus.items():
        a2=values(i,sign=-1)
        assert all((x-y)%2==0 for x,y in zip(a1,a2,strict=True))
        cols[i,]=[(x-y)//2 for x,y in zip(a1,a2,strict=True)]
        cols[i,i]=[(x+y)//2-z for x,y,z in zip(a1,a2,base,strict=True)]
    for i,k in combinations(range(-1,N),2):
        cols[i,k]=[v-p-q+r for v,p,q,r in zip(values(i,k),plus[i],plus[k],base,strict=True)]
    rows=[{a:v for a,v in zip(cols,vec,strict=True) if v}for vec in zip(*cols.values(),strict=True)]
    target,free,t,w,edges0,G,J2,d=system(mode,n,left,right)
    assert X==free and E==edges0 and list(G)==density
    assert d=={():(left+right)/(2*10**6),(-1,):(right-left)/(2*10**6)}
    ref=target+[J2,*G.values(),*t,*w]
    scales=[C*D*D]*(N+1)+[C*D]*len(G)+[D]*(2*n)
    for p,q,h in zip(rows[:len(ref)],ref,scales,strict=True):
        assert {k:Q(v,h) for k,v in p.items()}==q
    return rows,D,N,len(cols),len(density)

def verify(mode,n,left,right):
    rows,D,N,ncols,ng=independent(mode,n,left,right)
    H=rows[:N]
    M=[[row.get((i,),0)//D for i in range(N)] for row in H]
    assert all(row.get((i,),0)==D*a for row,mm in zip(H,M,strict=True) for i,a in enumerate(mm))
    Y,h=inverse_integer(M)
    # Rationale Inverse, daher keine einfachen linearen Korrekturterme.
    # T = v-DH(0)^(-1) H. Der Nenner jeder Komponente ist h*D.
    keys={k for row in H for k in row if len(k)!=1 or k[0]<0}
    columns={k:[(i,p[k])for i,p in enumerate(H) if k in p] for k in keys}
    T=[[(tuple(j for j in k if j>=0),abs(sum(a*y[i] for i,a in val)))
        for k,val in columns.items()] for y in Y]
    B=10**48
    def weight(k):
        if not k:return B*B
        if len(k)==1:return B*r[k[0]]
        return r[k[0]]*r[k[1]]
    def bounds(col):
        a=b=0
        for k,c in col:
            v=weight(k)*c
            a+=v
            b+=len(k)*v
        return a,b
    # r/B sind positive rationale Radien. Parameterbetrag höchstens eins.
    r=[1]*N
    for _ in range(14):
        r=[1+6*max(bounds(p))//(5*h*D*B) for p in T]
        assert max(r)<B
    count=[bounds(p) for p in T]
    image=max(Q(a,h*D*B*x) for (a,b),x in zip(count,r,strict=True))
    norm=max(Q(b,h*D*B*x) for (a,b),x in zip(count,r,strict=True))
    assert image<1 and norm<1
    def lower(p,sign=1):
        return sign*p.get((),0)*B*B-sum(abs(v)*weight(tuple(i for i in k if i>=0)) for k,v in p.items() if k)
    gs=rows[N+1:N+1+ng]
    assert all(lower(gs[i],-1)>0 for i in (7,8,9))
    assert lower(gs[10],2*n-51)>0
    w=rows[N+1+ng+n:N+1+ng+2*n]
    for i,p in enumerate(w):
        if i in Z:assert not p
        else:assert lower(p)>0 and lower(p,-1)+D*B*B>0
    assert all(lower(p)>0 for p in rows[N+1+ng+2*n:])
    w10lo=Q(lower(w[10]),B*B*D)
    w10hi=Q(-lower(w[10],-1),B*B*D)
    return dict(modus=mode,n=n,links=str(left),rechts=str(right),gleichungen=N,spalten=ncols,
               bild_oben_1e6=-(-image*10**6//1),norm_oben_1e9=-(-norm*10**9//1),
               w10_unten_1e10=w10lo*10**10//1,w10_oben_1e10=-(-w10hi*10**10//1))

if __name__=='__main__':
    expected={'F':('1938.81','1948.07'),'L':('1938.81','1948.07'),
              'W':('1901','2050'),'B':('1901','2050'),'U':('1940.9995','1941.002')}
    assert PARTS.keys()==expected.keys()
    for mode,xx in PARTS.items():
        assert (xx[0],xx[-1])==tuple(map(Q,expected[mode]))
        assert all(a<b for a,b in zip(xx,xx[1:]))
        for n in (25,26):
            for left,right in zip(xx,xx[1:]):
                print(json.dumps(verify(mode,n,left,right)),flush=True)
