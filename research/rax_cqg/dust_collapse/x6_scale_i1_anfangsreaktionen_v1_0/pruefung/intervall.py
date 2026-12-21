# SPDX-License-Identifier: Apache-2.0
"""Stationäre Ergänzungen bei gemeinsamen J0 und J1. Python 3.12."""
import sys
from pathlib import Path
if not __debug__:raise RuntimeError('Ohne Optimierung starten.')
sys.path.insert(0,str(Path(__file__).resolve().parent))
from arithmetik import ROOT,M,tau,S,C,Z,relation,Poly,Q,lo,hi,sym,transform,bounds,propose,json
kerne=json.loads((ROOT/'Kerne.json').read_bytes())
A=10**48
def parameter(typ,n,d):
    k=10**6*d
    a,b=Q('-.187'),Q('3.465')
    if typ=='F':return (a,b),Q('.00045')
    if typ=='B':
        h=(k-1901)/149
        mu=Q('.13682104')-Q('.40090710')*h
        delta=Q('.02987304')+Q('.00038926')*h
        return (*parameter('W',n,d)[0],mu+(2*n-51)*delta),None
    if typ=='W':
        h=(k-1901)/149
        return (Q('-.56644')-Q('.94265')*h,Q('4.03906')+Q('1.35873')*h),Q('.00045')
    if typ in ('L','U'):
        u=k-1941 if typ=='L' else Q(0)
        mu=Q('.3585245')+Q('.00635995')*u
        delta=Q('.0298695')+Q('.00004045')*u
        return (a,b,mu+(2*n-51)*delta),None
    raise ValueError(typ)

def system(typ,n,left,right):
    assert n in (25,26) and isinstance(left,Q) and isinstance(right,Q)
    E,edges=relation(n,M)
    u=sym(-1)
    d=(left+right+(right-left)*u)/(2*10**6)
    ja,w10=parameter(typ,n,d)
    a,b=(kerne[f'{typ}{n}/{x}']for x in [left,right])
    assert len(a)==len(b)==2*n and all(type(i)==int for i in a+b)
    z=[(v+w+(w-v)*u)/(2*A) for v,w in zip(a,b,strict=True)]
    p={15:Q(0),17:-d/(2*C),20:d/(2*C),22:Q(0)}
    assert not sum(p.values())
    fix={0:0,1:1,2:2+Q(32,S),2*n-1:Q(1,2**20)}
    for i,h in zip(Z,tau['H']['32'],strict=True):
        fix[i]=Q(h)+p[i]/(2*S)
        assert not isinstance(fix[i],float)
    for i in (*range(4),7,*Z):
        fix[n+i]=Q(M[str(n)]['fixed'][str(n+i)])
    assert all(fix[n+i]==0 for i in Z)
    if w10 is not None:fix[n+10]=w10
    free=sorted(set(range(2*n))-fix.keys())
    for k,v in fix.items():z[k]=Poly(v)
    for k,j in enumerate(free):z[j]+=sym(k)
    t,w=z[:n],z[n:]
    out={8,9,10}
    assert all(i not in out or j in (9,10) for i,j in E)
    U=[4,5,6,11,12,13,14,16,18,19,21,*range(23,n-1)]
    F={j:Poly(19) for j in U}
    G={j:Poly() for j in U}
    J={i:Poly() for i in range(n-1) if i not in out}
    for i,j,num in edges:
        if i not in J and j not in J:continue
        c=Q(num,C)
        if j in U:
            dt=t[j]-t[i]
            F[j]+=c*dt*dt
            G[j]+=c*dt
        amt=c*(t[j]-t[i]*w[j]) if j in out else c*(t[j]-t[i])*w[j]
        if i in J:J[i]+=amt
        if j in J:J[j]-=amt
    J[3]-=S*(t[3]-Q(19,6))-1
    J[7]-=S*(t[7]-7)
    for j,a in p.items():J[j]-=a
    reaktion=J[2]
    for j,a in enumerate(ja):J[j]-=a
    eq=list(F.values())+[J[j] for j in J if j!=2 or len(ja)==3]
    assert len(free)==len(eq)==2*n-18+int(w10 is None)
    return eq,free,t,w,E,G,reaktion,d

def proof(typ,n,left,right,debug=False):
    eq,free,t,w,E,G,J2,d=system(typ,n,left,right)
    assert all(isinstance(v,(int,Q)) for p in eq for v in p.values())
    T=transform(eq)
    assert all(isinstance(v,(int,Q)) for p in T for v in p.values())
    r=propose(T)
    assert min(r)>0
    norm=image=Q()
    for j,row in enumerate(T):
        a,b,c=bounds(row,r)
        image=max(image,(a+b+c)/r[j])
        norm=max(norm,(b+2*c)/r[j])
    slack=min(min(lo(w[j],r),1-hi(w[j],r)) for j in range(n) if j not in Z)
    def gap(i,j):
        if j not in (8,9,10):return lo(t[j]-t[i],r)
        mi=w[i] if i in (8,9,10) else Poly(1)
        delta=lo(t[j]*mi-t[i]*w[j],r)
        return delta/(hi(mi,r)*hi(w[j],r))
    dt,i,j=min((gap(i,j),i,j) for i,j in E)
    def sharpen(q):
        return q+sum(q.get((j,),Q(0))*(p-sym(j)) for j,p in enumerate(T))
    def iv(q):
        v=sharpen(q)
        return lo(v,r),hi(v,r)
    x,y=w[16],w[19]
    R=(2*n-51)*(y-Q('.0252')*x-Q('.005476'))
    stats=[image,norm,slack,dt,*iv(J2),*iv(w[10]),*iv(x),*iv(y),iv(R)[0],*iv(t[21])]
    print(typ,n,left,right,*(format(float(v),'.10g') for v in stats),flush=True)
    if debug:print(i,j,[(k,float(lo(v,r))) for k,v in enumerate(w) if lo(v,r)<0])
    extra(typ,n,left,right,r,t,w,free,E,iv,d,J2,image,norm,slack,dt,R)
    assert image<1 and norm<1 and slack>0 and dt>0 and iv(R)[0]>0
    assert all(lo(-G[k],r)>0 for k in (16,19,18)) and lo((2*n-51)*G[21],r)>0
    assert lo(x-y,r)>0 and hi(x,r)<Q(1,8)
    return stats,r,free,T
