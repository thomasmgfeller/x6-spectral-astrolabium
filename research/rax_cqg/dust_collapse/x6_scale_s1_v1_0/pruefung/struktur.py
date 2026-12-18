# SPDX-License-Identifier: Apache-2.0
"""Exakte Strukturtests zu S1. Python 3.12, nur Standardbibliothek."""
import json,sys
from pathlib import Path
from hashlib import sha256
from fractions import Fraction as Q
if not __debug__: raise RuntimeError('Prüfung erfordert aktive assert-Anweisungen.')
sys.path.insert(0,str(Path(__file__).resolve().parent))
from wirkung import kernels,dust,mixed,action,derivatives,marks,eps,s,Z,scalar

def sector(n,obj,tab):
    V=set(range(n))
    E=set(map(tuple,obj['E']))
    b,c,r=kernels(V,E,marks)
    assert len(E)==15*n-185
    assert all(r[e]==0 for e in marks)
    assert all(c[e]==1-eps for e in [(15,16),(16,18),(17,18),(18,7)])
    assert c[22,7]==Q(-81,8) and c[22,21]==Q(20225,256)
    assert n-sum(b.values())=={25:46,26:-48}[n]
    swap={i:({17:20,20:17}.get(i,i)) for i in V}
    perm=lambda m:{(swap[i],swap[j]):a for (i,j),a in m.items()}
    assert perm(b)==b and set(perm(c))==E
    assert {e for e in E if perm(c)[e]!=c[e]}=={(17,18),(20,18)}
    assert all(c.get((20,j),0)-c.get((17,j),0)==(eps if j==18 else 0) for j in V)
    M=sum(abs(a)for (i,j),a in c.items() if i==20)
    assert M=={25:59,26:67}[n] and M<s
    assert all(Q(m[1])==Q(m[2]) for row in tab.values() for m in row.values())
    # Synthetische Punkte dienen der Polynomkontrolle, nicht dem Existenzbeweis.
    tau=dict(zip(Z,map(Q,tab['H']['32'])))
    t={i:Q(sum(j==i for _,j in E),5)+Q(i,100) for i in V}
    w={i:Q(i+2,50) if i not in Z else Q(0) for i in V}
    assert all(t[i]<t[j] for i,j in E)
    pi={i:Q(i-16,10**9) for i in Z}
    W,K,g=Q(41,3),s+77,Q(17,13)
    act=lambda t,w,pi:action(t,w,pi,tau,W,K,b,c,g)
    jt,jw,jp=derivatives(t,w,pi,tau,W,K,c)
    for var,grad in zip((t,w,pi),(jt,jw,jp),strict=True):
        for i in var:
            # Das Polynom ist in jeder einzelnen Koordinate höchstens quadratisch.
            old=var[i];var[i]=old+1;plus=act(t,w,pi)
            var[i]=old-1;minus=act(t,w,pi);var[i]=old
            assert Q(plus-minus,2)==grad[i]
    assert jt[20]-jt[17]+pi[20]-pi[17]==eps*w[18]*(t[18]-t[17])-(t[20]-t[17])*sum(a*w[j] for (i,j),a in c.items() if i==20)
    # Der Ursprung bleibt hier fest. Test des Modells bei verschobenen Quellen.
    for h in [2**21,2**22,Q(11,9)*s]:
        z={i:t[i]-tau[i] for i in Z}
        ref=Q(sum(z.values()),5)
        pi0={i:h*(z[i]-ref) for i in Z}
        assert ref==Q(sum(pi0.values()),h)
        assert all((pi0[i]+sum(pi0.values()))/h==z[i] for i in Z)
        assert all(u==0 for u in derivatives(t,w,pi0,tau,W,h,c)[2].values())
        assert mixed(t,pi0,tau,h)==-Q(h,2)*(ref**2+sum((z[i]-ref)**2 for i in Z))
        assert Q(sum((z[i]-ref)**2 for i in Z)+ref**2)==sum(a*a for a in z.values())-sum(z.values())**2/5
        x=t|{i:tau[i]+(pi[i]+sum(pi.values()))/h for i in Z}
        assert not any(derivatives(x,w,pi,tau,W,h,c)[2].values())
        assert sum(pi.values())!=0 and all(x[i]!=tau[i]+pi[i]/h for i in Z)
    # Tests bei nichtverschwindendem Skalarfeld, unabhängig vom Staubgewicht.
    phi={i:Q(i*i-13,28) for i in V};v={i:Q(2,7)for i in V}
    a0,mu2=Q(7,9),Q(2,3)
    for k in V:
        plus=scalar(phi|{k:phi[k]+1},v,b,a0,mu2)
        minus=scalar(phi|{k:phi[k]-1},v,b,a0,mu2)
        assert (plus-minus)/2==Q(1,2)*a0*sum(((i==k)-(j==k))*a*v[j]*(phi[j]-phi[i]) for (i,j),a in b.items())-v[k]*mu2*phi[k]
    assert scalar(phi,v,b,a0,mu2)!=scalar(phi,v,c,a0,mu2)
    # Ein symmetrisches Gesetz auf der unmarkierten Ordnung bleibt beim Tausch invariant.
    ts={swap[i]:v for i,v in t.items()};ws={swap[i]:v for i,v in w.items()}
    assert dust(t,w,b)==dust(ts,ws,b)
    assert dust(t,w,c)!=dust(ts,ws,c)
    assert dust(t,w,c)==dust(ts,ws,perm(c))
    for part in ({8,9,10,n-1},set(Z),{0,2,7,12,18,21},set(range(0,n,2))):
        b0={};c0={};D0=I0=P0=0
        for U in (part,V-part):
            e={e for e in E if set(e)<=U}
            u,x,_=kernels(U,e,{k:z for k,z in marks.items() if k in e})
            b0.update(u);c0.update(x)
            D0+=len(U)-sum(u.values())
            I0+=dust(t,{i:w[i] for i in U},x)
            P0+=scalar(phi,{i:v[i]for i in U},u,a0,mu2)
        assert n-sum(b.values())-D0==-sum(b[e]-b0.get(e,0)for e in E)
        assert dust(t,w,c)-I0==-Q(1,2)*sum(w[j]*(c[i,j]-c0.get((i,j),0))*(t[j]-t[i])**2 for i,j in E)
        assert scalar(phi,v,b,a0,mu2)-P0==-a0*sum(v[j]*(b[i,j]-b0.get((i,j),0))*(phi[j]-phi[i])**2 for i,j in E)/4
    print('PASS | N',n,'| D =',n-sum(b.values()),'|',2*n+4,'Ableitungen,',n,'Skalarzeilen, 4 Schnitte, Namenswechsel, obere Zeilensumme',M)
    return M

def main(path):
    data=Path(path).read_bytes()
    assert sha256(data).hexdigest()=='785552f24efe425bea60fc159e3a3c70e9a8b6fb46916f0ce32041d465006ea3'
    model,tab=json.loads(data)
    assert sum(map(len,tab.values()))==76
    assert [sector(n,model[str(n)],tab)for n in (25,26)]==[59,67]
    # Für symmetrische Zeilen mit Norm <=67 wäre delta p = 0 nötig.
    assert 1-Q(67,s)>0
    print('PASS | Tausch 17/20 in beiden Ordnungen, 76 Sollzeitzeilen, 3 Steifigkeiten, gemeinsamer Bezug und Hilfsimpulse.')
if __name__=='__main__':main(sys.argv[1])
