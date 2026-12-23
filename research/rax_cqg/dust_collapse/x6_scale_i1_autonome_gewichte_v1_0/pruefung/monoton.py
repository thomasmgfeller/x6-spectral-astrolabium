# SPDX-License-Identifier: Apache-2.0
"""I1.15. Einschluss der skalaren Gleichung für vollständige Parameterintervalle."""
import sys
from pathlib import Path
from math import lcm
if not __debug__: raise SystemExit('Ohne -O ausführen.')
R=Path(__file__).resolve().parent
I4=R.joinpath(*(['ref']*12))
sys.path[:0]=[str(R),str(I4),str(I4/'old'/'i13')]
from schalter import GRENZEN,schalte
from intervalle import I,iv
from basis import vorschlag,B
from auswahl import Q,regel,quellen,S,K,H,W7,TAU,AUS
def ab(x):return max(abs(x.l),abs(x.h))
def mid(x):return (x.l+x.h)/2
def rund(x):return x.raster(10**45)
def uhren(s,g,f,Z,p):
    t={0:I(0),1:I(1),2:I(2+Q(32,S)),3:Q(19,6)+Z/S,**{j:TAU[j]+iv(p[j])/K for j in TAU}}
    dt={j:I(Q(int(j==3),S)) for j in t}
    for j in f:
        row={i:v for (i,k),v in g.items() if k==j and v}
        A=sum(row.values())
        sig=s if j==21 else 1 if j==11 or j>=23 else -1
        # Einschluss am Mittelpunkt, dann ueber die implizite Ableitung
        V=I(sum(c*mid(t[i]) for i,c in row.items()))
        C=I(19+sum(c*mid(t[i])**2 for i,c in row.items()))
        q=mid(rund((V+sig*(V*V-A*C).sqrt())/A if A else C/(2*V)))
        F=19+sum(c*(q-t[i])*(q-t[i]) for i,c in row.items())
        G=sum(c*(q-t[i]) for i,c in row.items())
        radius=ab(F)/(sig*G).l
        assert sig*G.l>0 and (sig*G).l>2*abs(A)*radius,(j,G,float(radius))
        u=I(q-radius,q+radius)
        # F(q), dF/du = 2G. Newton-Einschluss gilt fuer die gewaehlte Wurzel.
        t[j]=rund(q-F/(2*(G+A*(u-q))))
        Gj=sum(c*(t[j]-t[i]) for i,c in row.items())
        assert (sig*Gj).l>0
        dt[j]=rund(sum(c*(t[j]-t[i])*dt[i] for i,c in row.items())/Gj)
    return t,dt

def system(s,typ,Z):
    e,g,f,w=regel(s)
    g={k:v for k,v in g.items() if v}
    lo,hi=GRENZEN[typ]
    d=I(lo,hi)/10**6
    a=I('-1.5e-9','1.5e-9')
    p=quellen(a,d)
    t,dt=uhren(s,g,f,Z,p)
    # Gemeinsamer Faktor u in [-1,1] fuer die affine D-Abhaengigkeit.
    pairs=list(zip(*(schalte(typ,D,s,0)[:3] for D in (lo,hi))))
    ziel={i:I((L+U)/2) for i,(L,U) in enumerate(pairs)}
    slopes={i:(U-L)/2 for i,(L,U) in enumerate(pairs)}
    ziel.update(p)
    ziel[3]=Z-I('.99','1.01')
    cols=[j for j in range(e) if j not in w]+[e+j for j in AUS]+[7,e]
    rows=[i for i in range(e) if i not in (7,*AUS)]
    def leer():return dict.fromkeys(cols+[-1],I(0))
    M={i:leer() for i in rows}
    D={i:leer() for i in rows}
    for i in rows:
        M[i][-1]=iv(ziel.get(i,0))
        D[i][-1]=I(int(i==3))
    for (i,j),v in g.items():
        if i not in M:continue
        for k in ((i,j) if j in M else (i,)):
            c=v if k==i else -v
            if j in (7,e):
                M[k][j]+=c*w[j]
                M[k][-1]+=c*w[j]*t[i]
                D[k][-1]+=c*w[j]*dt[i]
            elif j in w:
                M[k][-1]-=c*w[j]*(t[j]-t[i])
                D[k][-1]-=c*w[j]*(dt[j]-dt[i])
            elif j in AUS:
                M[k][e+j]+=c
                M[k][j]-=c*t[i]
                D[k][j]-=c*dt[i]
            else:
                M[k][j]+=c*(t[j]-t[i])
                D[k][j]+=c*(dt[j]-dt[i])
    M[20]=leer()
    D[20]=leer()
    M[20][18]=t[18]-t[17]
    c20=1+sum(v*w[j]/K for (i,j),v in g.items() if i==20 and j in w)
    M[20][-1]=I(mid(d)*c20)
    slopes[20]=(hi-lo)*c20/(2*10**6)
    D[20][18]=dt[18]-dt[17]
    for (i,j),v in g.items():
        if i==20 and j not in w:M[20][j]-=d*v/K
    assert len(rows)==len(cols)==e-4
    return [slopes.get(i,Q(0)) for i in rows],cols,t,dt,[[m[j] for j in cols+[-1]] for m in M.values()],[[m[j] for j in cols+[-1]] for m in D.values()]

