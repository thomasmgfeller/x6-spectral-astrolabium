# SPDX-License-Identifier: Apache-2.0
"""Herstellung der Rechenvorschrift vor jeder Eingabe. Keine Zeugen oder Lösungsdaten."""
import sys,json
from pathlib import Path
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'i13'))
from arithmetik import Q,S,C,Z,Poly,sym,bounds,transform,propose,lo,hi,M,tau,relation
from intervalle import I, roots
P={t:tuple(map(Q,b)) for t,b in {'L':('1938.81','1948.07'),'B':('1901','2050'),'U':('1940.9995','1941.002')}.items()}
def eingabe(typ,s,D):
    if typ=='B':
        h=(D-1901)/149
        return (-Q('.56644')-Q('.94265')*h,Q('4.03906')+Q('1.35873')*h,Q('.13682104')-Q('.40090710')*h+s*(Q('.02987304')+Q('.00038926')*h))
    assert typ in ('L','U')
    u=D-1941 if typ=='L' else Q(0)
    return Q('-.187'),Q('3.465'),Q('.3585245')+Q('.00635995')*u+s*(Q('.0298695')+Q('.00004045')*u)
def aufbau(s):
    # Der signalisierte Anschluss legt die Kinderzahl fest.
    m=(3+s)//2
    n=24+m
    E,edges=relation(n,M)
    cols={j:{i:Q(h,C)for i,k,h in edges if k==j} for j in range(n)}
    F=[4,5,6,11,12,13,14,16,18,19,21,*range(23,n-1)]
    fix={0:0,1:1,2:2+Q(32,S),2*n-1:Q(1,2**20)}
    for i,h in zip(Z,tau['H']['32'],strict=True):fix[i]=Q(h)
    for i in (*range(4),7,*Z):fix[n+i]=Q(M[str(n)]['fixed'][str(n+i)])
    free=sorted(set(range(2*n))-fix.keys())
    # Leere Anfangsgewichte, t3 und t7 auf der Referenz, d=0 als Rechenursprung.
    t={i:I(h)for i,h in fix.items() if i<n}
    t[3]=I(Q(19,6));t[7]=I(7)
    for j in F:
        vals=roots(cols[j],t)
        admissible=[v for v in vals if v.l>max(t[i].h for i,k in E if k==j)]
        assert len(admissible)==(2 if j in (18,21) else 1)
        t[j]=admissible[-1 if j==21 and s==1 else 0]
    base=[(t[k].l+t[k].h)/2 if k in t else Q(0) for k in range(2*n)]
    base[n-1]=Q(7)
    for k,v in fix.items():base[k]=Q(v)
    z=list(map(Poly,base))
    D=sym(-4)
    p={15:Q(0),17:-D/Q(2*C*10**6),20:D/Q(2*C*10**6),22:Q(0)}
    for i,h in p.items():z[i]+=h/(2*S)
    for i,k in enumerate(free):z[k]+=sym(i)
    t,w=z[:n],z[n:]
    H={j:Poly(19) for j in F}
    J={i:Poly() for i in range(n-1) if i not in (8,9,10)}
    for i,j,h in edges:
        c=Q(h,C)
        if j in F:H[j]+=c*(t[j]-t[i])*(t[j]-t[i])
        if i in J:
            a=c*(t[j]-t[i]*w[j]) if j in (8,9,10) else c*w[j]*(t[j]-t[i])
            J[i]+=a
            if j in J:J[j]-=a
        else:assert j not in J
    for i in range(3):J[i]-=sym(i-3)
    for i,h in p.items():J[i]-=h
    J[3]-=S*(t[3]-Q(19,6))-1
    J[7]-=S*(t[7]-7)
    eq=list(H.values())+list(J.values())
    return eq,base,free,E
def spez(a,typ,s):
    l,h=P[typ]
    d=(l+h+(h-l)*sym(-1))/2
    sub=dict(zip(range(-4,0),[d,*eingabe(typ,s,d)],strict=True))
    out=[]
    for p in a:
        v=Poly()
        for k,c in p.items():
            t=Poly(c)
            for i in k:t=t*(sub[i] if i<0 else sym(i))
            v+=t
        out.append(v)
    return out
