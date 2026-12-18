# SPDX-License-Identifier: Apache-2.0
"""S2 • Existenz für alle |d|<=d0 bei endlicher Ansprechbreite, keine Gitterannahme."""
from fractions import Fraction as Q
from versuch import EPS,S,K,D0,WIDTH,Z,A,P,roles,kernel,differences
from inverse import bound,dot,propose

def proof(n, model, tau, row):
    assert row['n']==n and Q(row['d'])==D0 and row['K']==K and row['W']==2049
    E=set(map(tuple,model['E']))
    tw,r,delta=roles(E,A,P)
    assert tw=={17,20} and r==18
    C=kernel(E,delta)
    out={j:v for (i,j),v in C.items() if i==20}
    assert {j:v for (i,j),v in C.items() if i==17}==out
    assert C[17,r]==C[20,r]==1 and tau[1]==tau[2]
    V=[i for i in range(n) if i not in (0,1,2,8,9,10,n-1)]
    U=[4,5,6,11,12,13,14,16,18,19,21,*range(23,n-1)]
    u=[Q(x,10**72) for x in row['center']]
    assert u[:3]==[0,1,2+Q(32,S)]
    for i,v in zip(Z,[tau[0],tau[1]-WIDTH/2,tau[2]+WIDTH/2,tau[3]],strict=True):
        assert abs(u[i]-v) <= Q(1,2*10**72)
        u[i]=v
    assert [u[n+j] for j in Z]==[0]*4
    assert u[n+16]==Q(36,1000) and u[n*2-1]==Q(1,2**20)
    assert all(u[n+i]==Q(model['fixed'][str(n+i)]) for i in (0,1,2,3,7))
    fixed={*A,9,10,*Z}|{n+i for i in (0,1,2,3,7,16,n-1,*Z)}
    free=[j for j in range(2*n) if j not in fixed]
    assert len(free)==len(U)+len(V)==2*n-20
    def equations(y,z):
        # Die vier Quellenzeiten sind durch die gemischte Variation und pi=p fest.
        t=y[:n];w=y[n:]
        x=WIDTH*z
        t[17],t[20]=tau[1]-x/2,tau[2]+x/2
        p={15:0,17:-K*x/2,20:K*x/2,22:0}
        F,J=differences(t,w,C,2049,p,WIDTH)
        diff=w[18]*(t[18]-tau[1]+WIDTH/2)-D0-Q(D0,K)*sum(v*w[j] for j,v in out.items())
        assert J[20]-J[17]==EPS*z*diff
        # Z=0: nur die stetig fortgesetzte Teilfamilie, nicht alle Lösungen.
        J[17],J[20]=J[17]+J[20],diff
        return [F[i] for i in U]+[J[i] for i in V]
    def values(y):
        f0=equations(y,Q(0));f1=equations(y,Q(1))
        assert f1==equations(y,Q(-1))
        half=equations(y,Q(1,2))
        assert all(4*f==3*g+h for f,g,h in zip(half,f0,f1))
        return f0,f1
    f=values(u)
    cols=[[],[]]
    for k in free:
        a=u.copy();b=u.copy();a[k]+=Q(1,10**10);b[k]-=Q(1,10**10)
        plus,minus=values(a),values(b)
        for h in (0,1):
            cols[h].append([(x-y)*10**10/2 for x,y in zip(plus[h],minus[h])])
    # Für festes z sind die reduzierten Zeilen höchstens quadratisch in den
    # Freien. Die Zeilensumme der zweiten Ableitungen ist kleiner als 10^5:
    # höchstens 25 Paare mit Betrag <=80, pro F-Term 8|c|, pro J-Term 4|c|,
    # bei Summenzeile höchstens doppelt. Der Gerätezusatz ist kleiner als 1.
    assert max(map(abs,C.values()))<80 and n<=26 and 2*25*8*80+1<10**5
    size=len(free)
    pivot,B=propose([list(r) for r in zip(*cols[1])])
    # propose invertiert die in Pivotreihenfolge gewählte Zeilenmatrix.
    B=[[row[pivot.index(i)] for i in range(size)] for row in B]
    assert len(B)==size
    e=max(abs(dot(row,b))for b in f for row in B)
    eta=max(sum(abs(int(i==j)-dot(row,c))for j,c in enumerate(co))for co in cols for i,row in enumerate(B))
    beta=max(sum(map(abs,row))for row in B)
    R=Q(1,10**24)
    q=eta+beta*10**5*R
    assert q<1 and e+R*q<R,(n,float(e),float(eta),float(beta),float(q))
    # Box für die freien Variablen, alle Quellenlagen zwischen den beiden Enden.
    assert min(u[j]-u[i] for i,j in E)>Q(1,1000)+2*R+2*WIDTH
    assert min(min(u[n+i],1-u[n+i])for i in range(n) if i not in Z)>R+Q(1,10**9)
    return dict(N=n,dimension=size,t9=str(u[9]),t10=str(u[10]),w16=str(u[n+16]),
       radius=str(R),newton_upper=bound(e),defect_upper=bound(eta),
       inverse_norm_upper=bound(beta),q_upper=bound(q),
       w18_center=str(u[n+18]),w19_center=str(u[n+19]),t18_center=str(u[18]),
       universal='-1 <= z <= 1, d = z * 1901/1000000',
       tie='z=0: solution of continued system, no uniqueness in unrestricted system')

def check(models,tab,rows):
    return [proof(n,models[str(n)],list(map(Q,tab['H']['32'])),
              next(r for r in rows if r['n']==n and Q(r['d'])==D0)) for n in (25,26)]
