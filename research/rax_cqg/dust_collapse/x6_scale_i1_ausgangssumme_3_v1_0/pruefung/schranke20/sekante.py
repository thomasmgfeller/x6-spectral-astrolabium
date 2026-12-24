# SPDX-License-Identifier: Apache-2.0
"""Sekanten einer Familie stationärer Lösungen mit zwei Hilfsuhren."""
from pathlib import Path
import sys
if not __debug__: raise SystemExit('Ohne -O starten.')
R=Path(__file__).resolve().parent.parent/'ref'
sys.path.insert(0,str(R/'lokal19'))
from lokal import system, schalte
from monoton import I,Q,uhren,quellen,regel,ab,rund,mid,dot,mv,invers,S,K,H,W7,TAU,AUS
from auswahl import EPS

def graph(s):
    e,g,f,w=regel(s)
    ne,c,nf,_,_,_,_,_=system(s,schalte('L',1941,s,0)[:3],Q(1941),Q(),Q(2049),Q(-3))
    assert ne==e and nf==f
    w={**w,e:H/2,e+1:H/4,e+2:H/4}
    g={ij:v for ij,v in c.items() if v}
    assert all(g.get((20,j),0)-g.get((17,j),0)=={18:EPS,e+1:-1,e+2:1}.get(j,0)
               for j in range(e+3))
    assert all(g.get((i,e+1),0)==g.get((i,e+2),0) for i in range(e) if i not in (17,20))
    assert g[17,e+1]==g[20,e+2]==1 and (17,e+2) not in g and (20,e+1) not in g
    assert g[20,18]==1 and w[17]==w[20]==0 and w[7]==W7
    assert {j for i,j in g if i==7}==set(AUS)
    assert all(j>=e or j in AUS for i,j in g if i in AUS)
    return e,g,f,w

def t7_grenze(e,g,w,t):
    # J15 -> t7. J11,J12,J14 -> X8,X9,X10. J7 verfeinert.
    X={}
    def R(i):
        return sum((c*((X[j]-t[i]*wt[j]) if j in AUS else wt[j]*(t[j]-t[i])) for (k,j),c in g.items() if k==i),I(0))-wt[i]*sum(c*(t[i]-t[k]) for (k,j),c in g.items() if j==i)
    t=t.copy()
    wt={i:I(w[i]) if i in w else I(0,1) for i in range(e)}
    assert not any((i,j) in g for r,i in enumerate((11,12,14)) for j in AUS[r+1:])
    for _ in range(3):
        if 7 not in t:
            t[7]=I(0)
            t[7]=rund(-R(15)/(g[15,7]*W7))
        for i,j in [(11,8),(12,9),(14,10)]:
            X[j]=I(0)
            X[j]=rund(-R(i)/g[i,j])
        t[7]=rund(7+R(7)/S)
    return t[7]

