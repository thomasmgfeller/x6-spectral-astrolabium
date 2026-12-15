# SPDX-License-Identifier: Apache-2.0
from fractions import Fraction as Q
from randfeld import Model,enc
from intervall import tube
from messung import test

def difference(f,x,p):
    # Jede Achse ist höchstens quadratisch. Die Gradientenspalten sind höchstens quadratisch.
    v,g,H=f.action(x,p)
    assert f.r.tp(H)==H
    for j in range(len(x)):
        y=x.copy();y[j]+=1
        a,l,_=f.action(y,p,der=False)
        y[j]-=2
        b,h,_=f.action(y,p,der=False)
        assert (a-b)/2==g[j] and a+b-2*v==H[j][j]
        assert all((u-t)/2==z for u,t,z in zip(l,h,H[j],strict=True))
    # Getrennte Überprüfung des inversen Problems in seinen tatsächlichen Koordinaten.
    A=f.matrix(H,True)
    for i,col in enumerate(f.r.tp(A)):
        u=[Q(int(i==j))for j in range(f.D)]
        y,a=f.move(x,p,u,True);z,b=f.move(x,p,[-w for w in u],True)
        plus=f.action(y,a,der=False)[1];minus=f.action(z,b,der=False)[1]
        assert col==[(plus[j]-minus[j])/2 for j in f.U]

def record(f,row,accept=True):
    x,p,info,R=row;n=f.n;q=f.q;r=f.r
    rad=Q(info['radius'])
    wmin=min(x[n+j] for j in range(n) if j not in r.Z)-rad
    assert wmin>0 and max(x[n:2*n])+rad<1
    assert all(x[n+j]==0 for j in r.Z)
    dmin=min(x[j]-x[i]for i,j in q.c)-2*rad
    assert dmin>Q(9,100)
    worst=r.norm(q.controls(x));err=2*r.K*rad
    assert worst+err<Q('1e-7') if accept else worst-err>Q('1e-7')
    C=(x[n+8]-x[n+9])/(x[n+8]+x[n+9])
    return dict(N=n,cert=info,state=list(map(str,x)),prep=list(map(str,p)),coords=f.U,
            max_control=r.box(worst,err,21),controls=[r.dec(v,21)for v in q.controls(x)],
            accepted=accept,min_weight=r.box(wmin)[0],min_gap=r.box(dmin)[0],contrast=r.dec(C,15))

def run(r,masks,leser,box):
    models={n:Model(r.Case(n),r,masks[n-25]) for n in (25,26)}
    inv={n:f.solve()for n,f in models.items()}
    fix={n:[Q(round(v*10**11),10**11) for v in inv[n][1]] for n in inv}
    out={};evidence={}
    for n,f in models.items():
        q=f.q;p=fix[n]
        assert all(abs(t-u)+Q('1e-40')<Q('5e-12')for t,u in zip(p,inv[n][1],strict=True))
        main=f.solve(p,seed=inv[n][0]);x,_,_,R=main
        difference(f,x,p)
        res=test(f,x,p,leser,box)
        bound=tube(f,x,p,R)
        other=Model(q,r,masks[n-25],64,4)
        alt=other.solve()
        data={'calibration':record(f,inv[n]),'fixed':record(f,main),
              'zero':record(f,f.solve([Q(0)]*3),False),
              'swap':record(f,f.solve(fix[51-n]),False),'k64':record(other,alt)}
        assert Q(data['fixed']['contrast'])<0<Q(data['k64']['contrast'])
        # Unabhängige Einschliessungen an beiden Übergängen ab dem alten Referenzzustand.
        for W in (2034,2035,2061,2062):
            row=f.solve(p,W)
            data[str(W)]=record(f,row,W in (2035,2061))
            assert r.norm([a-b-(W-2048)*Q(v)for a,b,v in zip(row[0],x,bound['tangent'],strict=True)])+Q('1e-40')<Q(bound['radius'])
        out[str(n)]=dict(main=res,tube=bound,prep=[r.dec(u,11)for u in p],
                       controls={k:d['max_control']for k,d in data.items()})
        evidence[str(n)]=data
    return {'Befund':out,'Zustaende':evidence}
