# SPDX-License-Identifier: Apache-2.0
"""I1.20. Notwendige Bereiche des Hilfsuhrenpaares, auch bei freier Summe."""
from pathlib import Path
import sys
if not __debug__:raise SystemExit("Ohne Optimierung starten.")
R=Path(__file__).resolve().parent/'ref'
sys.path.insert(0,str(R/'ref'/'ref'/'ref'/'ref'))
from monoton import (Q,S,K,H,W7,TAU,regel,schalte,quellen,I,iv,uhren,solve)
from auswahl import EPS
from monoton import invers,dot
def aufbau(s,Z,D=I(1941,'1942.75'),a=I('-1.5e-9','1.5e-9')):
    e,g0,f,w0=regel(s)
    g={ij:v for ij,v in g0.items() if ij[1]<e}
    w={**w0,e:H/2,e+1:H/4,e+2:H/4}
    P={i:{j for j,k in g if k==i} for i in range(e)}
    for j,parents in enumerate((set(range(23,e)),{2,17},{2,20}),e):
        V=parents.union(*(P[i] for i in parents))
        assert not V.intersection({7,8,9,10})
        for i in V:g[i,j]=Q((1,-9,16,-8,0)[min(4,sum(i in P[k] for k in V))])
    d=D/10**6
    p=quellen(a,d)
    t,_=uhren(s,{k:v for k,v in g.items() if v},f,Z,p)
    assert t[17].l>4 and t[20].l>4
    t.update({e+1:I(8),e+2:I(8)})
    m=[schalte('L',D0,s,0) for D0 in (D.l,D.h)]
    assert all(q[-1]==2049 for q in m)
    ziel={0:m[0][0],1:m[0][1],2:(m[0][2]+m[1][2])/2,3:-1,**p}
    aus=(8,9,10)
    rows=[i for i in range(e) if i not in aus]
    cols=[j for j in range(e) if j not in w]+[e+j for j in aus]+[7,e,'r']
    assert len(rows)==len(cols)==len(set(cols))
    def leer():return dict.fromkeys(cols+[-1],I(0))
    M={i:leer() for i in rows}
    for i in rows:M[i][-1]=iv(ziel.get(i,0))
    slope={i:Q() for i in M}
    # Variable in Spalte 7 ist t7-7. Xj = wj*tj fuer j=8...10.
    for (i,j),v in g.items():
        if not v or i not in M:continue
        for k in ((i,j) if j in M else (i,)):
            c=v if k==i else -v
            if j in (7,e):
                M[k][j]+=c*w[j]
                M[k][-1]+=c*w[j]*(t[i]-(7 if j==7 else 0))
            elif j in w:
                M[k][-1]-=c*w[j]*(t[j]-t[i])
                if j>e:
                    slope[k]-=c*w[j]
                    M[k]['r']+=c*w[j]*Q(-1 if j==e+1 else 1,10**12)
            elif j in aus:
                M[k][e+j]+=c
                if i==7:
                    M[k][j]-=c*7
                    M[k][7]-=c*I(0,1)
                else: M[k][j]-=c*t[i]
            else:M[k][j]+=c*(t[j]-t[i])
    M[7][7]-=S
    # (J20-J17)/eps. Gleich grosse Endgewichte der zwei Hilfsenden.
    assert g[17,e+1]==g[20,e+2]==1 and (17,e+2) not in g and (20,e+1) not in g
    for j in range(e+1):assert g.get((20,j),0)-g.get((17,j),0)==(EPS if j==18 else 0)
    assert w[17]==w[20]==0 and TAU[17]==TAU[20]
    M[20]=leer()
    M[20][18]=t[18]-t[17]
    M[20]['r']=I(H/(2*EPS*10**12))
    M[20][-1]=d*(1+sum(v*w[j]/K for (i,j),v in g.items() if i==20 and j in w))
    for (i,j),v in g.items():
        if i==20 and j not in w:M[20][j]-=d*v/K
    mat=[[m[j] for j in cols+[-1]] for m in M.values()]
    assert M[20][-1].l>0 and m[0][:2]==m[1][:2] and m[0][2]<m[1][2]
    # Nur die beiden rechten Seiten 2 und 20 verwenden die herausgezogene
    # D-Abhängigkeit. Alle übrigen Vorkommen bleiben intervallwertig.
    slopes=[Q()]*len(M)
    slopes[rows.index(2)]=(m[1][2]-m[0][2])/2
    j20=rows.index(20)
    val=M[20][-1]
    mat[j20][-1]=I((val.l+val.h)/2)
    slopes[j20]=(val.h-val.l)/2
    slope[20]=Q()
    broad=[row[:-1]+[row[-1]+slope[i]*I(-8,9)+(Z if i==3 else 0)] for i,row in zip(rows,mat)]
    v0,_=solve(slopes,broad,[list(leer().values()) for _ in M])
    v=dict(zip(cols,v0))
    P=invers([row[:-1] for row in mat])
    def bound(obj,z=0,mu=0):
        q=[sum(row[k]*obj.get(j,0) for row,j in zip(P,cols)) for k in range(len(rows))]
        assert all(type(x)==Q for x in q)
        dq=abs(sum(u*w for u,w in zip(q,slopes)))
        rhs=[row[-1] for row in mat]
        # Z in row 3 pulled out separately
        j=rows.index(3)
        b=dot(q,rhs)+I(-dq,dq)+(z+q[j])*Z
        k=sum(qi*slope[i] for qi,i in zip(q,rows))

        b+=(k+mu)*I(-8,9)
        for j,col in zip(cols,zip(*mat)):
            b+=(obj.get(j,0)-dot(q,col))*v[j]
        return b
    assert 7+v[7].l>Q('6.9999')
    b=Q('13.63') if s<0 else Q('13.47')
    lam=Q('6.9999')
    lo=bound({'r':1,e+10:-b,10:lam*b},mu=-Q('.707'))
    hi=bound({'r':1,10:Q('27.52') if s<0 else Q('27.18')},mu=-Q('.707'))
    # Positivitaet von w10 und Y = X10 - lam*w10 >= 0.
    zl=bound({e+10:Q('-.4'),10:Q('.4')*lam},z=1)
    zh=bound({10:Q('.807')},z=1)
    return I(zl.l,zh.h),I(lo.l,hi.h)

def pruefe():
    # I1.19, Schranken.md, erste vier Multiplikatoren und mittlere Enduhr <=17.
    for s in (-1,1):
        Z=I('-3.1','-2.7')
        for _ in range(2):
            z,q=aufbau(s,Z)
            assert Z.l<z.l<z.h<Z.h
            print('N',25+(s+1)//2,'Z x 10^6',z.ints(10**6),'B x 10^6',q.ints(10**6))
            Z=I(*z.ints(10**6))/10**6
        A=Q(19,6)+(9-2-Q(32,S))/8-1+(1+Q(1,S))*z
        print('A3 x 10^6',A.ints(10**6))
        l,h,r,t=map(Q,('.198','.225','8.66','9.03') if s<0 else ('.115','.144','4.72','5.13'))
        assert l<A.l<=A.h<h and r<q.l<=q.h<t
        assert q.l>4*Q('.707') # U=V wuerde B<2.828 erfordern.
if __name__=='__main__':pruefe()
