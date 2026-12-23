"""X6-QGC-01. Ideal single-photon Jones/isometry model, no acquisition interface."""
from pathlib import Path
import cmath, csv, math, itertools, io, json, sys
from fractions import Fraction
pi=math.pi
root=Path(__file__).resolve().parent
def check(cond, msg):
    if not cond: raise ArithmeticError(msg)
def mul(*matrices):
    a=matrices[0]
    for b in matrices[1:]:
        a=tuple(tuple(sum(a[i][k]*b[k][j] for k in range(2)) for j in range(2)) for i in range(2))
    return a
def act(A,x):
    return tuple(sum(y*z for y,z in zip(r,x)) for r in A)
def sc(s,x): return tuple(s*y for y in x)
def dag(a): return tuple(tuple(z.conjugate() for z in row) for row in zip(*a))
def close(a,b): check(abs(a-b)<3.e-13,(a,b))
def equal(A,B):
    for x,y in zip(sum(A,()),sum(B,())): close(x,y)
def D(t): return ((1,0),(0,cmath.exp(1j*t)))
def plate(t,d):
    c,s=math.cos(math.radians(t)),math.sin(math.radians(t))
    R=((c,-s),(s,c))
    return mul(R,D(d),dag(R))
def arm(q,h,dq=0,dh=0):return mul(plate(h,pi+dh),plate(q,pi/2+dq))
def cond(M,port=1):
    a,b=M[port]
    close((abs(a)**2+abs(b)**2)/2,0.5)
    return (b,-a)
def bloch(s):
    a,b=s
    close(abs(a)**2+abs(b)**2,1)
    c=a.conjugate()*b
    return (2*c.real,2*c.imag,abs(a)**2-abs(b)**2)
def state(a,b):
    for u,v in zip(bloch(a),bloch(b)): close(u,v)
def z(s):return bloch(s)[2]
N=1/math.sqrt(2)
C=((N,1j*N),(1j*N,N))
H=((N,N),(N,-N))
F=D(pi/2)
I=((1,0),(0,1))
X=((0,1),(1,0))
Y=((0,-1j),(1j,0))
Z=((1,0),(0,-1))
axes=dict(X=X,Y=Y,Z=Z)
analysis=dict(Z=I,Y=mul(C,D(pi/2)),X=mul(C,D(pi)))
zero=(1,0)
plus=(N,N)
def measure(s,axis):
    return (1+z(act(analysis[axis],s)))/2
def prepare(hb=0,port=1):
    return act(arm(0,0),cond(arm(45,hb),port))
def run():
    ref=json.loads((root/'original/P0.json').read_text())
    check(ref['basis']==['path0','path1'] and ref['hardware']=='NOT_READY' and ref['analyzer']=='H diag(1, exp(i*phi))','contract')
    equal(C,mul(F,H,F))
    equal(arm(0,0),dag(F))
    for s in [0,1]:
        state(prepare(45*s),sc(1,(N,(-1)**s*N)))
        state(prepare(45*s,0),prepare(45*(1-s)))
    state(act(arm(0,0),cond(arm(0,0))),zero)
    state(act(mul(dag(F),C),zero),plus)
    for axis,a in analysis.items():
        T=mul(a,F)
        equal(mul(dag(T),Z,T),axes[axis])
    # Nontrivial static phase, all columns of the unitary, both auxiliary probes.
    for k in range(361):
        t=math.radians(k)
        U=mul(H,D(t))
        for chi in (-2.731,0,1.279):
            V=mul(C,D(t-chi-pi/2),D(chi))
            equal(V,mul(F,U))
            equal(mul(dag(V),V),I)
            # A single input fibre, a separate preparation splitter and equal ± phase randomisation.
            for s in [0,1]:
                v=act(mul(C,D(t-chi-pi),D(chi),D(pi*s),C),zero)
                state(v,act(V,prepare(45*s)))
                for j,axis in enumerate('XYZ'):
                    close(measure(v,axis),.5+.5*(-1)**s*(0,-math.sin(t),math.cos(t))[j])
        # A deliberately false implementation. Only B is varied with phi, QA stays fixed.
        for h,name,target in [(0,'Z',math.cos(t)),(-22.5,'Y',-math.sin(t))]:
            for s in [0,1]:
                b=cond(arm(45,k/4+s*45))
                close(z(act(arm(45,h),b)),(-1)**s*target)
        # Output dephasing and a coherent +90 degree phase exhibit identical Y,Z.
        out=act(U,plus)
        shifted=bloch(act(F,out))
        for actual,target in zip(shifted,(math.sin(t),0,math.cos(t))): close(actual,target)
        close((z(out)+z(act(Z,out)))/2,shifted[2])
    # Each mixed entry requires two equally weighted subensembles at the same herald port.
    tests=[(e,axis,k) for e in ('plus','mix') for axis in 'Z' for k in range(0,181,45)]
    tests += [('plus','Y',90),('mix','Y',90),('plus','Y',270),('plus','X',90),('plus','X',270)]
    b=io.StringIO()
    w=csv.writer(b,lineterminator='\n')
    w.writerow(['setting_id','input','logical_axis','phi_deg','p0_ideal','p1_ideal','second_C_delta_deg','B_port','status'])
    for j,(e,axis,k) in enumerate(tests):
        T=mul(C,D(math.radians(k)-pi/2))
        p,q=[measure(act(T,prepare(45*s)),axis) for s in (0,1)]
        close(p+q,1)
        close((p+measure(act(T,prepare(0,0)),axis))/2,.5)
        pp=p if e=='plus' else (p+q)/2
        if j<10:
            row=ref['trial_set'][j%5]
            close(180*Fraction(row['phi_pi']),k)
            close(pp,row['p0_ideal' if j<5 else 'p0_mixed'])
            if j<5:close(1-pp,row['p1_ideal'])
        else:close(pp,[0,.5,1,.5,.5][j-10])
        p0=min(1.,max(0.,pp))
        w.writerow([j,e,axis,k,format(abs(p0),'.12f'),format(1-p0,'.12f'),dict(X=180,Y=90,Z='bypass')[axis],'B-','DESIGN_ONLY'])
    return b.getvalue()
def sensitivity():
    # Corners of a sensitivity study. Neither a Monte Carlo sample nor a rigorous upper bound.
    counts=[]
    for d in (0,2*pi/100):
        differences=[]
        for da,db,dc,dd,ha,hb in itertools.product((-1,1),repeat=6):
            v=cond(arm(45,hb*.1,db*d,dd*d))
            for k in range(0,181,45):
                for angle,nominal in [(0,math.cos(math.radians(k))),(22.5,-math.sin(math.radians(k)))]:
                    r=act(arm(45-k/2,angle+ha*.1,da*d,dc*d),v)
                    differences.append(abs(z(r)-nominal)/2)
        counts.append(max(differences))
    return counts
if __name__=='__main__':
    table=run()
    if '--csv' in sys.argv: print(table,end='')
    else:
        check((root/'Stellungen.csv').read_text()==table,'Stellungen.csv')
        print('PASS | 361 Phasen, 3 Restphasen, 2 Pfadvarianten, beide B-Ports, X/Y/Z, 15 Stellungen.')
        print('PASS | Feste QA und variable B-Präparation imitiert Z/Y. Ausgangsphase gegen Dephasierung.')
        print('Szenario | grösstes abgetastetes |Δp| in Prozentpunkten, HWP-Winkel allein / mit Retardanz: %.6f / %.6f' % tuple(100*x for x in sensitivity()))
