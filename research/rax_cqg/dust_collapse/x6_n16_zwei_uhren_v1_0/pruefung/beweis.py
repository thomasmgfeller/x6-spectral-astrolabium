"""Polynomzertifikate und direkter Vierzweigtest in rationaler Arithmetik."""
import json
from itertools import product
from pathlib import Path
from modell import *
ROOT=Path(__file__).resolve().parent
cut=Q(1,4)
def coeff(f):
    a,b=s.fraction(s.cancel(f))
    out=[]
    for q in (a,b):
        pol=s.Poly(q.subs(K,cut+t),t,domain=s.QQ)
        out.append(pol.all_coeffs()[::-1])
    if out[1][0]<0: out=[[-v for v in row] for row in out]
    return out
def cert(f,sign):
    a,b=coeff(f)
    assert all(v*sign>0 for v in a) and all(v>0 for v in b)
    return dict(num=list(map(str,a)),den=list(map(str,b)),sign=sign)
def norm(A):
    return max(sum(abs(v) for v in A.row(i)) for i in range(A.rows))
def bound(mode,sig):
    H,B,P,gz,r=blocks(sig)
    m,T,l,G=law(mode,sig)
    if mode=="S":
        assert norm(H)<cut
        d=(norm(gz-g)+h*norm(B))/(cut-norm(H))
    else:
        # z ist ein Polynom in 1/k. Dreiecksungleichung für 0 <= 1/k <= 4.
        a=s.Symbol("a")
        def polybox(x):
            c=s.Poly(x.subs(K,1/a),a)
            return sum(abs(v)*4**int(m[0]) for m,v in c.terms())
        d=max(polybox(m[i])+h*sum(polybox(b) for b in T.row(i)) for i in range(4))
    assert d<Q(15,64)
    return str(d)
def direct(mode,sig,k):
    m,T,l,G=law(mode,sig)
    f=sum(action(sig).values())+k*z.dot(z)/2-preload(mode).dot(z)
    out={}
    for a,b in product([1,-1],repeat=2):
        P=s.Matrix([a*h,b*h])
        Z=(m+T*P).subs(K,k)
        args=dict(zip((*p,*z),(*P,*Z)))
        if mode=="S":
            assert all(s.diff(f,u).subs(args)==0 for u in z)
        else:
            for j,u,c in zip(J,z,local):
                assert (s.diff(action(sig)[j],u)+k*u-c).subs(args)==0
        y=Y.copy()
        for i,u in zip(J,Z): y[i]+=u
        y[4]+=P[0]; y[6]+=P[1]
        assert all(y[i]<y[j] for i,j in zip(chain,chain[1:]))
        out[a,b]=f.subs(args)
    for i in (0,1):
        assert sum(ab[i]*w for ab,w in out.items())==4*h*l[i].subs(K,k)
    assert sum(a*b*w for (a,b),w in out.items())==4*h*h*G.subs(K,k)
    return {str(a)+","+str(b):str(value) for (a,b),value in out.items()}
def generate():
    info={"coefficient_order":"ascending in t = k - 1/4", "models":{},
          "norm_H":{i:str(norm(blocks(i)[0])) for i in (1,-1)},
          "g":list(map(str,g)), "g_local":list(map(str,local))}
    for mode in ("S","F","C"):
        f=functions(mode)
        e={key:cert(val,1 if key=="R" else -1) for key,val in f.items()}
        for key in f:
            e["d_"+key]=cert(s.diff(f[key],K),-1 if key=="R" else 1)
        assert s.limit(f["u4"],K,s.oo)==-Q(15,38912)
        assert s.limit(f["R"],K,s.oo)==0
        e["lim_kR"]=str(s.limit(K*f["R"],K,s.oo))
        e["max_abs_z"]={i:bound(mode,i) for i in (1,-1)}
        e["branches_s"]={str(k):{i:direct(mode,i,k) for i in (1,-1)}
                       for k in (cut,Q(1,2),s.Integer(1),s.Integer(10))}
        # D < 1, Kontraste bleiben klein. Vorzeichen sind auch interferometrisch eindeutig.
        assert D<1
        for key in ("u4","u6"):
            assert abs(2*h*f[key].subs(K,cut))<Q(1,1000)
        for key in ("Gplus","Gminus"):
            assert abs(2*h*h*f[key].subs(K,cut))<Q(1,1000)
        e["drift"]=drift_proof(mode)
        info["models"][mode]=e
        if mode=="S":
            lo,hi=Q(3572594266,10**10),Q(3572594267,10**10)
            assert f['R'].subs(K,lo)>1>f['R'].subs(K,hi)
            assert e["lim_kR"]=="20449/38912"
            e["crossing"]=[str(lo),str(hi)]
        else:
            assert f["R"].subs(K,cut)<1
        print(mode,"R(1/4) =",float(f["R"].subs(K,cut)), "R(1) =",float(f["R"].subs(K,1)))
    return info


