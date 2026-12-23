"""X6-QGC-03. Conditional design. NO device I/O or experimental data."""
import sys, math
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from analyse import angles,check,near,maxerr
from q03_optik.grenzen import budget,F
from q03_spektrum.spektral import Spectrum
from q03_test.masken import four,B,Q
from math import log,log1p,expm1,exp,fsum,ceil,sin,pi,radians,sqrt,gcd
from itertools import product
R=Path(__file__).resolve().parent
D=2e-6
K=1.5
def limit(axis=.05,gain=.005,eta=0.,w=300):
    c=sin(pi/w)**2
    e=8*radians(axis)+2*gain+2*(1+gain)*eta
    check(0<=e<1-c,'scope')
    return (sqrt(2)+3*e)/(1-c-e)
def operational():
    print('Central conditional probability budget, one analyser axis at a time (percentage points)')
    print('a L a_read j_read | stack | spectrum | spectral tilt | read XY worst | drift | total | remaining phase mrad before drift')
    sp=Spectrum()
    for a,l,b,j,dr in [('.1',100,.1,.1,13.486938),('.05',300,.05,.05,13.486938),('.05',300,.05,.01,13.486938),('.05',300,.05,.01,5),('.025',300,.025,.01,5)]:
        u,_,_,_,_,t=budget(F(a),F(1,l))
        u,t=float(u),float(t)
        p=[t,sp.envelope(.05,.005)/2,u/(4*(1-u)),max(maxerr(l,b,j))]
        rem=.01-fsum(p)
        p.append(sin(dr/2000))
        print(a,l,b,j,'|',*['%.6f'%(100*x) for x in p+[fsum(p)]],'| %.4f'%(2000*math.asin(rem) if rem>0 else 0))
def models(T=.2,ratio=.5,C=.95,X=.94,leak=.01,b=B):
    # m=0,1,2 for O,H,V. z is the sign of the balanced port difference.
    check(0<=T<=1 and 0<=ratio<=1 and 0<=leak<=1 and abs(C)<=1 and abs(X)<=1,'model')
    for m,(axis,d,t) in enumerate((('Y',-C,1.),('X',X*(1-leak)/2,(1+leak)/2),('X',-X*(1-leak)/2,(1+leak)/2))):
        for *_,w in angles(axis):
            s0=Q*T*(t+w*d)/2
            s1=Q*T*ratio*(t-w*d)/2
            yield m,w,four(s0,s1,b)
def scores(m,w):
    z=(-1,1,-1)[m]*w
    return (0,z-K*(m==0),-z-K*(m==0),-2*K*(m==0))
def rate(data,ls,lam,t):
    check(0<lam<min(ls[0]/3,*ls[1:]) and t>0,'lambda or t')
    a=[]
    for m,w,p in data:
        l=ls[m]
        z=fsum(y*expm1(-t*log1p(lam*x/l)) for x,y in zip(scores(m,w),p,strict=True))
        a.append(l*log1p(z)/8)
    return t*lam*3*D+fsum(a)
def plan(data,equal=False):
    # Each sign occurs exactly four times. H and V retain separate probabilities.
    short=[]
    for m,w in product(range(3),(1,-1)):
        ps=[p for i,z,p in data if (i,z)==(m,w)]
        check(len(ps)==4 and len(set(ps))==1,'sign symmetry')
        short.append((m,w,ps[0]))
    choices=[]
    for a,h in product(range(1,7),repeat=2):
        if gcd(a,h)!=1 or (equal and a!=h):continue
        ls=(a,h,h)
        for z in range(1,96):
            lam=z/100*min(a/3,h)
            for j in range(1,31):
                t=j/20
                r=4*rate(short,ls,lam,t)-3*t*lam*3*D
                if r>=0:continue
                n=ceil((t*log(500)+log(20))/(-8*r))
                choices.append((8*n*sum(ls),n,ls,lam,t))
    if not choices:return None
    _,n,ls,lam,t=min(choices)
    n=1000*ceil(n/1000)
    r=rate(data,ls,lam,t)
    miss=exp(t*log(500)+8*n*r)
    check(miss<=.05,'power')
    return n,ls,lam,t,miss
