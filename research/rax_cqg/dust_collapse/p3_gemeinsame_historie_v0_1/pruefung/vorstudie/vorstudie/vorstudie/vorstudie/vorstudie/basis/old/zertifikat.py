# SPDX-License-Identifier: Apache-2.0
"""Rationale Einschliessung der Lösungen und der lokalen Sensitivitätsränge."""
from modell import *
from inverse import ABS,DEL
from erzeugen import raw
from math import lcm
from itertools import combinations
def mats(A):return [list(map(Q,row)) for row in A]
def cert_product(A,B):
    def integers(M):
        d=lcm(*(v.denominator for row in M for v in row))
        return d,[[int(v.numerator)*(d//v.denominator) for v in row] for row in M]
    a,X=integers(A);b,Y=integers(B)
    return [[Q(v,a*b) for v in row] for row in mm(X,Y)]
def add(A,B):return [[a+b for a,b in zip(x,y,strict=True)]for x,y in zip(A,B,strict=True)]
def defect(A,B):
    return op([[u-(i==j)for j,u in enumerate(v)]for i,v in enumerate(cert_product(A,B))])
def upper(x):return str((dec(x)*D('1.00000000000000000001')).__format__('.22E'))
def approx(x):return format(dec(x),'.15E')
def rank(J,indices,error):
    L=[J[i] for i in indices]
    R=mats(inv([list(map(dec,row)) for row in L]))
    u=defect(R,L)+op(R)*error
    assert u<Q('1e-12')
    return dict(rows=indices,defect_upper=upper(u),gain_upper=[upper(sum(map(abs,a))+u*op(R)/(1-u)) for a in R],
                nominal_inverse_rows=[approx(sum(map(abs,a)))for a in R])
def one(q,xx,pp,w):
    x=list(map(Q,xx));p=list(map(Q,pp));n=q.n
    assert len(x)==2*n+4 and len(p)==5
    assert 50<p[0]<160 and 2<p[1]<6
    for i,v in enumerate(q.seed()):
        if i not in q.idx:
            assert x[i]==Q(v)
    Dg,A,B=q.eq(x,p,w)
    # Die numerische Inverse dient lediglich als Vorschlag. Produkte in Q.
    R=mats(inv([list(map(dec,l)) for l in A]))
    rad=Q('1e-70')
    a=op(R);c=defect(R,A)+a*q.L*rad
    beta=norm(mv(R,Dg))
    assert c<Q('1e-35') and beta+c*rad<rad
    minclock=min(x[j]-x[i] for i,j in q.E)
    weight=[x[n+i] for i in range(n) if i not in Z]
    assert minclock>2*rad and min(weight)>rad and max(weight)<1-rad
    P=controls(x)
    # Doppeltes Stellersignal aus den unveränderten Schichtkoeffizienten.
    z={j:v for i,j,v in q.r if i==20}
    y={j:v for i,j,v in q.r if i==17}
    assert set(z)==set(y) and all(z[j]-y[j]==(Q('1e-11') if j==18 else 0) for j in z)
    b=sum(v*x[n+j] for j,v in z.items())
    assert K+b>K-25
    rest=(P[1]-P[2])*(K+b)+K*Q('1e-11')*x[n+18]*(x[18]-x[17])
    assert abs(rest)<Q('1e-68')
    # X ist ein Vorschlag für das implizite Differential nach k,m,a,b,c.
    X=mats(solve([list(map(dec,l)) for l in A],[[-dec(v) for v in l] for l in B]))
    res=op(add(cert_product(A,X),B))
    # Die Ableitung der beiden Materialspalten nach dem Zustand kommt
    # nur von den vier quadratischen Feldgliedern.
    Lb=Q(10**7)
    assert 1/S<255
    eta=a*(res+(q.L*op(X)+Lb)*rad)/(1-c)
    e=2*K*eta
    assert e<Q('1e-43')
    M=[[Q(0)]*5 for _ in range(len(x))]
    for i,v in zip(q.idx,X,strict=True):M[i]=v
    C=trans([force_der(col) for col in trans(M)])
    return C,e,P,dict(W=w,radius=str(rad),contraction_upper=upper(c),beta_upper=upper(beta),
       input_derivative_error_upper=upper(e),minclock=approx(minclock),minweight=approx(min(weight)),
       max_force=approx(norm(P)),difference=approx(x[n+9]-x[n+8]),identity_residual=upper(abs(rest))),M
def diff(A,B):return [[x-y for x,y in zip(u,v)]for u,v in zip(A,B)]
def block(task):
    key,item=task;n=item['n'];q=Model(n)
    p=item['params'];X=item['X']
    results=[one(q,x,p,w)for x,w in zip(X,[2048,2042,2054,2051],strict=True)]
    C,E,P,cert,M=map(list,zip(*results))
    assert all(norm(v)+2*K*Q('1e-70')<Q('1e-7') for v in P)
    assert abs(Q(X[-1][n+9])-Q(X[-1][n+8])-Q(item['D']))<Q('1e-80')
    assert abs(Q(item['D']))>Q('1e-60')
    A=C[1]+C[2]
    H=diff(A,C[0]+C[0])
    more=A+[M[1][n+4]]
    ix=[0,1,3,7,8]
    weight=rank(more,ix,max(E))
    single=rank(H,[0,1,3,2,4],2*max(E))
    # Vier Kräfte einer einzigen Differenz, drei unbekannte Randwerte.
    nuisance=rank([l[2:] for l in H],[0,1,3],2*max(E))
    ar=rank(A,ABS,max(E))
    dr=rank(H,DEL,2*max(E))
    g=[a-b for a,b in zip(M[3][n+9],M[3][n+8])]
    # dD/dy = g J^{-1}, obere Schranke inklusive Sensitivitätsfehlern.
    def error_bound(V,rows,error,steps):
        H=[V[i] for i in rows]
        R=mats(inv([list(map(dec,l)) for l in H]))
        u=defect(R,H)+op(R)*error
        assert u<1
        nominal=mv(trans(R),g)
        err=(sum(map(abs,g))*u+error)*op(R)/(1-u)
        return upper((sum(abs(a)*b for a,b in zip(nominal,steps))+max(steps)*err)/2)
    amp=dict(force13=error_bound(A,ABS,max(E),[Q('1e-13')]*5),
             force13_w9=error_bound(more,ix,max(E),[Q('1e-13')]*4+[Q('1e-9')]),
             force13_w8=error_bound(more,ix,max(E),[Q('1e-13')]*4+[Q('1e-8')]))
    odd=norm([(a-b)/2 for a,b in zip(P[2],P[1])])
    even=norm([(a+b)/2-c for a,b,c in zip(P[2],P[1],P[0])])
    return key,dict(n=n,group=item['group'],roots=cert,absolute=ar,changes=dr,
                    nuisance=nuisance,weight=weight,linear_bounds=amp,ratio=approx(even/odd),extra_minor=single)
def archive(out):
    r=json.loads((HERE/'quellen/Rueckprobe.json').read_text())['models']
    a=json.loads((HERE/'quellen/Lastprognose.json').read_text())
    records={}
    for i,rows in r.items():
        n,k=map(int,i.split('_'));q=Model(n)
        base=q.solve([k,4],cal=True)[1]
        p=list(map(dec,a[i]['coefficients']))
        assert all(y.quantize(D('1e-30'))==b for y,b in zip(base[2:],p))
        for w,s in rows.items():
            x,_=q.solve([k,4]+p,int(w))
            gap=norm([Q(v)-Q(u) for v,u in zip(x,s['solution'],strict=True)])
            assert gap<Q('1e-48')
            pp=controls(x)
            assert all(Q(lo)<=Q(v)<=Q(hi) for v,(lo,hi) in zip(pp,s['controls']))
            assert all(Q(lo)<=Q(x[n+9])-Q(x[n+8])<=Q(hi) for lo,hi in [s['contrast']])
            status='PASS' if norm(pp)<D('1e-7') else 'OUT'
            assert status==s['status']
            records[i+'_'+w]=dict(gap=upper(gap),status=status)
    (out/'Archivvergleich.json').write_text(raw(records))
def run(out,workers):
    from multiprocessing import Pool
    r=json.loads((out/'Referenz.json').read_text())
    cs=json.loads((out/'Kollision.json').read_text())
    r.update(cs)
    r.update(json.loads((out/"Zusatzreferenz.json").read_text()))
    with Pool(workers) as pool:cert=dict(pool.map(block,list(r.items())))
    (out/'Zertifikate.json').write_text(raw(cert))
    archive(out)
if __name__=='__main__':run(HERE/'daten',3)