def drift_proof(mode):
    f=functions(mode)
    d=(sensitivity(mode,1)[1]-sensitivity(mode,-1)[1]).applyfunc(s.cancel)
    assert s.limit(d[0],K,s.oo)==0 and s.limit(d[1],K,s.oo)==Q(9,19456)
    assert s.limit(d[1]/f["u4"],K,s.oo)==-Q(6,5)
    rec={"slope4": [list(map(str,a)) for a in coeff(d[0])],
         "slope6":cert(d[1],1)}
    for dr in [-Q(1,1000),Q(1,1000)]:
        rec[str(dr)+"_4"]=cert(f["u4"]+dr*d[0],-1)
    rec["-1/1000_6"]=cert(f["u6"]-d[1]/1000,-1)
    # Bei +0,001 wechselt genau ein Koeffizient das Vorzeichen.
    # Einfache Descartes-Regel und rationale Einschliessung.
    func=s.cancel(f["u6"]+d[1]/1000)
    a,b=coeff(func)
    assert all(v>0 for v in b) and all(v<0 for v in a[:-1]) and a[-1]>0
    rec["1/1000_6"]={"num":list(map(str,a)),"den":list(map(str,b))}
    lo,hi=Q(100),Q(600)
    assert func.subs(K,lo)<0<func.subs(K,hi)
    for i in range(42):
        mid=(lo+hi)/2
        if func.subs(K,mid)<0: lo=mid
        else: hi=mid
    assert func.subs(K,lo)<0<func.subs(K,hi)
    rec["k_zero_at_0.001"]=[str(lo),str(hi)]
    # Kontrollierter Nulldurchgang bei k=10, auch direkt aus der Wirkung.
    k=s.Integer(10)
    dr=s.cancel((-f["u6"]/d[1]).subs(K,k))
    rec["delta_zero_k10"]=str(dr)
    assert 0<dr<Q(1,20)
    assert (f["u4"]+dr*d[0]).subs(K,k)<0
    phases=[]
    for sig in [1,-1]:
        m,T,l,G=law(mode,sig)
        dm,dl=sensitivity(mode,sig)
        # Normschranke auch bei |δ|<=0,001, unabhängig von k.
        if mode=='S':
            gain=cut/(cut-norm(blocks(sig)[0]))
        else:
            x=s.Symbol('x')
            gain=max(sum(abs(c)*4**int(n[0]) for n,c in s.Poly(q.subs(K,1/x),x).terms()) for q in dm)
        assert Q(bound(mode,sig))+gain/1000<Q(15,64)
        L=sum(action(sig).values())+k*z.dot(z)/2-preload(mode).dot(z)-k*dr*z[1]
        out={}
        for a,b in product([1,-1],repeat=2):
            P=s.Matrix([a*h,b*h])
            Z=(m+T*P+dm*dr).subs(K,k)
            assert max(abs(x) for x in Z)<Q(15,64)
            args=dict(zip((*p,*z),(*P,*Z)))
            if mode=="S":
                assert all(s.diff(L,u).subs(args)==0 for u in z)
            else:
                for j,u,c in zip(J,z,local):
                    assert (s.diff(action(sig)[j],u)+k*u-c-(k*dr if j==13 else 0)).subs(args)==0
            out[a,b]=L.subs(args)
        assert sum(a*b*w for (a,b),w in out.items())==4*h*h*G.subs(K,k)
        phases.append(sum(b*w for (a,b),w in out.items()))
    assert phases[0]==phases[1]
    assert f['Gplus'].subs(K,k)<f['Gminus'].subs(K,k)<0
    return rec

if __name__=="__main__":
    print(json.dumps(generate(),indent=2)[:225])
