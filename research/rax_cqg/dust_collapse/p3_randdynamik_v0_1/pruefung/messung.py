# SPDX-License-Identifier: Apache-2.0
"""Rückwärtsauslese. Keine Randdaten oder Zielgewichte als Eingaben."""
from fractions import Fraction as Q

def A(t,c,j):
    return -(19+sum(a*(t[j]-t[l])*(t[j]-t[l])for (l,h),a in c.items()if h==j and a))/2

def D(t,c,i,j):
    return sum(a*(t[j]-t[l]) for (l,h),a in c.items()if h==j and a and not i<=l<j)

def clocks(t,c,s,k):
    w={};u={};den={}
    for i in (10,9,8):
        den[i]=k/s-D(t,c,i,i)
        term=sum(D(t,c,i,j)*w[j]for j in range(i+1,11))
        w[i]=(k*(t[i]-t[i-1])+s*A(t,c,i)+term)/den[i]
        u[i]=w[i]/s-1-s*A(t,c,i)/k
    b=2*u[9]-u[8]-u[10]
    m=(2*u[9]-(t[9]-t[8]-1)-(w[9]/s-1))/b
    return w,u,m,b,den

def test(f,x,p,leser,box):
    n=f.n;q=f.q;r=f.r;s=f.s;k=f.k;m=f.m
    a,b,c=p
    old=q.action(x[:2*n])[1]
    val,g,H=f.action(x,p)
    times=x[:n];w=x[n:2*n];u=x[-4:]
    coeff={(i,j):v for (i,j),v in q.c.items() if j in (8,9,10) and v}
    use=sorted({7,8,9,10}|{i for i,j in coeff})
    assert all(j in (8,9,10) for (i,j) in q.c if i in (8,9,10))
    eq=[];F=[];G=[];P=[];e=[];rho=[]
    for h,i in enumerate([8,9,10,n-1]):
        E=times[i]-times[i-1]-1 if h<3 else (times[i]-times[0])/f.h-1
        R=w[i]/s-1 if h<3 else Q(0)
        prev=[a,u[0],u[1],c][h]
        F.append(k*(u[h]-E));G.append(k*(u[h]-R));P.append(k*m*(u[h]-prev))
        e.append(E);rho.append(R)
        if h<3:
            assert A(times,coeff,i)==old[n+i]
            assert -sum(old[i:11])==sum(D(times,coeff,i,j)*w[j]for j in range(i,11))
            assert H[i-1][i]==w[i]+k
    assert 3*k+128*w[-1]*sum(v for (i,j),v in q.c.items()if j==n-1)>0
    P11=k*m*b
    eq=[old[7]-F[0],old[8]+F[0]-F[1],old[9]+F[1]-F[2],old[10]+F[2],old[n-1]+F[3]/8]
    eq.extend(old[n+i]+G[h]/s for h,i in enumerate((8,9,10)))
    eq.extend(P[h]-v-F[h]-G[h]for h,v in enumerate([P[1],P[2],P11,0]))
    assert eq==[g[j]for j in [7,*q.B,2*n,2*n+1,2*n+2,2*n+3]]
    assert g[0]==old[0]-F[3]/8 and g[1:3]==old[1:3]
    assert r.norm(eq)<Q('1e-52') and P11-P[2]>Q(64,5)*w[10]+Q(37,50)*s
    assert x[7]-x[19]>Q(8,5)+Q('2e-40')
    t={i:times[i]for i in use}
    W,U,M,B,den=clocks(t,coeff,s,k)
    assert abs(M-m)<Q('1e-47')
    assert all(abs(W[j]-w[j])<Q('1e-50') and abs(U[j]-u[j-8])<Q('1e-50')for j in W)
    assert clocks({i:v+11 for i,v in t.items()},coeff,s,k)==(W,U,M,B,den)
    # Schichtgesetz und früher Leser bei 8 aus #535.
    shells=[[14,18,19,22],[12,13],[11,16,17,20]]
    signal=leser.law(leser.moments(t,shells),t[8]-t[7])
    R89=leser.work(signal,t[9]-t[8]);assert R89==old[n+8]-old[n+9]
    assert abs(R89+(G[0]-G[1])/s)<Q('1e-51')
    past={i for i,j in q.c if j==7}|{7}
    pair=leser.look({i:x[i] for i in past|{8}},{j:w[j] for j in (7,11,12,13,14)},
                    {(i,j):v for (i,j),v in q.c.items() if j in past and v})
    C=(w[8]-w[9])/(w[8]+w[9])
    assert abs(pair['contrast']-C)<Q('1e-46')
    # Alle Zeiten dürfen um 10^-8 gestört sein. Der zweite Radius deckt die Wurzel ab.
    noise=Q('1e-8');rad=Q('1e-40')
    W,U,M,B,den=clocks({i:box.around(v,noise+rad) for i,v in t.items()},coeff,s,k)
    assert all(v.l>30000 for v in den.values()) and B.l>Q(1,1000)
    Cb=(W[8]-W[9])/(W[8]+W[9])
    ew=max((W[i]-w[i]).upper()+rad for i in W)
    eqv=max((U[i]-u[i-8]).upper()+rad for i in U)
    ec=(Cb-C).upper()+Q('1e-35')
    assert ew<Q('1e-9') and eqv<Q('1e-6') and ec<Q('1e-6')
    assert (M-m).upper()<Q('0.01') and M.covers(m)
    def fmt(y):return r.dec(y,16)
    def vec(v):return [fmt(y)for y in v]
    return dict(used_times=use,clock_error=str(noise),m_interval=[r.box(M.l)[0],r.box(M.h)[1]],
            weight_error_max=r.box(ew,0,21)[1],field_error_max=r.box(eqv,0,21)[1],
            contrast_error_max=r.box(ec,0,21)[1],second_difference_min=r.box(B.l)[0],
            before=vec(old[:3]),after=vec(g[:3]),initial_reference=vec(q.j[:3]),
            J7=fmt(old[7]),boundary=vec([old[i]for i in q.B]),P=vec(P),P11=fmt(P11),
            jump=fmt(P11-P[2]),f=vec(F),g=vec(G),strains=vec(e),densities=vec(rho),
            contrast=fmt(C),raw_contrast=fmt((w[8]-w[9])/(w[8]+w[9]+2*k)),exchange=fmt(R89),
            relative_percent=fmt((w[9]/w[8]-1)*100),times=vec(x[8:11]+[x[n-1]]),
            weights=vec(w[8:11]),field=vec(u))
