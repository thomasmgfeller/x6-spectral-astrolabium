"""X6-QGC-04. Reference wavefronts and reciprocal mode projection. Synthetic only."""
from pathlib import Path
import math, cmath, random, sys, csv, io, json
from math import pi, exp, sqrt, hypot, asin, sin, cos, log, tanh, fsum
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))
from q04_phase import referenz as ref
from q04_mechanik import mechanik as mech

K=2*pi/.000810
W=mech.radius(mech.qin(mech.roots(617.5)[1])+405.)
ZERO=(0.,0.)
KMAX=7800.
WMIN,WMAX=.27,.35
LOSS=.000992
SPEC=.002967
ANALYSER=.00168731
PHI=ref.worst(.0506,ref.V)
def need(test,info):
    if not test: raise ValueError(info)
def near(x,y,tol=3e-12):
    need(abs(x-y)<tol,(x,y))
def dot(x,y):return sum(a*b for a,b in zip(x,y,strict=True))
def add(x,y):return tuple(a+b for a,b in zip(x,y,strict=True))
def mul(t,x):return tuple(t*i for i in x)
def square(x):return dot(x,x)
def diff(a,b):return add(a,mul(-1,b))
def wrap(x):return math.atan2(sin(x),cos(x))
def modes(d,a,s,b,w=W,k=K):
    ell=dot(s,d)/w**2+(k*w)**2*dot(b,a)/4
    phase=k*(dot(a,s)-dot(b,d))/2
    g=exp(-(square(s)+square(d)/4)/w**2-(k*w)**2*(square(b)+square(a)/4)/4)
    bulk=exp(-square(d)/(2*w*w)-(k*w)**2*square(a)/8)
    return ell,phase,g,bulk
def direct(pos,angle,det,tilt,w,k):
    # Independent quadrature of the 1-D fields, separable y,z. No closed overlap formula.
    step=w/20
    norm=(2/pi)**.25/sqrt(w)
    def field(x,p,t):return norm*cmath.exp(-((x-p)/w)**2+1j*k*t*x)
    def integral(p,t,s,b):
        return step*sum(field(j*step,s,b).conjugate()*field(j*step,p,t) for j in range(-190,191))
    return math.prod(integral(*z) for z in zip(pos,angle,det,tilt,strict=True))
def counterexample(w):
    d,a,s,b=ZERO,(50e-6,0.),(.030,0.),ZERO
    ell,delta,g,bulk=modes(d,a,s,b,w)
    near(ell,0)
    need(delta>.005 and bulk>.997,'hidden phase')
    print('w %.9f | False clearance | bulk visibility %.9f | fibre phase %.9f mrad | matched power %.9f | worst p0 %.9f pp'%(w,bulk,delta*1000,g,100*sin(delta/2)))
    return delta
def envelope(D=2.,A=25.,S=5.,B=20.,phi=PHI,loss=LOSS,spec=SPEC,analyser=ANALYSER):
    # D,S in micrometres, A,B in microradians. Scalar deviations always bound Euclidean norms.
    need(all(math.isfinite(t) and t>=0 for t in (D,A,S,B,phi,loss,spec,analyser)) and loss<1,'inputs')
    d,a,s,b=D/1e3,A/1e6,S/1e3,B/1e6
    c=(KMAX*WMAX/2)**2
    u=KMAX*(a*s+b*d)/2
    ell=d*s/WMIN**2+c*b*a-.5*math.log1p(-loss)
    h=(s*s+d*d/4)/WMIN**2+c*(b*b+a*a/4)-math.log1p(-loss)
    need(phi+u<pi and ell<.3,'too large')
    ep=math.expm1(ell)+sin((phi+u)/2)
    need(2*ep<1,'unstable normalization')
    projected=ep/(1-2*ep)
    scalar=tanh(h/4)
    return u,ell,h,ep,projected,scalar,projected+scalar+spec/2+analyser
