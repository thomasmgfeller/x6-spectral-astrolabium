"""Exact stationary responses and isolation on the entire nonnegative mass axis."""
import sympy as sp
from fractions import Fraction as F
from hashlib import sha256
import random

T=sp.Symbol("t")

def geometrie(model,order,n):
    code=model.g.encode(order,n)
    B=model.bd_matrix(code,n)
    H=model.scalar_hessian(B,[1]*n,0)
    L=-2*H
    assert L==L.T and L*sp.ones(n,1)==sp.zeros(n,1)
    # Independent ordinary-layer and signed incidence construction.
    past=[{i for i,j in order if j==k} for k in range(n)]
    future=[{j for i,j in order if i==k} for k in range(n)]
    l=sp.zeros(n)
    for i,j in order:
        k=(1,-9,16,-8,0)[min(4,len(future[i]&past[j]))]
        l[i,i]+=k;l[j,j]+=k;l[i,j]-=k;l[j,i]-=k
    assert L==l and model.green_data(B,[1]*n)["H"]==H
    # The full quadratic form evaluated by the independent product rule.
    phi=sp.Matrix([((i*11)%13)-6 for i in range(n)])
    eta=sp.Matrix([((i*17)%19)-9 for i in range(n)])
    for normmasse in (0,sp.Rational(1,2)):
        s=lambda x:model.scalar_action(B,x,[1]*n,normmasse)
        assert s(phi+eta)-s(phi)-s(eta)==(phi.T*(H-normmasse*sp.eye(n))*eta)[0]
    permutation=list(range(n));random.Random(46201+n).shuffle(permutation)
    rel=model.g.relabel(code,n,permutation)
    H2=model.scalar_hessian(model.bd_matrix(rel,n),[1]*n)
    assert H2.extract(permutation,permutation)==H
    return B,L

def antwort_polynome(L,r,p,q):
    # (tI+L) adj(tI+L)e_r = det(tI+L)e_r.
    n=L.rows
    det=sp.Poly((-L).charpoly(T).as_expr(),T,domain=sp.ZZ)
    e=sp.eye(n)[:,r];v=e
    nump=[];numq=[]
    for koeff in det.all_coeffs()[1:]:
        nump.append(v[p]);numq.append(v[q])
        v=koeff*e-L*v
    assert v==sp.zeros(n,1)
    pol=[sp.Poly.from_list(cs,T,domain=sp.ZZ) for cs in (nump,numq)]
    return [det,*pol]

def wert(pol,t):
    d,p,q=(f.eval(t) for f in pol)
    if d==0:
        return {"vollsystem":"SINGULAER"}
    a=p/d;b=q/d
    return dict(vollsystem="REGULAER",G21=str(a),Gc=str(b),quotient=str(a/b) if b else None,
                vorzeichen=int(sp.sign(a*b)) if b else None)

def masse(L,frei,r,extra,typ,plan):
    lr=L.extract(frei,frei)
    ids=[frei.index(i) for i in (r,21,r-1)]
    ri,pi,ci=ids
    pol=antwort_polynome(lr,*ids)
    assert pol[1].LC()==-9 and pol[2].LC()==1 and pol[1].degree()==pol[2].degree()
    stellen={}
    for t in plan["massentests"]:
        ans=wert(pol,t);A=lr+t*sp.eye(len(frei))
        if ans["vollsystem"]=="SINGULAER":
            assert A.rank()<A.rows
        else:
            rhs=sp.eye(len(frei))[:,[pi,ci,ri]]
            x=A.inv(method="DM")*rhs
            assert A*x==rhs and str(x[ri,0])==ans["G21"] and str(x[ri,1])==ans["Gc"]
            assert x[pi,2]==x[ri,0] and x[ci,2]==x[ri,1]
        stellen[str(t)]=ans
    # Joint root isolation separates shared roots and preserves multiplicities.
    isoliert=sp.polys.polytools.intervals(pol,eps=sp.Rational(1,2**16),inf=0)
    roots=[];intervalle=[]
    links=sp.Integer(0)
    for (lo,hi),idx in isoliert:
        if lo>links:
            probe=(links+lo)/2
            intervalle.append(dict(probe=str(probe),zeichen=wert(pol,probe)["vorzeichen"]))
        elif lo==links and lo!=hi:
            raise ArithmeticError("Mehr Abstand für zertifizierten Zwischenwert erforderlich")
        roots.append(dict(einschluss=[str(lo),str(hi)],vielfachheiten={
            ("Determinante","Zaehler_21","Zaehler_c")[i]:m for i,m in sorted(idx.items())}))
        links=hi
    probe=links+1
    intervalle.append(dict(probe=str(probe),zeichen=wert(pol,probe)["vorzeichen"]))
    assert intervalle[-1]["zeichen"]==-1
    # For c as source the future includes only c,r. With 21 and the extra
    # predecessor free, the outside equations force both unknowns to zero.
    zeugen=[[int(L[j,k]) for k in (r-1,r)] for j in (21,extra)]
    assert zeugen==[[-1,9],[0,-1]]
    return dict(rand=typ,freie_orte=frei,koeffizienten_absteigend=[
                    list(map(str,v.all_coeffs())) for v in pol],
                nullstellen=roots,zwischenwerte=intervalle,teststellen=stellen,
                reziprozitaet=True,retardierter_c_quelltest=(
                    "WIDERSPRUCH" if extra in frei else "Zusatzvorgaenger geklemmt"),
                zeugenmatrix=zeugen,retardierter_r_quelltest="WIDERSPRUCH",
                grenzquotient_grosse_masse="-9")
