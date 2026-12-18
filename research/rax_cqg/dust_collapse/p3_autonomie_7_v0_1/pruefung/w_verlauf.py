# SPDX-License-Identifier: Apache-2.0
"""Fortsetzung des A6-Nachweises stabil.py. Zusätzlich Steigungen bezüglich W.
Benötigt die unveränderten Dateien aus X6_Anfangsreaktionen neben diesem
Skript oder im als Argument angegebenen Ordner. Beide J bleiben verschieden.
"""
import sys
from pathlib import Path
if not __debug__:raise RuntimeError('Ohne -O ausführen')
if __name__=='__main__':
    sys.path.insert(0,str(Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path(__file__).resolve().parent))
from modell import graph, Z, S, Q, BASE, target, model, EPS
from anker import matrix, dot
from hashlib import sha256
from collections import defaultdict
import json

def derivatives(record):
    n=record['N']
    src,c,o=graph(n)
    assert src[16]=={0,1,2,15} and src[19]=={0,1,2,15,16}
    assert all(j not in src[3] and 3 not in src[j] for j in (16,19))
    T=n-1
    p=dict(zip(Z,[Q(0),Q(-1,10**14),Q(1,10**14),Q(0)],strict=True))
    j0=list(map(Q,record['J']))
    x={0:Q(0),1:Q(1),2:2+Q(32,S),n+T:Q(1,2**20)}
    for i in (0,1,2,3,7,*Z):x[n+i]=Q(model[str(n)]['fixed'][str(n+i)])
    for j,t in zip(Z,target['H']['32'],strict=True):x[j]=Q(t)+(p[j]+sum(p.values()))/S
    free=[j for j in range(2*n)if j not in x]
    assert free==record['variables']
    x.update({i:Q(v,10**72)for i,v in zip(free,record['center72'],strict=True)})
    F=[4,5,6,11,12,13,14,16,18,19,21,*range(23,T)]
    J=[i for i in range(n) if i not in (8,9,10,T)]
    assert len(F)+len(J)==len(free)==2*n-17
    d=(p[20]-p[17])/EPS
    assert d==Q(1,500)
    x.update({'alpha':d/S,'d':d,'W':2048,**{str(i):p[i] for i in Z if i!=20}})
    params=list(Z)+['alpha','d','W','15','17','22']
    def func(u):
        a=[Q(19)]*n
        b=[Q(0)]*n
        for j in range(n):
            for i,h in c[j].items():
                dt=u[j]-u[i]
                a[j]+=h*dt**2
                q=h*dt*u[n+j]
                b[i]+=q
                b[j]-=q
        b[3]-=S*(u[3]-Q(19,6))-(u['W']-2048)
        b[7]-=S*(u[7]-7)
        for i in range(3):b[i]-=j0[i]
        for i in Z:
            if i!=20:b[i]-=u[str(i)]
        # (J20-J17-p20+p17)/epsilon, algebraisch vor der Intervallrechnung.
        b[20]=u[n+18]*(u[18]-u[17])-u['alpha']*sum(h*u[n+j] for j,h in o[20].items())-u['d']
        return [a[j]for j in F]+[b[i]for i in J]
    f=func(x)
    columns={}
    for i in free+params:
        plus=func(x|{i:x[i]+1});minus=func(x|{i:x[i]-1})
        columns[i]=[(u-v)/2 for u,v in zip(plus,minus,strict=True)]
    B=matrix(list(zip(*(columns[i]for i in free),strict=True)))
    # Zwei Zusatzkontrollen der Hesse-Formen durch zentrale Differenzen.
    directions=[]
    for step in (2,5):
        delta={j:Q((step*l+3)%11-5) for l,j in enumerate(columns)}
        pp=func({i:a+delta.get(i,0) for i,a in x.items()})
        mm=func({i:a-delta.get(i,0) for i,a in x.items()})
        directions.append((delta,[p+m-2*z for p,m,z in zip(pp,mm,f,strict=True)]))
    result={}
    for i,v in zip(free,B,strict=True):
        deriv={j:abs(int(i==j)-dot(v,col))for j,col in columns.items()}
        H=defaultdict(Q)
        vf=dict(zip(F,v[:len(F)],strict=True))
        vj=dict(zip(J,v[len(F):],strict=True))
        beta=vj.pop(20)
        def quad(a,b,coeff):
            if a in columns and b in columns:
                H[a,b]+=coeff
                H[b,a]+=coeff
        for j in range(n):
            for h,r in c[j].items():
                q=r*vf.get(j,0)
                quad(j,j,q);quad(h,h,q);quad(h,j,-2*q)
                q=r*(vj.get(h,0)-vj.get(j,0))
                quad(n+j,j,q);quad(n+j,h,-q)
        quad(n+18,18,beta);quad(n+18,17,-beta)
        for j,h in o[20].items():quad('alpha',n+j,-beta*h)
        for delta,h2 in directions:
            assert dot(v,h2)==sum(a*delta[j]*delta[k] for (j,k),a in H.items())
        result[i]=(abs(dot(v,f)),deriv,{ab:abs(z)for ab,z in H.items()if z})
    # Der Stellwert tritt nur linear additiv in Zeile 3 auf.
    assert all(cols==int(i==len(F)+J.index(3)) for i,cols in enumerate(columns["W"]))
    assert all("W" not in ab for (_,_,H) in result.values() for ab in H)
    b={i:-dot(v,columns["W"]) for i,v in zip(free,B,strict=True)}
    return free,x,result,b