def loge(counts,n,ls,lam):
    check(type(n)==int and n>0 and len(ls)==3 and all(type(i)==int and i>0 for i in ls),'plan')
    check(0<lam<min(ls[0]/3,*ls[1:]) and len(counts)==24,'plan')
    factors=[]
    for (m,w,_),c in zip(models(),counts,strict=True):
        check(len(c)==4 and all(type(i)==int and i>=0 for i in c) and sum(c)==n*ls[m],'denominator')
        factors.extend(i*log1p(lam*u/ls[m]) for i,u in zip(c,scores(m,w),strict=True))
    return fsum(factors)-lam*8*n*3*D
def check_null():
    eta=( (K*(1-sin(pi/300)**2)-sqrt(2))/(3+K) -8*radians(.05)-.01)/2.01
    print('k0 %.9f | eta_max %.9f | bound at eta=.001 %.9f'%(limit(),eta,limit(eta=.001)))
    check(limit(eta=.001)<K<limit(eta=.00102),'reserve')
    # Unit Bloch circle. Both nulls have the same sharp envelope.
    best=0.
    for i in range(720):
        f=i*pi/360
        for h,v in product((0,.1,.7,1.),repeat=2):
            best=max(best,-sin(f)+(h-v)*math.cos(f))
    near(best,sqrt(2))
    print('Sharp null %.9f | polarising mask or setting dependence 2.000000000'%best)
def show(T=.2,ratio=.5,C=.95,X=.94,leak=.01,b=B,equal=False):
    d=list(models(T,ratio,C,X,leak,b))
    g=Q*T*((1-b[0])+ratio*(1-b[1]))/2
    raw=fsum(fsum(x*y for x,y in zip(scores(m,w),p))/8 for m,w,p in d)-3*D
    near(raw,g*(C+(1-leak)*X-K)-K*sum(b)-3*D)
    print('%.6f %.3f %.6f %+10.5f |'%(T,ratio,C,raw*1e6),end=' ')
    a=plan(d,equal) if raw>0 else None
    if not a:
        print('NO POSITIVE PLAN')
        return
    n,ls,lam,t,miss=a
    print(n,'x',ls,'%.9f %.2f %.8f'%(lam,t,miss),'|',8*n*sum(ls),'| %.1f'%(8*n*sum(ls)/1e4))
    return a
def tests(a):
    n,ls,lam,t,miss=a
    p=list(models())
    c=[]
    for m,w,f in p:
        g=[round(n*ls[m]*x) for x in f[1:]]
        c.append([n*ls[m]-sum(g),*g])
    z=loge(c,n,ls,lam)
    check(z>log(500),'positive control')
    blank=[[n*ls[m],0,0,0] for m,_,_ in p]
    for i in (0,3):
        check(loge([x if not i else x[::-1] for x in blank],n,ls,lam)<0,'negative control')
    for table,l in [(c[:-1],lam),(c,0),(c,min(ls[0]/3,*ls[1:])),(c[::-1],lam),([[-1,1,0,n*ls[0]]]+c[1:],lam)]:
        try:loge(table,n,ls,l)
        except ArithmeticError:continue
        raise ArithmeticError('failure undetected')
    print('PASS | synthetic rounded counts logE %.6f | 2 negative and 5 invalid controls'%z)
if __name__=='__main__':
    operational()
    check_null()
    print('T0 ratio C W per million | n x lO,H,V lambda t miss | eligible | seconds')
    show(equal=True)
    a=show()
    tests(a)
    for T in (.05,.1,.15,.3,.4):show(T)
    for C in (.80,.70,.66):show(C=C)
    print('Coupled illustrative filter scenario at fixed eligible rate, tau .05 beta .005')
    for w in (3,2,1,.5):
        s=Spectrum(w)
        show(T=.2*s.flux/Spectrum().flux,C=.95*s.transfer(.05,.005).real)
