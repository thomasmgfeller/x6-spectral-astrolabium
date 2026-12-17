# SPDX-License-Identifier: Apache-2.0
"""Gegenpaare bei gleichem Material und gleichem Zeitkontrast.
Rationale Prüfung in Anlehnung an #543/t3pair/t3.py.
"""
import sys,json
from pathlib import Path
from math import lcm
HERE=Path(__file__).resolve().parent
BASE=HERE.parent/'vorstudie'
sys.path.insert(0,str(BASE/'basis'))
from cells import Model,Q,D,dec,controls,K,inv,trans,norm,solve,dot,raw,num,Z,zparam,radius,U
from modell import op

W=(2042,2054,2051,2048)
RAD=Q('1e-38')
V=10**65
LEVELS={'a':(16,13,13),'b':(16,16,13),'c':(16,16,14),'d':(17,17,14),'p':(None,16,14),'q':(None,17,14)}

def read(path):
    return json.loads((BASE/path).read_bytes())
def contrast(x):
    return x[9]-2*x[8]+x[7]
def centre(n):
    # Reproduzierbare Wahl aus den Mittelpunkten der V-Paare von #543.
    old=read('t3pair/edge.json')
    lo,hi=[old[f'V{n}{s}'] for s in ('-','+')]
    def mean(u,v):
        return [(Q(a)+Q(b))/2 for a,b in zip(u,v,strict=True)]
    p=[round(v,35)for v in mean(lo['p'],hi['p'])]
    Y=[mean(a,b)for a,b in zip(lo['X'],hi['X'],strict=True)]
    return p,Y,[round(contrast(Y[2]),24),round(controls(Y[0])[0],17),round(controls(Y[0])[3],14)]
def proposal(q,sign):
    p,Y,v=centre(q.n)
    v[2]-=sign*Q('4.9e-15')
    p=list(map(dec,p))
    X=[list(map(dec,x))for x in Y]
    for _ in range(10):
        for i in (0,2):X[i]=q.solve(p,W[i],X[i])[0]
        C=q.deriv(X[0],p,W[0])[0]
        T=trans(q.padded(q.deriv(X[2],p,W[2])[1]))
        J=[[contrast(col)for col in T], C[0], C[3]]
        z=[contrast(X[2]),controls(X[0])[0],controls(X[0])[3]]
        dp=[a[0]for a in solve([t[2:]for t in J],[[dec(b)-a]for a,b in zip(z,v)])]
        if norm(dp)<D('1e-70'):break
        p[2:]=[a+b for a,b in zip(p[2:],dp,strict=True)]
    else:raise ValueError('Newton')
    for i in (1,3):X[i]=q.solve(p,W[i],X[i])[0]
    return list(map(Q,p)),[list(map(Q,x))for x in X],v

