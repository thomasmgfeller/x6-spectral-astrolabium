# SPDX-License-Identifier: Apache-2.0
"""Zusatzprobe mit verschwindender Quellendifferenz. Vollständiger Einschluss des erweiterten Systems."""
from fractions import Fraction as Q

def equal(q,r,mask,rf):
    # Gleichheit durch Kopieren der Spalte w8 nach w9. Eine Spalte bleibt für κ.
    n=q.n;k=Q(104);m=4
    test=rf.Model(q,r,mask,k,m)
    U=test.U;D=test.D
    x=test.seed.copy();x[n+9]=x[n+8];prep=[Q(0)]*3
    pos=U.index(n+9)
    def system(x,prep,k):
        f=rf.Model(q,r,mask,k,m)
        _,g,H=f.action(x,prep)
        A=f.matrix(H,True)
        _,orig,_=q.action(x[:2*n],False)
        orig.extend([Q(0)]*4)
        for i,row in zip(U,A,strict=True):
            row[U.index(n+8)]+=row[pos]
            row[pos]=(g[i]-orig[i])/k
        return A,[g[i]for i in U]
    def move(x,prep,k,y):
        a=y[pos];y=y.copy();y[pos]=Q(0)
        x,prep=test.move(x,prep,y,True)
        x[n+9]=x[n+8]
        return x,prep,k+a
    for it in range(20):
        A,g=system(x,prep,k)
        R=r.Rproposal(A);d=r.mv(R,g)
        if r.norm(d)<Q('1e-55'):break
        if it==19:raise ValueError('Newton')
        x,prep,k=move(x,prep,k,[-Q(round(t*10**84),10**84) for t in d])
    assert x[n+8]==x[n+9] and k>1
    assert x[15]==test.seed[15] and x[22]==test.seed[22] and x[17]+x[20]==test.seed[17]+test.seed[20]
    # G = G_alt + κ (B u + b). B ist die Steigung nach allen Nicht-κ-Koordinaten.
    hi=system(x,prep,k+1)[0]
    B=[[u-v for u,v in zip(a,b,strict=True)] for a,b in zip(hi,A,strict=True)]
    assert all(row[pos]==0 for row in B)
    L=q.L+2*r.op(B)
    rad=Q('1e-40');eta=r.defect(R,A)+r.op(R)*L*rad
    assert eta<Q('1e-18') and r.norm(d)+eta*rad<rad
    for i,col in enumerate(r.tp(A)):
        u=[Q(int(i==j)) for j in range(D)]
        gp=system(*move(x,prep,k,u))[1]
        gm=system(*move(x,prep,k,[-t for t in u]))[1]
        assert [(a-b)/2 for a,b in zip(gp,gm,strict=True)]==col
    info=dict(iterations=it,radius='1e-40',lipschitz=str(L),q_max=r.box(eta,0,32)[1],
              step_max=r.box(r.norm(d),0,61)[1])
    return k,(x,prep,info,R)