def invers(M):
    A=[[mid(x) for x in row] for row in M]
    den=lcm(*(v.denominator for row in A for v in row))
    u=vorschlag([[int(v*den) for v in row] for row in A],den)
    return [[Q(x,B) for x in row] for row in u]

def dot(u,v):return sum((x*y for x,y in zip(u,v,strict=True) if x and y),I(0))
def mv(A,v):return [rund(dot(row,v)) for row in A]

def solve(slopes,mat,dm):
    A=[row[:-1] for row in mat]
    b=[row[-1] for row in mat]
    P=invers(A)
    C=[[ab(rund(int(i==j)-dot(row,col))) for j,col in enumerate(zip(*A))] for i,row in enumerate(P)]
    def eins(rhs,slopes=None):
        x=[mid(v) for v in mv(P,[mid(q) for q in rhs])]
        y=[ab(v) for v in mv(P,[v-dot(row,x) for v,row in zip(rhs,A)])]
        if slopes:
            y=[z+abs(sum(a*b for a,b in zip(row,slopes))) for z,row in zip(y,P)]
        rad=[d+Q('1e-35') for d in y]
        for it in range(36):
            need=[v+sum(c*r for c,r in zip(row,rad)) for row,v in zip(C,y)]
            if all(d<r for r,d in zip(rad,need)):break
            rad=[-(-v*Q(101,100)*10**42//1)*Q(1,10**42) for v in need]
        else:raise ArithmeticError(('Radius',max(map(float,rad)),max(map(float,y))))
        return [I(a-r,a+r) for a,r in zip(x,rad)]
    v=eins(b,slopes)
    dv=eins([row[-1]-dot(row[:-1],v) for row in dm])
    return v,dv

def test(typ,s,Z):
    e,g,f,w=regel(s)
    slopes,cols,t,dt,M,D=system(s,typ,Z)
    u,du=solve(slopes,M,D)
    v=dict(zip(cols,u));dv=dict(zip(cols,du))
    r=sum(c*(v[e+j]-v[j]*v[7]) for (i,j),c in g.items() if i==7 and c)
    r-=W7*sum(c*(v[7]-t[i]) for (i,j),c in g.items() if j==7 and c)
    r-=S*(v[7]-7)
    dr=sum(c*(dv[e+j]-dv[j]*v[7]-v[j]*dv[7]) for (i,j),c in g.items() if i==7 and c)
    dr-=W7*sum(c*(dv[7]-dt[i]) for (i,j),c in g.items() if j==7 and c)
    dr-=S*dv[7]
    return r,dr

def pruefe(m,s):
    j=range(-32,34,6)
    assert len(j)==11 and j[-1]+6==34
    hull=[test(m,s,I(i,i+6))[1] for i in j]
    der=I(min(v.l for v in hull),max(v.h for v in hull))
    a=test(m,s,I(0))[0]
    assert 13000<der.l and der.h<27500
    assert 56000<a.l and a.h<61000
    # Mittelwertsatz, -5 < Z* < -2
    assert a.h-5*der.l<0<a.l-2*der.h
    print(m, 25+(s+1)//2, '| R7(0)',a.ints(1),'| dR7/dZ',der.ints(1),flush=True)
if __name__=='__main__':
    for m in 'LBU':
        for s in (-1,1):pruefe(m,s)
    print('PASS | 66 Teilintervalle, 6 Stützwerte bei Z=0. Je genau eine Nullstelle in (-5,-2).')
