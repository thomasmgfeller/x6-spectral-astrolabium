# SPDX-License-Identifier: Apache-2.0
"""Empfang an 7 und Fortschreibung. Keine Zugriffe auf Fall- oder Vergleichsdateien."""
from intervall import *
import json,sys,hashlib
from pathlib import Path
P=(0,1,2,3,4,5,6,7,11,12,13,14,15,16,17,18,19,20,22)
Z=(8,9,10)
K=2**21; S=num(Q(786361718748578919257229775609,2*10**32))
G=num(Q(1,2**38));M=num(Q(3,4))
def raw(d):return (json.dumps(d,default=str,indent=2,sort_keys=True,ensure_ascii=False)+'\n').encode()
def seal(d):return hashlib.sha256(raw(d)).hexdigest()
def pack(x):return [x.a,x.b]
def unpack(x):
    assert isinstance(x,list) and len(x)==2
    return I(*x)
def absmax(v):return max(z.norm()for z in v)
def mid(x):return pt(x.mid())
def around(x,r):return I(x-r,x+r)
def kernel():
    d=json.loads((Path(__file__).parent/'vertrag.json').read_text())
    return {(i,j):num(c)for i,j,c in d}
C=kernel()
incoming={j:[(a,c+(G*M if j in Z and a==j-1 else 0))for (a,y),c in C.items()if y==j]for j in P+Z}
def start(msg):
    assert set(msg)=={'zeit','k','H','A'}
    assert set(msg['zeit'])==set(map(str,P))
    t={i:unpack(msg['zeit'][str(i)])for i in P}
    k,h,a=(unpack(msg[z])for z in ('k','H','A'))
    assert k.a>0 and (h-k).a>0
    for i,j in C:
        if j in P:assert t[i].b<t[j].a
    # Ein Stromterm pro gewähltem Gewicht. Der Rest der Seitenkanäle
    # von 17 und 20 darf sich zwischen 18 und 22 beliebig verteilen.
    def on(i,j):
        q=-(19+sum(c*(t[j]-t[b])*(t[j]-t[b])for b,c in incoming[j]))/((t[j]-t[i])*(t[j]-t[i]))
        value=q.meet(I(0,(G*M).b))
        require(value is not None,'Unzulässiger Eingangsstrom')
        return value
    a14=sum(on(3,j)for j in (4,5,6))
    a16=on(15,16);a19=on(16,19)
    diff=G*M-a14-a16
    require(diff.b>=0 and (a16-a19).b>=0,'Strombilanz')
    rest=I(0,diff.b)
    base=sum(c*(t[7]-t[b])for b,c in incoming[7])
    flow=a14*(t[7]-t[14])+a19*(t[7]-t[19])+(a16-a19)*(t[7]-t[18])
    flow+=rest*span([t[7]-t[18],t[7]-t[22]])
    # Trägermenge und Positivität geben eine zweite, unabhängige Hülle.
    flow=flow.meet(G*M*span(t[7]-t[j]for j in (14,18,19,22)))
    assert flow is not None
    pressure=K*(t[7]-7)+S*(base+flow)
    return dict(t=t,k=k,H=h,A=a,R=pressure)
def ctx(base,prefix):
    t=base['t'].copy();v={};u={};loads={}
    for i,r in enumerate(prefix,8):
        t[i],v[i],u[i]=map(unpack,r['x'])
        loads[i]=num(r['last'])
    return t,v,u,loads
