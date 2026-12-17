# SPDX-License-Identifier: Apache-2.0
"""Zwei exakt identische t3-Werte. Angepasst aus #542/cells.py und fixed.py."""
import sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'basis'))
from cells import *
IDX=(0,1,3,8,9)
RAD=Q('1e-38')
P13={25:[-148608,-413071,-413071,841805,38558,128007,128007,-249135],
     26:[-147329,-408741,-408741,809005,38401,126660,126660,-270272]}
T25={25:[31666619765962153561024987,31666676986349402332308557],
     26:[31666619765020739514345986,31666676985408006664415068]}

def target(n,sign):
    y=[Q(v,10**13)for v in P13[n]]+[Q(v,10**25)for v in T25[n]]
    y[0]+=sign*Q('0.13e-13')
    y[1]+=(-Q('0.10')+sign*Q('0.28'))*Q('1e-13')
    y[3]+=sign*Q('0.49e-13')
    return y

def propose(n,obs,idx=IDX):
    q,p,X=begin(n)
    for _ in range(24):
        u=[];T=[];R=[];E=[]
        for w,x in zip(W[:2],X,strict=True):
            g,A,B=q.eq(x,p,w)
            h=q.padded(solve(A,[[a]+b for a,b in zip(g,B)]))
            H=trans(h);u.append(H[0]);T.append([row[1:] for row in h])
            R+=trans(list(map(force_der,H[1:])))
            E.extend(a-b for a,b in zip(controls(x),force_der(H[0])))
        for j in (0,1):
            E.append(X[j][3]-u[j][3]);R.append(T[j][3])
        dp=[v[0] for v in solve([R[i] for i in idx],[[E[i]-dec(obs[i])] for i in idx])]
        dx=[[a+b for a,b in zip(z,mv(L,dp))] for L,z in zip(T,u)]
        if max(norm(dp),norm(dx[0]),norm(dx[1]))<D('1e-65'):break
        p=[a+b for a,b in zip(p,dp)]
        X=[[a-b for a,b in zip(x,v)] for x,v in zip(X,dx)]
    else:raise ValueError("kein lokaler Fit")
    y,_=q.solve(p,2051,X[1])
    return q,list(map(Q,p)),[list(map(Q,x))for x in X+[y]]
def prove(task,idx=IDX,targets=target,dmin="2.426e-15",pmin="9.95e-16"):
    n,sign=task
    v=targets(n,sign)
    q,p,X=propose(n,v,idx)
    # Unabhängige Zustände für alle vier W, zwei Materialkonstanten,
    # drei Quellen und fünf EXAKTE Messvorgaben.
    X.append(list(map(Q,q.solve(list(map(dec,p)),2048)[0])))
    m=len(q.idx);r=4*m+5
    zp=zparam(p)
    g=[];L=[]
    for t,(x,w) in enumerate(zip(X,(*W,2048),strict=True)):
        f,A,B=basic(q,x,p,w)
        g+=f
        for a,b in zip(A,B,strict=True):
            row=[Q(0)]*r
            row[t*m:(t+1)*m]=a
            row[-5:]=b
            L.append(row)
    y=controls(X[0])+controls(X[1])+[X[0][3],X[1][3]]
    for a in idx:
        u=[Q(0)]*r
        if a>=8:u[(a-8)*m+q.idx.index(3)]=Q(1)
        else:
            for j,t in enumerate(Z):
                u[(a//4)*m+q.idx.index(t)]=Q(K)*((j==a%4)-Q(1,5))
        L.append(u);g.append(y[a]-v[a])
    # Exakte Prüfung des Newton-Vorschlags und rationaler Defekt.
    R=[[round(Q(x)*V) for x in row] for row in inv([list(map(dec,u)) for u in L])]
    H=lcm(*(e.denominator for row in L for e in row))
    cols=[[(i,e.numerator*(H//e.denominator)) for i,e in enumerate(c) if e] for c in trans(L)]
    defect=Q(max(sum(abs((V*H if i==j else 0)-sum(a[k]*e for k,e in c)) for j,c in enumerate(cols)) for i,a in enumerate(R)),V*H)
    Y=lcm(*(e.denominator for e in g))
    g0=[e.numerator*(Y//e.denominator) for e in g]
    beta=Q(max(abs(dot(a,g0))for a in R),Y*V)
    amp=Q(max(sum(map(abs,row))for row in R),V)
    # L_F <= 10^6. Volumen wie #541, dazu 2·Summe der absoluten
    # Koeffizienten aller Mischprodukte mit k und h pro Zeile.
    assert 1/S<255 and q.L<640
    assert 640+2*4*(2**2+3**2+256**2)<10**6
    c=defect+amp*10**6*RAD
    assert defect<Q('1e-45') and c<Q('1e-12') and beta+c*RAD<RAD
    k,h=zp[:2]
    assert 50<k-RAD<k+RAD<160 and 2*(k+RAD)<h-RAD and h+RAD<6*(k-RAD)
    base=[Q(a,10**13)for a in P13[n]]
    for x in X:
        assert all(x[i]==Q(u) for i,u in enumerate(q.seed()) if i not in q.idx)
        assert all(x[j]-x[i]>2*RAD for i,j in q.E)
        assert all(RAD<x[n+i]<1-RAD for i in range(n) if i not in Z)
        assert norm(controls(x))+2*K*RAD<Q('1e-7')
    margin=Q('5e-14')-norm(sub(y[:8],base[:8]))-2*K*RAD
    assert margin>Q(pmin)
    d=X[2][n+9]-X[2][n+8]
    assert sign*d>Q(dmin)+2*RAD
    assert all(abs(X[i][3]-v[8+i])<=RAD for i in (0,1))
    w4=X[0][n+4]
    w12=round(w4*10**12)
    assert abs(w4-Q(w12,10**12))+RAD<Q('5e-13')
    assert abs(w4-Q(w12,10**12))+RAD+ERR<Q('5e-11')
    assert w12%100==0
    return dict(n=n,sign=sign,p=list(map(num,p)),X=[list(map(num,x))for x in X],
         exact_five=[num(v[i]) for i in idx],D_center=num(d),P13=P13[n],w4_12=w12,
         radius=str(RAD),contraction_lt='1e-12',beta_lt='1e-38',defect_lt='1e-45',
         cell_margin_gt=pmin,t3_exact=list(map(num,v[8:])))
def run():
    result={}
    for n in (25,26):
        a,b=[prove((n,s)) for s in (-1,1)]
        assert a['w4_12']==b['w4_12'] and a['t3_exact']==b['t3_exact']
        for s,r in zip(('-','+'),(a,b)):
            result['T'+str(n)+s]=r
    return result
if __name__=='__main__':
    if not __debug__:raise SystemExit("Optimierung deaktivieren.")
    data=run()
    print([(k,d["D_center"],d["t3_exact"])for k,d in data.items()])
    out=HERE/'t3.json'
    if '--generate' in sys.argv:out.write_text(raw(data))
    else:assert raw(data).encode()==out.read_bytes()
    print("PASS 4 histories, 16 equilibria, t3 fixed")