def invert(ph,coarse_um,coarse_urad,loc=.10,t=.00060,err=0.,align=0.):
    # Nine independently measured angles. 'align' bounds the extra angle/error PER probe.
    need(len(ph)==9 and all(math.isfinite(v) for v in ph) and min(loc,t)>0 and min(err,align)>=0,'data')
    e=err+align
    need(0<=coarse_um and 0<=coarse_urad and max(K*loc*coarse_urad/1e6,K*t*coarse_um/1e3)+2*e<pi,'unresolved branch')
    vec=[]
    for j in range(4):
        r1,r2=ph[1+j*2:3+j*2]
        gap=wrap(r1-r2)
        need(abs(gap)+2*e<pi,'branch')
        need(abs(wrap(r1+r2-2*ph[0]))<=4*e+1e-12,'asymmetry')
        vec.append(gap/(K*loc if j<2 else -K*t))
    return tuple(vec[2:]),tuple(vec[:2]),2*sqrt(2)*e/(K*t),2*sqrt(2)*e/(K*loc)
def probes(loc=.10,t=.00060):
    yield ZERO,ZERO
    for i in range(4):
        for sign in (1,-1):
            v=tuple(sign*(loc if j<2 else t) if j==i else 0. for j in range(4))
            yield v[:2],v[2:]
def probe_table():
    o=io.StringIO();w=csv.writer(o,lineterminator='\n')
    w.writerow('probe s_y_um s_z_um b_y_urad b_z_urad role'.split())
    for i,(s,b) in enumerate(probes()):
        w.writerow([i,*[round(1000*t) for t in s],*[round(1e6*t) for t in b],'CALIBRATION_ONLY'])
    return o.getvalue()
def controls():
    rnd=random.Random(6122304)
    for i in range(128):
        w=rnd.uniform(.27,.35);k=rnd.uniform(7700,7800)
        d,a,s,b=[tuple(rnd.uniform(-z,z) for _ in range(2)) for z in (.01,.0003,.10,.0006)]
        ell,delta,g,bulk=modes(d,a,s,b,w,k)
        q1=direct(mul(.5,d),mul(.5,a),s,b,w,k)
        q2=direct(mul(-.5,d),mul(-.5,a),s,b,w,k)
        gamma=direct(mul(.5,d),mul(.5,a),mul(-.5,d),mul(-.5,a),w,k)
        near(gamma,bulk)
        near(q1/q2,cmath.exp(ell+1j*delta))
        near(abs(q1*q2),g)
    print('PASS | 128 two-dimensional Gaussian experiments, three complex integrals each')
    d=(.0012,-.0007);a=(13e-6,11e-6);err=ref.U_R;align=.00010
    ph=[wrap(pi-.001+modes(d,a,s,b)[1]) for s,b in probes()]
    r=invert(ph,20.,100.,err=err,align=align)
    near(hypot(*diff(r[0],d)),0);near(hypot(*diff(r[1],a)),0)
    for i in range(512):
        shifted=[wrap(p+(err+align)*(1 if i>>j&1 else -1)) for j,p in enumerate(ph)]
        rd,ra,ud,ua=invert(shifted,20.,100.,err=err,align=align)
        need(hypot(*diff(rd,d))<=ud+1e-12 and hypot(*diff(ra,a))<=ua+1e-12,'corners')
    need(hypot(*d)+r[2]<.002 and hypot(*a)+r[3]<25e-6,'synthetic result')
    print('Probe inversion | %.6f + %.6f um | %.6f + %.6f urad | 512 corners'%(1e3*hypot(*d),1e3*r[2],1e6*hypot(*a),1e6*r[3]))
    # A full period in a symmetric displacement probe gives an invisible counterexample.
    alias=4*pi/(K*.10)
    hidden=[wrap(modes(ZERO,(alias,0.),s,b)[1]) for s,b in probes()]
    near(max(map(abs,hidden)),0)
    try:invert(hidden,20.,17000.)
    except ValueError:pass
    else:raise ArithmeticError('alias')
    print('Unresolved large slope | %.6f mrad phase alias without independent coarse data'%(1000*alias))
    for bad in (ph[1:],[float('nan')]+ph[1:],[ph[0],ph[1]+.01]+ph[2:]):
        try:invert(bad,20.,100.,err=err,align=align)
        except ValueError:continue
        raise ArithmeticError('invalid measurement accepted')
    near(K,2*pi/mech.LAM)
    near(W,.278844941036008)
    need(probe_table()==(ROOT/'Proben.csv').read_text(),'probes')
