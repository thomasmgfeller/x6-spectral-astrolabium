# SPDX-License-Identifier: Apache-2.0
"""Deterministische Zertifikate einschliesslich unabhängiger Zeitfehler."""
from fractions import Fraction as Q
from uhren import layout,read,matrix,short,solve,active
from vorstudie import original

def ten(d):return Q(1,10**d)
def dig(x,n=16):
    z=round(x*10**n)
    a,b=divmod(abs(z),10**n)
    return ('-'if z<0 else '')+str(a)+'.'+str(b).zfill(n)

def upper(x,n=26):return dig(Q(-((-x*10**n)//1),10**n),n)

def stability(r,t,c,anchor=None,ref=None):
    A,b,cols=matrix(t,c,ref=ref,anchor=anchor)
    x,D=solve(A,b)
    assert D and r.mv(A,x)==b
    u,v=(cols.index(i)for i in [8,9])
    R=r.Rproposal(A)
    q0=r.defect(R,A)
    assert q0<ten(55)
    # Lineare Abhängigkeit von den Zeitfehlern, Einheitsspalten statt grober
    # Normschätzung vor Subtraktion der beiden fast gleichen Zeilen.
    n=len(t);m=len(b)
    AA=[[0]*m for _ in b];bb=[0]*m;num=Q(0);den=Q(0)
    for h in range(n):
        dt=[Q(int(k==h))for k in range(n)]
        C,d,_=matrix(dt,c,ref=([Q(0)]*4 if ref is not None else None),anchor=anchor)
        Rc=r.mm(R,C)
        y=r.mv(R,[j-k for j,k in zip(d,r.mv(C,x))])
        for i in range(m):
            bb[i]+=abs(y[i])
            for j in range(m):AA[i][j]+=abs(Rc[i][j])
        num+=abs(2*x[v]*y[u]-2*x[u]*y[v])
        den+=abs(y[u]+y[v])
    S=x[u]+x[v]
    assert min(x)>0
    gamma=(x[u]-x[v])/S
    def check(rad):
        q=q0+r.op(AA)*rad
        if q>=1:return None
        # Δx = y + E Δx. Jede Komponente des Restes ist betragsmässig
        # durch q ||Δx|| beschränkt. Auslöschung im Kontrast erhalten.
        X=r.norm(bb)*rad/(1-q)
        rem=q*X
        gap=min(x[u]-bb[u]*rad-rem,x[v]-bb[v]*rad-rem)
        floor=S-den*rad-2*rem
        if floor<=0 or gap<=0:return None
        err=(num*rad+2*S*rem)/(S*floor)
        return dict(q_max=upper(q),error_max=upper(err),contrast_interval=r.box(gamma,err,19))
    return x,D,q0,check

def pulse(r,q,state,h):
    # Das Auswertegerät erhält nur acht Zahlen. Der Simulator hat die Felder.
    samples=[]
    for i,j in [(7,8),(8,9)]:
        a=[]
        for k,l in [(1,1),(-1,1),(1,-1),(-1,-1)]:
            y=state.copy(); y[i]+=h*k; y[j]+=h*l
            val=q.action(y,False)[0]
            a.append(Q(13,7)*val+Q(11,3))
        samples.append(a)
    x=active(samples)
    return x,samples

def geocase(r,n):
    q=r.Case(n);x=q.x;c=q.c;t=x[:n];K=r.K
    rows,cols=layout(n)
    assert all(c.get((i,j),0)==0 or j in cols or j in r.Z for i in rows for j in range(n))
    assert all(i in cols or i in r.Z for i in rows)
    assert all(not x[n+i]for i in r.Z)
    assert all((t[j]-t[i])>Q(9,100) for i,j in c)
    assert 10 in range(n) and {j for i,j in c if i==8}=={9,10}
    assert [(c.get((i,8),0),c.get((i,9),0),c.get((i,10),0)) for i in (11,16,12,13,14,19)]==[(-8,0,0)]*2+[(16,-8,0)]*2+[(-9,16,-8)]*2
    assert all(c.get((i,j),0)==1 and not c.get((j,i),0) for i,j in [(7,8),(8,9)])
    assert all(not c.get((i,j),0) for i in (8,9,10)for j in [11,16,12,13,14,19])
    # Zuerst der Leser, ohne Gewichte, Zielreaktionen, K oder Sollwerttabelle.
    shape=read(t,c)
    assert read([5*p-13 for p in t],c)==shape
    y,D,q0,check=stability(r,t,c)
    assert (y[-5]-y[-4])/(y[-5]+y[-4])==shape
    checks={str(d):check(ten(d))for d in (28,26,24,23,22,21,20)}
    # Zweiter, separat kalibrierter Leser mit nur einem Referenzverhältnis.
    anchor=Q(786361718748578919257229775609,2*10**32)*2**20
    shape2=read(t,c,anchor=anchor)
    assert read([7*p+29 for p in t],c,anchor=anchor)==shape2
    z,D2,q2,check2=stability(r,t,c,anchor=anchor)
    calib={str(d):check2(ten(d))for d in (28,15,12,11,10,9,8,7,6)}
    # Dezimalraster auf den archivierten Mittelpunkten. Ausfall wird nicht als Null ausgegeben.
    grid={}
    for d in (24,22,21,20,19,16,12,10,9,8):
        u=[Q(round(v*10**d),10**d)for v in t]
        try:val=dig(read(u,c))
        except (ValueError,StopIteration):val='KEIN_POSITIVES_PAAR'
        grid[str(d)]={'time_only':val,'ratio_reference':dig(read(u,c,anchor=anchor))}
    # Mindestkontrollen. Die Grenzen beziehen sich auf die angegebenen Zeitwürfel.
    assert Q(checks['21']['error_max'])<Q(1,1000)
    assert Q(calib['8']['error_max'])<Q(1,100)
    assert grid['20']['time_only']=='KEIN_POSITIVES_PAAR'
    # Getrennte Empfindlichkeit des Referenzverhältnisses bei festen Mittelpunktzeiten.
    M,y2,jj=matrix(t,c,anchor=2*anchor)
    z2,_=solve(M,y2)
    vu,vv=z2[-3]-z[-3],z2[-2]-z[-2]
    threshold=(z[-2]-z[-3])/(vu-vv)
    assert 0<threshold<ten(2)
    assert read(t,c,anchor=anchor*(1+threshold))==0
    assert min(z[-3]+threshold*vu,z[-2]+threshold*vv)>0
    scaled=[dig(read(t,c,anchor=anchor*(1+h)),17)for h in [-ten(3),ten(3)]]
    # Erst nach der Auslese zum Sollwertvergleich wieder Gewichte öffnen.
    a,b=x[n+8],x[n+9];target=(a-b)/(a+b)
    assert x[n+7]/x[-1]==anchor and q.tau[1]==q.tau[2]
    assert q.controls(x)==[Q(0),-ten(14),ten(14),Q(0)]
    assert all(abs(K*s-x[n+j])<ten(56) for s,j in zip(y,cols))
    assert abs(shape2-target)<ten(56) and abs(shape-target)<ten(56)
    assert all(abs(h*x[-1]-x[n+j])<ten(56)for h,j in zip(z,cols[:-2]))
    assert Q(-12,100)<target<Q(-9,100)
    p,signals=pulse(r,q,x,Q(1,1024))
    assert target==p
    # Die vier Wirkungswerte jedes Paares werden bei unveränderten übrigen Feldern erzeugt.
    for h in (Q(1,100),Q(1,10**6)):
        assert pulse(r,q,x,h)[0]==p
    return dict(N=n,rows=rows,columns=cols,determinant_center=dig(D,12),
        determinant_calibrated_center=dig(D2,12),
        J7=dig(K*(t[7]-7),20),clock_gap_20_17=str(t[20]-t[17]),anchor_relative_zero=dig(threshold,18),anchor_minus_plus_permille=scaled,shape=dig(shape,23),
        contrast_verified=r.box(target,2*r.rad/(a+b-2*r.rad),23),
        w8=r.box(a,r.rad,21),w9=r.box(b,r.rad,21),difference=r.box(a-b,2*r.rad,21),
        calibrated=dig(shape2,23),short=dig(short(t),18),time_error=checks,
        time_error_with_reference=calib,decimal_grid_center=grid,
        action_readout=dig(p,23),action_samples=[[str(e) for e in row]for row in signals],
        pulse_h='1/1024',resistance_ratio=dig(b/a,17),
        q_center_bound='1e-55')
def run(r):return [geocase(r,n)for n in (25,26)]
if __name__=='__main__':
    with original() as (r,_):
        for x in run(r):
            print(x['N'],x['shape'],x['short'],x['determinant_center'],x['determinant_calibrated_center'])
            for k in ['time_error','time_error_with_reference','decimal_grid_center']:
                print(k,{p:(None if v is None else v.get('error_max',v))for p,v in x[k].items()})