def contract(q,p,X,v):
    # Vier Zustände, dazu ausschliesslich a,b,c als freie Parameter.
    m=len(q.idx);r=4*m+3
    G=[];L=[]
    for t,(x,w) in enumerate(zip(X,W,strict=True)):
        g,A,B=q.eq(x,p,w)
        G.extend(g)
        for a,b in zip(A,B,strict=True):
            row=[Q(0)]*r
            row[t*m:(t+1)*m]=a
            row[-3:]=b[2:]
            L.append(row)
    row=[Q(0)]*r
    for j,c in ((7,1),(8,-2),(9,1)):row[2*m+q.idx.index(j)]=Q(c)
    G.append(contrast(X[2])-v[0]);L.append(row)
    for i,target in zip((0,3),v[1:],strict=True):
        row=[Q(0)]*r
        for j,t in enumerate(Z):row[q.idx.index(t)]=K*(Q(i==j)-Q(1,5))
        G.append(controls(X[0])[i]-target);L.append(row)
    assert len(L)==len(G)==r
    # Dezimalrechnung liefert nur den Vorschlag. Ab jetzt exakte Schranken.
    R=[[round(Q(x)*V) for x in row] for row in inv([list(map(dec,u)) for u in L])]
    H=lcm(*(e.denominator for row in L for e in row))
    cols=[[(i,e.numerator*(H//e.denominator)) for i,e in enumerate(c) if e] for c in trans(L)]
    defect=Q(max(sum(abs((V*H if i==j else 0)-sum(a[k]*e for k,e in c)) for j,c in enumerate(cols)) for i,a in enumerate(R)),V*H)
    denominator=lcm(*(e.denominator for e in G))
    g0=[e.numerator*(denominator//e.denominator)for e in G]
    beta=Q(max(abs(dot(a,g0))for a in R),denominator*V)
    amp=Q(op(R),V)
    # Bei festen κ,m sind die drei Quellen affin. Nur der Volumenterm ist quadratisch.
    assert q.L<640
    c=defect+amp*q.L*RAD
    assert defect<Q('1e-45') and c<Q('1e-12') and beta+c*RAD<RAD
    return dict(dimension=r,defect_lt='1e-45',contraction_lt='1e-12',radius='1e-38',beta_lt='1e-38')

def membership(q,p,X):
    # Einschluss in die alten Suchboxen auch nach Transformation der Quellen.
    def vector(p,X):
        return [x[i]-(X[0][i]if j else 0) for j,x in enumerate(X[:3])for i in q.idx]+zparam(p)
    h=p[0]*p[1]
    err=[RAD]*len(q.idx)+[2*RAD]*(2*len(q.idx))+[Q(0),Q(0)]+[h*RAD]*3
    v=vector(p,X)
    found=[]
    for row in read('basis/boxen.json'):
        if row['n']!=q.n:continue
        centre=vector(list(map(Q,row['p'])),[list(map(Q,x))for x in row['X']])
        if all(abs(a-b)+e<=Q(z,U)for a,b,e,z in zip(v,centre,err,radius(q),strict=True)):
            assert 'skipped' not in row
            found.append(row['key'])
    assert 'N'+str(q.n) in found
    return found

def verify(n,sign):
    q=Model(n)
    p,X,v=proposal(q,sign)
    assert p[:2]==centre(n)[0][:2] and 50<p[0]<160 and 2<p[1]<6
    proof=contract(q,p,X,v)
    fixed=q.seed()
    for x in X:
        assert all(x[i]==Q(a)for i,a in enumerate(fixed)if i not in q.idx)
        assert all(x[j]-x[i]>2*RAD for i,j in q.E)
        assert all(RAD<x[n+i]<1-RAD for i in range(n)if i not in Z)
        assert norm(controls(x))+2*K*RAD<Q('1e-7')
    d=X[2][n+9]-X[2][n+8]
    assert sign*d>Q('1.776e-18')+2*RAD
    assert abs(contrast(X[2])-v[0])<=4*RAD
    assert v[0]>0
    # Jede Meldung von Grund auf getrennt prüfen, einschliesslich der Kontrollkräfte.
    old=read('t3/messungen.json')
    packets=old[f'V{n}+']
    assert packets==old[f'V{n}-']
    early=controls(X[0])+controls(X[1])+[X[0][3]]
    for label,(time,f,b) in LEVELS.items():
        precision=[f,13,13,b,13,13,13,b]+([time]if time else [])
        values=list(map(Q,packets[label]))
        assert len(values)==len(precision)
        for i,(digits,a)in enumerate(zip(precision,values,strict=True)):
            assert (a*10**digits).denominator==1
            error=(2*K if i<8 else 1)*RAD
            assert (abs(early[i]-a)+error)*10**digits<Q('0.491')
    # Unabhängig vom passiven Protokoll zusätzlich t3 bei allen vier Stellungen.
    t3_17=[round(u[3]*10**17)for u in X]
    assert all(abs(u[3]*10**17-z)+RAD*10**17<Q(1,2)for u,z in zip(X,t3_17,strict=True))
    edge=read("t3pair/edge.json")
    for side in ("-","+"):
        prev=edge[f"V{n}{side}"]
        rho=Q(prev["radius"])
        assert all(abs(Q(x[3])*10**17-z)+rho*10**17<Q(1,2)
                   for x,z in zip(prev['X'],t3_17,strict=True))
    return dict(n=n,sign=sign,p=list(map(num,p)),X=[list(map(num,x))for x in X],
                exact_A=num(v[0]),exact_P15_minus=num(v[1]),exact_P22_minus=num(v[2]),
                D_center=num(d),W=list(W),t3_17=t3_17,coincident_with=f'V{n}±',d_packet=packets['d'],
                min_slack_steps_gt='0.009',boxes=membership(q,p,X),**proof)
def run():
    out={}
    for n in (25,26):
        a,b=[verify(n,s)for s in (-1,1)]
        assert a['p'][:2]==b['p'][:2]
        assert all(a[k]==b[k]for k in ('exact_A','exact_P15_minus','d_packet','t3_17'))
        assert Q(a['exact_P22_minus'])-Q(b['exact_P22_minus'])==Q('9.8e-15')
        assert all(abs(Q(x)-Q(y))>2*RAD for x,y in zip(a['p'][2:],b['p'][2:]))
        # Auch identische Rundungen der Zeit an 3 sind keine exakte Zeitaussage.
        assert all(Q("2.7e-20")+2*RAD<abs(Q(x[3])-Q(y[3]))<Q("2.9e-20")-2*RAD
                   for x,y in zip(a['X'],b['X'],strict=True))
        for sign,r in zip(('-','+'),(a,b)):out[f'C{n}{sign}']=r
    return out
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Keine Optimierung')
    result=run()
    for k,v in result.items():print(k,v['exact_A'],v['D_center'],v['boxes'])
    path=HERE/'contrast.json'
    if '--generate' in sys.argv:path.write_bytes(raw(result).encode())
    else:assert path.read_bytes()==raw(result).encode()
    print('PASS 4 histories, 16 equilibria, matched material, A and six protocols')