def limits(W,p,Kinv):
    # Kinv beschränkt 1−S/K für K≥S.
    dd=2*p/EPS
    return {'W':W,'alpha':(dd+Q(1,500)*Kinv)/S,'d':dd,
            **{str(j):p for j in Z if j!=20},
            **{j:(5*p+(Q(1,10**14)*Kinv if j in (17,20) else 0))/S for j in Z}}

def check(record):
    n=record['N']
    free,x,res,b=derivatives(record)
    prm=limits(Q(1,10),Q(1,10**21),Q(1,10))
    # Normen im Quader mit Koordinatenradien r_i. Aufrundung.
    def round_up(t):
        b=10**35
        return Q(-(-t*b//1),b)
    r={i:round_up(2*(f+sum(df[j]*h for j,h in prm.items()))) for i,(f,df,H)in res.items()}
    assert min(r.values())>0
    radii=prm|r
    contraction=[]
    for i,(f,df,H) in res.items():
        assert f+sum(df[j]*h for j,h in prm.items())<=r[i]/2
        lin=sum(df[j]*r[j]for j in free)
        quad=sum(h*radii[j]*radii[k] for (j,k),h in H.items())
        contraction.append((lin+quad)/r[i])
    q=max(contraction)
    gap=min(x[j]-x[i]-radii.get(i,0)-radii.get(j,0) for j,lst in graph(n)[0].items() for i in lst)
    wt=min(min(x[n+j],1-x[n+j])-r.get(n+j,0) for j in range(n) if j not in Z)

    assert q<(Q('0.364') if n==25 else Q('0.373')) and gap>Q('.09') and wt>Q('9e-8')
    assert r[21]<Q('1.55e-18')
    # v = b + T_x v, T = x − B R. Gewichtete Maximumsnorm mit Faktoren r_i.
    # Die bereits für den Fixpunktsatz ermittelte Schranke je Zeile reicht.
    vmax=max(abs(b[i])/r[i] for i in free)/(1-q)
    for j,low,upper in [(16,Q('3.04e-6'),Q('3.09e-6')),(19,Q('7.56e-8'),Q('7.64e-8'))]:
        i=n+j
        delta=contraction[free.index(i)]*r[i]*vmax
        assert low < b[i]-delta <= b[i]+delta < upper
        print('N',n,'w',j,'untere und obere Ableitungsschranke in 10^-15',
              (b[i]-delta)*10**15//1, -(-(b[i]+delta)*10**15//1))
    return x[21],r[21]
def run():
    blob=(BASE/'Anker.json').read_bytes()
    assert sha256(blob).hexdigest()=='bec2da9e0891626054a3523413a81bf237e58593c834186ef2f3ce7f51d492a6'
    u,v=json.loads(blob)
    (a,b),(c,d)=check(u),check(v)
    assert c-d-a-b>Q('0.000127')
    print('PASS | H, k=32. Für beide Ordnungen bei je festem Anfangstripel sind w16 und w19 lokal streng steigend in W.')
if __name__=='__main__':run()
