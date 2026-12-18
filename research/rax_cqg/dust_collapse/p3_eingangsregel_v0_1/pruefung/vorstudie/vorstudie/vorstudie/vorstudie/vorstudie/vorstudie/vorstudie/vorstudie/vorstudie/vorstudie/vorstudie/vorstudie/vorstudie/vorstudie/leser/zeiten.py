# SPDX-License-Identifier: Apache-2.0
"""Alleinige Fallangaben sind die frühe Zeitmessung, Fehler und Last an 3."""
import sys,json
from pathlib import Path
from functools import lru_cache
from math import comb
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))
from intervall import *
DATA=json.loads((ROOT/'struktur.json').read_text())
S=num(DATA['s']);K=DATA['K'];Z=tuple(DATA['Z']);TAU=list(map(num,DATA['tau']))
FIX=num(Q(1,2**20))
PRE=(0,1,2,3,4,5,6,7,11,12,13,14,15,16,17,18,19,20,22)
TIMES=PRE[3:]
TARGET=(4,11,12,13,14,16,18,19)
CHAIN=(8,9,10)
COL=(4,5,6,11,12,13,14,16,18,19,21,23,8,9,10)
ROWS=TIMES+(21,23)
DOMAIN=I(0,B//100)
def cell(a,e):
    v=num(a);r=num(e)
    if r.a<0:raise ValueError('Fehlerradius')
    return I(v.a-r.b,v.b+r.b)
def parse(y):
    allowed={'zeiten','fehler','W'}
    spring='feder'in y
    if spring:
        if type(y['feder'])!=list or len(y['feder'])!=2 or not all(type(j)==int and j>0 for j in y['feder']):raise ValueError('Feder')
        allowed.add('feder')
    nodes=(1,2)+TIMES if spring else TIMES
    if set(y)not in (allowed,allowed|{'differenz','differenzfehler'}):raise ValueError('Messfelder')
    if set(y['zeiten'])!={str(i)for i in nodes}:raise ValueError('Ereignisse')
    t={0:ZERO,1:ONE,2:num(2+Q(32,K))}
    t.update({int(i):cell(v,y['fehler'])for i,v in y['zeiten'].items()})
    diff=t[17]-t[20]
    if 'differenz'in y:
        diff=diff.meet(cell(y['differenz'],y['differenzfehler']))
        if diff is None:raise ValueError('Differenz widerspricht Zeiten')
    return t,diff,num(y['W'])
@lru_cache(None)
def graph(n):
    G=[(a,j,num(c))for a,j,c in DATA[str(n)]]
    E={(a,j) for a,j,c in G}
    for i in range(n):E.update({(a,j)for a,l in E for h,j in E if l==h==i})
    assert {a for a,j in E if j==8}==set(PRE)
    assert (7,10) in E and all(j in CHAIN for a,j,c in G if a in CHAIN)
    assert all(a in PRE or a==21 for a,j,c in G if j in (21,23))
    if n==26:
        assert {(a,c.a,c.b)for a,j,c in G if j==23}=={(a,c.a,c.b)for a,j,c in G if j==24}
        assert [(j,c.a,c.b)for a,j,c in G if a==23]==[(j,c.a,c.b)for a,j,c in G if a==24]
    links={i:[(a,c)for a,j,c in G if j==i]for i in (21,23,8,9,10)}
    return G,E,links
def roots(n,t,i):
    G,E,links=graph(n)
    a=sum(c for j,c in links[i])
    h=sum(c*t[j]for j,c in links[i])
    m=19+sum(c*t[j]*t[j]for j,c in links[i])
    d=h*h-a*m
    if d.b<0:return []
    v=d.sqrt()
    cutoff=max(t[j].a for j,l in E if l==i)
    return [(sign,z)for sign,z in [('-', (h-v)/a),('+',(h+v)/a)]if z.b>cutoff]
def system(n,t,diff,W,spring):
    G,E,links=graph(n)
    T=n-1
    if n==26:t[24]=t[23]
    v={i:t[i]-u for i,u in zip(Z,TAU)}
    P={i:K*sum((int(i==j)-num(Q(1,5)))*v[j]for j in Z)for i in Z}
    P[3]=K*(t[3]-num(Q(19,6)))+2048-W
    P[7]=K*(t[7]-7)
    M=[];b=[]
    rows=ROWS
    if spring:
        rows=(1,2)+tuple(i for i in ROWS if i!=7)
        P[1]=spring[0]*(t[1]-1)
        P[2]=spring[1]*(t[2]-num(2+Q(32,K)))
    for i in rows:
        row=[ZERO]*19
        if i==17:
            # Differenzzeile 17 minus 20, gemeinsamer Faktor aus der Zeitdifferenz.
            rhs=-K*diff
            for a,j,c in G:
                if a!=20 or j in Z:continue
                if j in (7,T):rhs-=diff*c*(S if j==7 else FIX)
                else:row[COL.index(23 if j==24 else j)]+=diff*c
            row[COL.index(18)]+=num('1e-11')*(t[18]-t[17])
        else:
            indices=(7,8,9,10) if i==7 else (i,)
            rhs=P.get(i,ZERO)
            for a,j,c in G:
                factor=int(a in indices)-int(j in indices)
                if not factor or j in Z:continue
                k=c*factor
                if j==T:
                    row[-1]+=k*FIX
                    rhs+=k*FIX*t[a]
                elif j in CHAIN:
                    row[COL.index(j)]-=k*t[a]
                    row[15+j-8]+=k
                elif j in (1,2,3,7):rhs-=k*(t[j]-t[a])*(S if j==7 else num('0.125'))
                else:row[COL.index(23 if j==24 else j)]+=k*(t[j]-t[a])
        M.append(row);b.append(rhs)
    if spring:
        # Die 19 Gleichungen enthalten weder die Zeile 7 noch die Randgleichungen.
        A,D,defect=affine([row+[ZERO]for row in M],b,19)
        return A[:-1],None,defect
    return affine(M,b,COL.index(10))
def state(A,D,x):
    return [a+b*x for a,b in zip(A,D)]
def calc(n,t,A,D,x,allrows=False):
    z=state(A,D,x)
    w=dict(zip(COL,z))
    tm=t.copy()
    for j in (CHAIN if allrows else (8,9)):tm[j]=z[15+j-8]/w[j]
    links=graph(n)[2]
    digits={};rhs={}
    for i in (CHAIN if allrows else (8,9)):
        digits[i]=w[i]/S-tm[i]+tm[i-1]
        E=19+sum(c*(tm[i]-tm[a])*(tm[i]-tm[a])for a,c in links[i])
        rhs[i]=sum(c*(z[15+j-8]-w[j]*tm[a])for j in range(i,11)for a,c in links[j]if a not in range(i,j))-S*E/2
    if allrows:return z,w,tm,digits,rhs
    u=w[8];v=w[9]
    return (rhs[8]*digits[9]-rhs[9]*digits[8])*u*u*u*v*v

@lru_cache(None)
def interpolation():
    # Acht exakte Stützstellen x=i/800 mit i=0..7, normiert auf [0,1].
    m=7
    v=[[Q(comb(m,j)*i**j*(8-i)**(m-j),8**m) for j in range(8)]+[Q(i==j)for j in range(8)]for i in range(8)]
    for i in range(8):
        p=v[i][i];assert p
        v[i]=[x/p for x in v[i]]
        for j in range(8):
            if i!=j:
                q=v[j][i];v[j]=[a-q*b for a,b in zip(v[j],v[i])]
    return [[num(a)for a in r[8:]]for r in v]
def split(v):
    a=[v[0]];b=[v[-1]]
    while len(v)>1:
        v=[(x+y)/2 for x,y in zip(v,v[1:])]
        a.append(v[0]);b.append(v[-1])
    return a,b[::-1]
def bracket(f,stats):
    samples=[f(pt(B*i//800))for i in range(8)]
    co=[sum(a*b for a,b in zip(row,samples))for row in interpolation()]
    todo=[(DOMAIN,co,0)];out=[]
    while todo:
        x,c,dep=todo.pop()
        if not span(c).zero():continue
        require(dep<=12,'Unterteilung')
        der=span(7*(b-a)/pt(x.width()) for a,b in zip(c,c[1:]))
        if der.zero():
            a,b=split(c)
            todo.extend([(I(x.a,x.mid()),a,dep+1),(I(x.mid(),x.b),b,dep+1)])
            continue
        # Sekantenvorschläge. Allein die Intervallschranke entscheidet.
        stats['tiefe']=max(dep,stats['tiefe'])
        a=x.a;b=x.b
        fa=c[0].mid();fb=c[-1].mid()
        for _ in range(17):
            u=b-fb*(b-a)//(fb-fa) if fa!=fb else x.mid()
            if not x.a<=u<=x.b:u=x.mid()
            fu=f(pt(u))
            y=x.meet(pt(u)-fu/der)
            if y is None:break
            a,fa,b,fb=b,fb,u,fu.mid()
            old=x.width();x=y
            if fu.zero() or x.width()>=old and a==b:break
        else:
            out.append(x);continue
        if y is not None:out.append(x)
    return out
def evaluate(n,t,diff,W,spring):
    A,D,defect=system(n,t,diff,W,spring)
    stats={'defekt':defect,'tiefe':0,'wurzeln':0}
    if spring:
        if any(v.b<=0 or v.a>=B for v in A[:15]):return [],'Gewicht',stats
        require(all(v.a>0 for v in A[12:15]),'Kettengewicht')
        tm={**t,n-1:A[-1]}
        tm.update({i:A[15+i-8]/A[12+i-8]for i in CHAIN})
        if any(tm[i].a>=tm[j].b for i,j in graph(n)[1]):return [],'Ordnung',stats
        return [([A[COL.index(i)]for i in TARGET],None,A[14])],'Kandidat',stats
    whole=state(A,D,I(0,B))
    if any(v.b<=0 or v.a>=B for v in whole[:15]):return [],'Gewicht',stats
    # w10 in (0,1), z10 - w10 t7 ist affin und muss positiv sein.
    require((A[17]+(D[17]-t[7])*I(B//100,B)).b<0,'Obergrenze w10')
    u=state(A,D,DOMAIN)
    require(u[12].a>0 and u[13].a>0,'Gewichte 8 oder 9')
    roots_x=bracket(lambda x:calc(n,t,A,D,x),stats)
    stats['wurzeln']=len(roots_x)
    kept=[]
    for x in roots_x:
        if x.b<=0:continue
        require(x.a>0,'Nullgewicht')
        z,w,tm,d,r=calc(n,t,A,D,x,True)
        if any(a.b<=0 or a.a>=B for a in w.values()):continue
        tm[n-1]=z[-1]
        if any(tm[i].a>=tm[j].b for i,j in graph(n)[1]):continue
        if not (r[8]*d[10]-r[10]*d[8]).zero():continue
        if not (r[9]*d[10]-r[10]*d[9]).zero():continue
        require(any(not d[j].zero()for j in CHAIN),"κ unbestimmt")
        kval=None
        for j in CHAIN:
            if not d[j].zero():
                cand=r[j]/d[j]
                kval=cand if kval is None else kval.meet(cand)
                if kval is None:break
        if kval is None:continue
        kept.append(([w[i]for i in TARGET],kval,x))
    return kept,'Kandidat'if kept else 'Konsistenz',stats
def read(y):
    base,dt,W=parse(y);spring=y.get('feder')
    outcomes={};solutions=[]
    try:
        for n in (25,26):
            for sa,u in roots(n,base,21):
                t={**base,21:u}
                rr=roots(n,t,23)
                require(len(rr)==1,'Zweige 23')
                for sb,v in rr:
                    token=str(n)+sa+sb
                    sol,reason,metrics=evaluate(n,{**t,23:v},dt,W,spring)
                    outcomes[token]=dict(status=reason,**metrics)
                    solutions+=sol
    except Offen as error:return dict(offen=str(error))
    if not solutions:return dict(offen='unverträglich')
    return dict(gewichte={str(i):span(v[0][l]for v in solutions).pack()for l,i in enumerate(TARGET)},
      kappa=None if spring else span(v[1]for v in solutions).pack(),x=span(v[2]for v in solutions).pack(),zweige=outcomes,
      anzahl=len(solutions),skala='1e-48')
if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions erforderlich')
    print(json.dumps(read(json.load(sys.stdin,parse_float=str)),indent=2,ensure_ascii=False))