def portcheck():
    rnd=random.Random(492)
    n=18000
    u,ell,h,ep,projected,scalar,total=envelope()
    def state():
        t=rnd.random()*pi/2
        return (cos(t),sin(t)*cmath.exp(2j*pi*rnd.random()))
    def ip(x,y):return sum(a.conjugate()*b for a,b in zip(x,y))
    for i in range(n):
        v=state();a,b=state()
        axes=[(a,b),(-b.conjugate(),a)]
        vals=[]
        for axis in axes:
            mag=rnd.uniform(-ell,ell)
            delta=rnd.uniform(-u-PHI,u+PHI)
            x=cmath.exp((mag+1j*delta)/2)
            p=abs(ip(axis,v))**2
            q=abs(ip(axis,(v[0]*x,v[1]/x)))**2
            need(abs(q-p)<=ep,'port inequality')
            vals.append(q*exp(rnd.uniform(-h,0)))
        need(abs(vals[0]/sum(vals)-abs(ip(axes[0],v))**2)<=projected+scalar,'ratio')
    print('PASS | %d independent two-port combinations checked against the conditional bound'%n)
def plan():
    print('x=440 mm | k %.8f /mm | w %.9f mm'%(K,W))
    print('D[um], A[urad], S[um], B[urad] | phase mrad | total phase mrad | ell | H | normalised pp | scalar pp | total pp')
    for inputs in [(0,0,0,0),(2,25,5,20),(2,25,10,20),(2,25,5,50),(4,50,10,40),(0,50,30,0)]:
        u,l,h,ep,p,t,total=envelope(*inputs)
        print(*inputs,'| %.7f %.7f %.9f %.9f %.7f %.7f %.7f'%(1000*u,1000*(PHI+u),l,h,p*100,t*100,total*100))
    need(envelope()[-1]<.01<envelope(4,50,10,40)[-1],'bracket')
    for name,i in [('output shift um',2),('output tilt urad',3)]:
        lo=0;hi=90
        for _ in range(60):
            vals=[2,25,5,20];vals[i]=(lo+hi)/2
            u,*_,t=envelope(*vals)
            if t<=.01 and u+PHI<=.005:lo=vals[i]
            else:hi=vals[i]
        print('Single-axis design threshold %s %.7f'%(name,lo))
    dr=2*envelope(2,25,.5,2)[0]
    need(dr<ref.CHANGE,'pilot drift')
    print('REF worst change mrad %.7f | rest of 0.2 mrad %.7f'%(1e3*dr,1e3*(ref.CHANGE-dr)))
    # 814 nm closes the geometry over the chosen frequency range.
    f=299.792458/.810
    print('Grid at +/-1.5 THz | wavelength nm %.6f to %.6f'%(299792.458/(f+1.5),299792.458/(f-1.5)))
    need(299792.458/(f-1.5)<814 and (f+1.5)*2*pi/.299792458<KMAX,'band')
    print('PASS | candidate under explicit hypotheses, no acceptance of hardware')
if __name__=='__main__':
    if '--csv' in sys.argv:sys.stdout.write(probe_table())
    else:
        from integration import beam
        controls();counterexample(W);counterexample(beam(515)[0]);portcheck();plan()
        r=beam(515)[1]
        d=(.002,0.)
        phi=[wrap(modes(d,ZERO,s,add(b,mul(-1/r,s)))[1]) for s,b in probes()]
        rec=invert(phi,20.,100.)
        near(rec[1][0],d[0]/r)
        near(rec[0][0],d[0])
        need(abs(phi[1])>.005,'curvature')
        print('M2 curvature | physical probe tilt for 100 um %.6f urad | missing correction produces %.6f urad false differential and %.6f mrad probe error'%(1e5/r,1e6*rec[1][0],1e3*phi[1]))
