# SPDX-License-Identifier: Apache-2.0
"""Gleichzeitige Auslese aus Zeitkoordinaten bei W=2051. Alle Rechnungen in Q."""
from fractions import Fraction as Q
from functools import lru_cache
from pathlib import Path
import sys, json

HERE = Path(__file__).resolve().parent
BASE = HERE.parent / "vorstudie"
sys.path.insert(0, str(BASE / "basis" / "old"))
from modell import graph, Z, S, K, TAU

W = 2051
DIGITS = (*range(12,28), 30)
TA = dict(zip(Z, TAU))
START = (Q(0),Q(1),2+Q(32,K))

@lru_cache(None)
def geometry(n):
    assert n in (25,26)
    fixed = {**{j:Q(1,8) for j in range(4)}, **{j:Q(0) for j in Z},
             7:S, n-1:Q(1,2**20)}
    cols = tuple(i for i in range(n) if i not in fixed)
    rows = tuple(i for i in range(3,n-1) if i not in (7,8,9,10,20,21))
    assert len(cols)==len(rows)==n-10
    _,G=graph(n)
    edge = {i:[] for i in rows}
    for i,j,c in G:
        if i in edge:edge[i].append((i,j,c))
        if j in edge:edge[j].append((i,j,-c))
    L = [2*sum(abs(c) for a,j,c in edge[i]) +
         (K if i==3 else Q(7*K,5) if i in Z else 0) for i in rows]
    return rows, cols, fixed, edge, L

def matrix(t):
    n=len(t)
    rows,cols,fixed,edge,L=geometry(n)
    z={i:t[i]-TA[i] for i in Z}
    r=sum(z.values())/5
    M,b=[],[]
    for i in rows:
        f= W-2048-K*(t[3]-Q(19,6)) if i==3 else -K*(z[i]-r) if i in Z else Q(0)
        m={j:Q(0) for j in cols}
        for a,j,c in edge[i]:
            g=c*(t[j]-t[a])
            if j in fixed:f+=g*fixed[j]
            else:m[j]+=g
        M.append([m[j] for j in cols])
        b.append(-f)
    return M,b

def solve(M,b):
    """Gausssche Elimination mit rationalen Pivots und mehreren rechten Seiten."""
    n=len(M)
    A=[m+v for m,v in zip(M,b,strict=True)]
    for i in range(n):
        j=next((j for j in range(i,n) if A[j][i]),None)
        if j is None:raise ValueError("Singuläre Messmatrix")
        A[i],A[j]=A[j],A[i]
        piv=A[i][i]
        nz=[k for k in range(i+1,len(A[i])) if A[i][k]]
        for k in nz:A[i][k]/=piv
        A[i][i]=Q(1)
        for j in range(n):
            if j!=i and A[j][i]:
                a=A[j][i]
                for k in nz:A[j][k]-=a*A[i][k]
                A[j][i]=Q(0)
    return [v[n:] for v in A]

def dot(a,b):
    return sum(x*y for x,y in zip(a,b,strict=True) if x and y)

def lesen(zeiten,fehler):
    """Einzige Messdaten sind t3 bis tT auf gemeinsamer Skala und deren Fehlergrenze."""
    t=START+tuple(map(Q,zeiten))
    assert fehler>=0
    rows,cols,_,_,L=geometry(len(t))
    M,b=matrix(t)
    rhs=[Q((j==9)-(j==8)) for j in cols]
    MT=list(map(list,zip(*M)))
    v=[r[0] for r in solve(MT,[[u] for u in rhs])]
    assert [dot(row,v) for row in MT]==rhs
    estimate=dot(v,b)
    gain=dot(map(abs,v),L)
    width=gain*fehler
    sign="+" if estimate>width else "-" if estimate< -width else "?"
    return estimate,gain,sign

def cases():
    sys.path.insert(0,str(BASE/"t3"))
    from path import ref
    return ref()

def identity(x,p,n):
    """Separate Kontrolle der Kontrastgleichung. Hat keinen Zugriff auf den Leser."""
    from modell import Model
    q=Model(n)
    g,_,_=q.eq(x,p,W)
    def F(i):return g[q.idx.index(i)]
    def E(i):return 19+sum(c*(x[i]-x[j])**2 for j,k,c in q.r if k==i)
    J=sum(((a==8)-(j==8))*c*x[n+j]*(x[j]-x[a]) for a,j,c in q.r)
    A=x[9]-2*x[8]+x[7]
    D=x[n+9]-x[n+8]
    assert p[0]*(D/S-A)==J-S*(E(9)-E(8))/2-S*(F(n+9)-F(n+8))-F(8)
    assert max(map(abs,g))<Q("1e-65")
    return A,D