def evaluate(base,prefix,drive,end,x):
    # Pro Ort lokale Unbekannte (t, w/S-1, U). Linker Abschluss R oder rechter Abschluss B.
    k,h,a=base['k'],base['H'],base['A']
    t,v,u,L=ctx(base,prefix)
    lo=8+len(prefix);T=range(lo,11);L[lo]=drive
    m=len(x);assert m==3*len(T)
    for i in T:t[i],v[i],u[i]=x[3*(i-lo):3*(i-lo)+3]
    F=[];J=[]
    def row(terms,f):
        d=[ZERO]*m
        for i,j,z in terms:
            if i in T:
                b=3*(i-lo)+j;d[b]=d[b]+z
        J.append(d);F.append(f)
    def time(i):
        b=[]
        if i==7:r=-base['R']
        else:
            w=S*(1+v[i]);r=k*(u[i]+1-t[i]+t[i-1])+L.get(i,ZERO)
            b.extend([(i,0,-k),(i-1,0,k),(i,2,k)])
            for j,c in incoming[i]:
                d=t[i]-t[j];r-=w*c*d
                b.extend([(i,0,-w*c),(j,0,w*c),(i,1,-S*c*d)])
        if i<10:
            r-=k*(u[i+1]+1-t[i+1]+t[i])
            b.extend([(i+1,2,-k),(i+1,0,k),(i,0,-k)])
        for j in range(i+1,11):
            c=C[i,j]+(G*M if j==i+1 else 0)
            d=t[j]-t[i];w=S*(1+v[j]);r+=w*c*d
            b.extend([(j,0,w*c),(i,0,-w*c),(j,1,S*c*d)])
        row(b,r)
    if end is None:time(lo-1)
    for i in T:
        time(i)
        r=k*(u[i]-v[i])-S*19/2; b=[(i,2,k),(i,1,-k)]
        for j,c in incoming[i]:
            d=t[i]-t[j];r-=S*c*d*d/2
            b.extend([(i,0,-S*c*d),(j,0,S*c*d)])
        row(b,r)
        if i<10 or end is not None:
            r=h*u[i]-(a if i==8 else h*u[i-1])-k*(2*u[i]+1-t[i]+t[i-1]-v[i])
            b=[(i,2,h-2*k),(i-1,2,-h),(i,0,k),(i-1,0,-k),(i,1,k)]
            if i<10:
                r+=h*(u[i]-u[i+1]);b.extend([(i,2,h),(i+1,2,-h)])
            else:r-=end
            row(b,r)
    assert len(F)==m
    return F,J
def calc(base,prefix,drive,end):
    lo=8+len(prefix)
    def fun(x):return evaluate(base,prefix,drive,end,x)
    # Referenzfreie Startwahl: konstante Zeitschritte, w=S, U=0.
    x=[item for j in range(lo,11)for item in (mid(base['t'][7])+j-7,ZERO,ZERO)]
    for it in range(15):
        F,J=fun(x);R=approx_inv(J)
        dx=[prod(r,F).mid()for r in R];x=[pt(v.mid()-d)for v,d in zip(x,dx)]
        if max(map(abs,dx))<10**(72-49):break
    else:raise ArithmeticError('Kein Newtonzentrum')
    F,J=fun(x);R=approx_inv(J);beta=absmax([prod(r,F)for r in R])
    def contract(rad):
        _,J=fun([around(j.mid(),rad)for j in x])
        defect=max(sum((num(int(i==j))-prod(r,col)).norm()for j,col in enumerate(zip(*J)))for i,r in enumerate(R))
        return -(-beta*B//(B-defect))if defect<B else None,defect
    # Bestätige die lokale Eindeutigkeit und anschliessend eine enge Wurzelbox.
    for power in range(2,12):
        big=10**(72-power)
        e,alpha=contract(big)
        if e is not None and e<big:break
    else:raise ArithmeticError('Kontraktion')
    rho=2*e+4
    assert rho<big
    e2,alpha2=contract(rho)
    assert e2 is not None and e2<rho
    sol=[around(v.mid(),rho)for v in x]
    assert all(f.zero()for f in fun(sol)[0])
    times,_,_,_=ctx(base,prefix)
    for i in range(lo,11):
        t,v,u=sol[3*(i-lo):3*(i-lo)+3]
        assert t.a>max(s.b for s in times.values()) and 0<(S*(1+v)).a<(S*(1+v)).b<B
        times[i]=t
    t,v,u=sol[:3];old=times[lo-1]
    prev=base['A'] if lo==8 else base['H']*unpack(prefix[-1]['x'][2])
    w=S*(1+v);k=base['k']
    # Zukünftige Beiträge als Gegenkräfte zur ausschliesslich ankommenden Zelle.
    p1=sum(c*(t-times[j])for j,c in incoming[lo])
    T=w*p1-k*(u+1-t+old)-drive
    U=prev-base['H']*u+k*(2*u+1-t+old-v)
    if lo==10:assert T.zero()
    else:
        # Kontrolle der beiden fehlenden Beiträge direkt aus der freien Fortsetzung.
        tail=sum((C[lo,j]+(G*M if j==lo+1 else 0))*S*(1+sol[3*(j-lo)+1])*(times[j]-t) for j in range(lo+1,11))
        assert (T-tail+k*(sol[5]+1-times[lo+1]+t)).zero()
        assert (U-base['H']*(u-sol[5])).zero()
    return dict(x=list(map(pack,[t,v,u])),w=pack(w),reaktion=list(map(pack,[T,U])),
                zertifikat=dict(radius=rho,gross=big,defekt=alpha,klein=alpha2,korrektur=beta))
def step(base,prefix,order):
    assert set(order)in ({'last'},{'last','endkraft'})
    assert len(prefix)<3
    end=unpack(order['endkraft']) if 'endkraft'in order else None
    x=calc(base,prefix,num(order['last']),end)
    return dict(**x,last=order['last'],vorher=seal(prefix))