PARTS={'F':list(map(Q,['1938.81','1948.07'])),'L':list(map(Q,['1938.81','1948.07'])),
       'U':list(map(Q,['1940.9995','1941.002'])),'W':list(map(Q,[1901,2050])),'B':list(map(Q,[1901,2050]))}

from lokal import kern, empfang, zustand, prognose

def fortsetzung(stamm,s):
    # Zwei unterscheidbare Ausgänge an 2. Der gemeinsame Stamm ist fest.
    assert s in (-1,1)
    eltern={4,5,6,21}
    vergangenheit=eltern|{i for i,j in stamm if j in eltern}
    kinder=set(range(23,24+int(s>0)))
    ende=max(kinder)+1
    return stamm|{(i,j) for i in vergangenheit for j in kinder}|{(i,ende) for i in vergangenheit|kinder}

def extra(typ,n,left,right,r,t,w,free,E,iv,d,J2,image,norm,slack,dt,R):
    assert image<Q('0.8') and norm<Q('0.0192')
    assert slack>Q('9.35e-8') and dt>Q('0.033') and iv(R)[0]>Q('.000026')
    tmin=Q(['5.227124249280','5.227252314849'][n-25])
    assert tmin<iv(t[21])[0]<=iv(t[21])[1]<tmin+Q('1e-12'), (n,tuple(str(int(z*10**16)) for z in iv(t[21])))
    s=2*n-51
    E=set(E)
    assert set(range(n))-{j for i,j in E if i==2}-{2}=={0,1,17,20,22}
    stamm={(i,j) for i,j in relation(25,M)[0] if max(i,j)<23}
    assert fortsetzung(stamm,s)==E
    assert {j for i,j in stamm if i==2 and not any((2,k) in stamm and (k,j) in stamm for k in range(23))}=={3,15}
    assert {(3,i) for i in (4,5,6)}|{(15,16),(16,19),(19,21)}<=stamm
    if typ=='F':
        a=[Q(z,10**72) for z in json.loads((ROOT/'Paar.json').read_text())[str(n)]]
        assert max(map(abs,a))<100
        for j in (8,9,10):a[j]*=a[n+j]
        eta=(2*1941-left-right)/(right-left)
        assert abs(eta)<1
        for i,j in enumerate(free):
            p=(t+w)[j]
            assert abs(a[j]-p.get((),Q())-eta*p.get((-1,),Q()))+Q('1e-65')<r[i]
        l,h=(('.31481','.37334'),('.37437','.43365'))[n-25]
        assert Q(l)<iv(J2)[0]<iv(J2)[1]<Q(h)
    if typ=='U':
        assert 2*abs(w[16][(-1,)])-2*r[free.index(n+16)]>Q('2.2e-6')
    if typ in ('L','B','U'):
        # Das lokale Gesetz gibt vor dem Abgleich beide Impulspaare aus.
        for D in (left,(left+right)/2,right):
            dd=D/10**6
            inp=None if typ=='U' else dd
            mu,delta=zustand(typ,inp)
            aus=kern(typ,inp)
            assert len(aus)==2 and {empfang(3,a.nach3,mu) for a in aus}=={-1,1}
            a,=[a for a in aus if empfang(15,a.nach15,mu)==s]
            assert a.nach3==parameter(typ,n,dd)[0][2]==mu+s*delta
        # Als Polynome in der ganzen Box gilt am Fixpunkt J2 = Ziel.
        assert not (iv(J2-parameter(typ,n,d)[0][2])[0]>0 or iv(J2-parameter(typ,n,d)[0][2])[1]<0)
    if typ in ('L','B'):
        x,y=prognose(typ,d,s)
        for v,q,limit in [(w[16],x,'2.2e-9'),(w[19],y,'5.3e-11')]:
            assert max(hi(v-q,r),-lo(v-q,r))<Q(limit)
        assert lo(s*(y-Q('.0252')*x-Q('.005476')),r)>Q('.000026')

if __name__=='__main__':
    print('Modus N D_min D_max Bild Norm Gewichtsrand Zeitabstand J2_lo J2_hi w10_lo w10_hi x_lo x_hi y_lo y_hi sR_lo t21_lo t21_hi')
    for typ,points in PARTS.items():
        for n in (25,26):
            assert len(points)==2 and points[0]<points[1]
            proof(typ,n,*points)
    print('PASS 10 vollständige Intervallboxen, Anschluss bei 1941, lokale Ausgänge, Ordnungen und Gewichtsschranken')