def regular(zeiten):
    """Anker auf dem 12er-Raster. Kontrolle in der Umgebung mit Radius 10^(-12)."""
    t=START+zeiten
    R,C,_,edge,L=geometry(len(t))
    M,b=matrix(t)
    I=[[Q(i==j) for j in range(len(M))] for i in range(len(M))]
    V=solve(M,I)
    assert [[dot(u,w) for w in zip(*M)] for u in V]==I
    norm=max(sum(map(abs,u)) for u in V)
    lm=max(2*sum(abs(c) for a,j,c in edge[i]) for i in R)
    assert lm<320 and max(L)<3000000 and norm<Q("13.302")
    eta=lm*Q("1e-12")
    assert norm*eta<1
    invbound=norm/(1-norm*eta)
    assert invbound<Q("13.31")
    v=[a-b for a,b in zip(V[C.index(9)],V[C.index(8)])]
    g0=dot(map(abs,v),L)
    gainbound=g0+sum(map(abs,v))*eta*invbound*max(L)
    assert gainbound<385000
    return invbound,gainbound

def ceiling(x):
    return -((-x).__floor__())

def result(est,g,sign,eps):
    """Die äusseren Grenzen sind ganze Vielfache von 10^(-35)."""
    return [((est-eps*g)*10**35).__floor__(),ceiling((est+eps*g)*10**35),sign]

def run():
    if not __debug__:raise RuntimeError("Ohne Optimierung ausführen")
    records=cases()
    assert len(records)==51
    counts={str(k):{"+":0,"-":0,"?":0} for k in DIGITS}
    cases_out={}
    joint={a+b:0 for a in "+-" for b in "+-"}
    for label,(r,_,rad) in sorted(records.items()):
        n=r["n"]
        x=list(map(Q,r["X"][3]))
        assert tuple(x[:3])==START
        # Erzeuge jede Anzeige für sich aus demselben Ausgangszentrum.
        # Die Lösung liegt laut Vorstudie höchstens rad entfernt.
        reports={}
        for k in DIGITS:
            scale=10**k
            z=tuple(Q(round(t*scale),scale) for t in x[3:n])
            eps=Q(1,2*scale)
            assert max(abs(a-b) for a,b in zip(z,x[3:n]))+rad<eps
            if k==12:
                invbound,gainbound=regular(z)
            est,g,sign=lesen(z,eps)
            assert g<=gainbound
            reports[k]=(est,g,sign,eps)
        # Gegenprobe erst nach der Auslese.
        A,D=identity(x,list(map(Q,r["params"])),n)
        assert abs(A)>4*rad and abs(D)-2*rad>Q("2.5e-21")
        truth="+" if D>0 else "-"
        a_sign="+" if A>0 else "-"
        joint[a_sign+truth]+=1
        for k,(est,g,sign,eps) in reports.items():
            assert abs(est-D)+2*rad<=g*eps
            assert sign in ("?",truth)
            counts[str(k)][sign]+=1
        cases_out[label]=dict(n=n,A_sign=a_sign,D_sign=truth,
            inv_upper_milli=ceiling(1000*invbound),gain_upper=ceiling(gainbound),
            interval_1e_minus35={str(k):result(*v) for k,v in reports.items()})
    # Beliebige Störungen mit Budget 3e-27 je Uhr, ohne Rundungsannahme.
    assert 2*385000*Q("3e-27")<Q("2.5e-21")
    return dict(W=W,packet="t3,...,tT",digits=list(DIGITS),
                signs_A_D=joint,counts=counts,cases=cases_out,
                allowed_error_all_51="3e-27",version=1)

def raw(data):
    return json.dumps(data,sort_keys=True,ensure_ascii=False,indent=2)+"\n"

if __name__=="__main__":
    if not __debug__:raise SystemExit("Ohne Optimierung ausführen")
    args=sys.argv[1:]
    if args==["--lesen"]:
        a=json.load(sys.stdin,parse_float=str)
        e=Q(a["fehler"])
        d,g,s=lesen(a["zeiten"],e)
        print(raw(dict(interval_1e_minus35=result(d,g,s,e),gain_upper=ceiling(g))),end="")
    elif args in ([],["--generate"]):
        data=run()
        file=HERE/"leser.json"
        if args:file.write_bytes(raw(data).encode())
        else:assert file.read_bytes()==raw(data).encode()
        print("PASS 51 | W=2051 | A,D",data["signs_A_D"])
        print("Entschieden", {k:51-v["?"] for k,v in data["counts"].items()})
    else:raise SystemExit("Argumente: --lesen oder --generate")