def solve(mat,rhs):
    # Inverse am Mittelpunkt dient nur als Vorschlag. Positiver Radius
    # und strikte Zeilenungleichungen beweisen die Kontraktion.
    P=invers(mat)
    C=[[ab(rund(int(i==j)-dot(row,col))) for j,col in enumerate(zip(*mat))] for i,row in enumerate(P)]
    for right in rhs:
        x=[mid(v) for v in mv(P,[mid(q) for q in right])]
        y=[ab(v) for v in mv(P,[v-dot(row,x) for v,row in zip(right,mat)])]
        rad=[d+Q('1e-35') for d in y]
        for it in range(36):
            need=[v+sum(c*r for c,r in zip(row,rad)) for row,v in zip(C,y)]
            if all(d<r for r,d in zip(rad,need)):break
            rad=[-(-v*Q(101,100)*10**42//1)*Q(1,10**42) for v in need]
        else:raise ArithmeticError(('Radius',max(map(float,rad)),max(map(float,y))))
        yield [I(a-r,a+r) for a,r in zip(x,rad)]

def probe(s,zz,Tmax):
    e,g,f,w=graph(s)
    d=I(1901,2050)/10**6
    p=quellen(I('-1.5e-9','1.5e-9'),d)
    t,dz=uhren(s,g,f,zz,p)
    tt=t7_grenze(e,g,w,t)
    hp={15:0,17:Q(1,2),20:Q(1,2),22:-1}
    da={i:I(Q(hp.get(i,0),K)) for i in (0,1,2,3,*TAU)}
    for j in f:
        G={i:v*(t[j]-t[i]) for (i,k),v in g.items() if k==j}
        da[j]=rund(sum(v*da[i] for i,v in G.items())/sum(G.values()))
    wt={i:I(w[i]) if i in w else I(0,1) for i in range(e+3)}
    # Kinder und 21 mit der Hauptuhr über ihre eigenen Reaktionsgleichungen.
    for i in reversed([21,*range(23,e)]):
        wt[i]=rund(sum(v*wt[j]*((I(0,Tmax) if j==e else t[j])-t[i]) for (k,j),v in g.items() if k==i)/sum(v*(t[i]-t[k]) for (k,j),v in g.items() if j==i))
    dq=[da,dz,dict.fromkeys(t,I(0))]
    cols=[j for j in range(e) if j not in w]+[e+j for j in AUS]+[7,e]
    rows=[i for i in range(e) if i not in (7,*AUS)]
    assert len(rows)==len(cols)==e-4
    A={i:dict.fromkeys(cols,I(0)) for i in rows}
    rhs=[{i:I(hp.get(i,0)) for i in rows},{i:I(int(i==3)) for i in rows},{i:I(0) for i in rows}]
    # Spalten für die Sekanten in a, Z und delta=(V-U)/2, bei fester Summe.
    rhs[2][17]=I(H/4)
    for (i,j),v in g.items():
        if i not in A:continue
        for h in ((i,j) if j in A else (i,)):
            c=v if h==i else -v
            if j in (7,e):A[h][j]+=c*w[j]
            elif j in AUS:
                A[h][e+j]+=c
                A[h][j]-=c*t[i]
            elif j not in w:
                A[h][j]+=c*(t[j]-t[i])
            for r,y in zip(rhs,dq):
                r[h]+=c*(y[i]-y.get(j,I(0)))*wt[j]
    # Anstelle von J20 die exakte, durch epsilon geteilte Differenz zu J17.
    A[20]=dict.fromkeys(cols,I(0))
    A[20][18]=t[18]-t[17]
    for (i,j),v in g.items():
        if i==20 and j not in w:A[20][j]-=d*v/K
    for r,y in zip(rhs,dq):
        r[20]=(y[17]-y[18])*I(0,1)
    rhs[2][20]-=H/(2*EPS)
    mat=[[A[i][j] for j in cols] for i in rows]
    response=[]
    for y,x in zip(dq,solve(mat,[[r[i] for i in rows] for r in rhs]),strict=True):
        du=dict(zip(cols,x))
        D=sum(v*(du[e+j]-du[j]*tt-I(0,1)*du[7]) for (i,j),v in g.items() if i==7)
        D-=W7*sum(v*(du[7]-y[i]) for (i,j),v in g.items() if j==7)
        D-=S*du[7]
        response.append(D)
    return [tt]+response

def pruefe(s,Tmax):
    zz=I('-3.1','-2.75')
    t7,A,B,C=probe(s,zz,Tmax)
    assert Q('6.9995')<t7.l<=t7.h<Q('7.0005')
    assert A.h<0<B.l and C.h<0
    if Tmax==17:
        limits=[(-70000000,-66000000),(17700,23200),(-609*10**12,-589*10**12)]
    else:
        assert Tmax==250
        limits=[(-87000000,-35000000),(17700,23200),(-609*10**12,-589*10**12)]
    for (l,h),v in zip(limits,(A,B,C),strict=True):
        assert l<v.l<=v.h<h,(l,h,v.ints(1))
    dt=-A/B/S
    dA=dt*(S+1)
    dd=-A/C
    dz=-C/B/S
    if Tmax==17:
        assert Q('.00136')<dt.l<=dt.h<Q('.00185')
        assert 2860<dA.l<=dA.h<3864
        assert Q('-1.17e-7')<dd.l<=dd.h<Q('-1.08e-7')
        assert 12500<dz.l<=dz.h<15900
    else:
        assert Q('.0007')<dt.l<=dt.h<Q('.0024')
        assert Q('-1.5e-7')<dd.l<=dd.h<Q('-5e-8')
    print('N',25+(s+1)//2,'| Tmax',Tmax,'| C_a, C_Z, C_delta',A.ints(1),B.ints(1),C.ints(1))
    print('t3/a x 1e9, A3/a, delta/a x 1e12, t3/delta',dt.ints(10**9),dA.ints(1),dd.ints(10**12),dz.ints(1))
    # Getrennte Prüfung ohne den verengten Z-Bereich und ohne obere
    # Schranke für U und V. Nur der Hauptwert T bleibt beschränkt.
    if Tmax==250:
        _,a,b,c=probe(s,I(-32,34),Tmax)
        assert a.h<-34000000 and c.h<0 and ab(b)<66000
        print('Hauptuhr <=250 | ganzes Z-Intervall | C_a, C_Z, C_delta',a.ints(1),b.ints(1),c.ints(1))

if __name__=='__main__':
    for Tmax in (17,250):
        for s in (-1,1):pruefe(s,Tmax)
    print('PASS | Exakte Sekanten der stationären Reaktionen. Die Hilfsuhrensumme ist im Paar konstant, ihr Wert ist frei.')
