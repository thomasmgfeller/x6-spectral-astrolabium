"""Unabhängiger Test aus direkten Wirkungswerten und 4x4-Dichtematrizen."""
from math import sin, cos, sqrt
import csv, json
from fractions import Fraction
from pathlib import Path
import numpy as np
ROOT=Path(__file__).resolve().parent
A=np.array([[1,1],[1,-1],[-1,1],[-1,-1]],float)
ab=A[:,0]*A[:,1]
h=.125
D=3.75*(3/722)**.25
X=np.array([[0,1],[1,0]],complex)
Y=np.array([[0,-1j],[1j,0]],complex)
Z=np.diag([1.,-1.])
I=np.eye(2)
XX,YZ,ZY=[np.kron(u,v) for u,v in ((X,X),(Y,Z),(Z,Y))]
W=XX+YZ+ZY
g=np.array([15/1216,-49/1216,15/9728,-17/4864])
g_local=np.full(4,15/4864)
# Numerische Indizes stehen hier ausschliesslich für Positionen in der Kette.
y0=np.array([-5,-4,-3,-1.75]+[(-97+30*i)/64 for i in range(8)]+[2,3,4,5])
def raw(z,p,sig):
    x=np.full(16,.125)
    x[8:12]+=sig*np.array([8,9,9,-26])/32768
    y=y0.copy()
    y[8:12]+=z
    v=-sum(x)/2
    for d,c in enumerate([1,-9,16,-8],1):
        gap=y[d:]-y[:-d]
        for i,q in zip((4,6),p):
            if i+d>=8: gap[i]-=q
        v-=c*(x[d:]@(gap*gap))/38
    return v

def phase(mode,k,sig,p):
    r=g_local if mode=='F' else g
    def f(z):
        return raw(z,p,sig)+k*(z@z)/2-r@z
    z=np.zeros(4)
    if mode=='S':
        # Exakt für Quadrate bis auf Maschinenrundung.
        E=np.eye(4)
        b=np.array([(f(i)-f(-i))/2 for i in E])
        H=np.array([[(f(i+j)-f(i-j)-f(-i+j)+f(-i-j))/4 for j in E] for i in E])
        assert np.linalg.eigvalsh(H).min()>0
        z=np.linalg.solve(H,-b)
        assert np.max(abs(H@z+b))<1e-12
    elif mode in ('F','C'):
        x=.125+sig*np.array([8,9,9,-26])/32768
        y=y0.copy()
        y[[4,6]]+=p
        for l,j in enumerate(range(8,12)):
            force=sum(c*(y0[j]-y[j-d]) for d,c in enumerate([1,-9,16,-8],1))
            z[l]=(x[l]*force/19+15/4864)/k
            y[j]+=z[l]
    else: assert mode=="rigid"
    y=y0.copy();y[[4,6]]+=p;y[8:12]+=z
    assert np.all(np.diff(y)>0)
    return D*f(z)

def density(psi): return np.outer(psi,psi.conj())
def obs(rho,O): return np.trace(rho@O).real
def marg(rho,axis):
    return np.trace(rho.reshape(2,2,2,2),axis1=1-axis,axis2=3-axis)
def assertclose(a,b,atol=3e-12):
    np.testing.assert_allclose(a,b,rtol=0,atol=atol)
def partial_T(rho):
    return rho.reshape(2,2,2,2).transpose(0,3,2,1).reshape(4,4)

def qubits(phi):
    alpha,beta=A.T@phi/4
    gamma=ab@phi/4
    assertclose(phi,phi.mean()+A@[alpha,beta]+gamma*ab)
    raw_state=density(np.exp(1j*phi)/2)
    for ix,x in enumerate([alpha,beta]):
        assertclose(marg(raw_state,ix)[0,1],np.exp(2j*x)*cos(2*gamma)/2)
    psi=np.exp(1j*(phi-A@[alpha,beta]))/2
    ss=abs(sin(2*gamma))
    assert gamma<1e-13
    crit=sqrt(1+ss**2)-ss
    # Separierbare Mischung mit denselben lokalen Zuständen und demselben XX.
    ref=cos(gamma)**2*density(np.ones(4)/2)+sin(gamma)**2*density(ab/2)
    # Der reine HV/VH-Unterraum liegt vollständig in einem ZZ-Eigenraum.
    block=np.diag(np.exp(1j*ab*gamma))[1:3,1:3]
    assertclose(block,np.exp(-1j*gamma)*np.eye(2))
    for V in (1.,.9999,.999,.95,crit,0.):
        decoh=np.array([[1.,V],[V,1.]])
        mask=np.kron(decoh,decoh)
        rho=density(psi)*mask
        mix=ref*mask
        assertclose(np.trace(rho),1.)
        assert np.linalg.eigvalsh(rho).min()>-1e-12
        assert np.linalg.eigvalsh(partial_T(mix)).min()>-1e-12
        for j in range(2): assertclose(marg(rho,j),marg(mix,j))
        assertclose([obs(rho,o) for o in [XX,YZ,ZY]],[V*V,V*ss,V*ss])
        assertclose(obs(mix,W),V*V)
        val=V*V+2*V*ss
        assertclose(obs(rho,W),val)
        # Bei W <= 1 kann der kleinere Eigenwert aus dem anderen Block kommen.
        ev=[(1-V*V+sg*2*V*ss)/4 for sg in [-1,1]]
        ev+=[(1+V*V+sg*2*V*cos(2*gamma))/4 for sg in [-1,1]]
        assertclose(np.linalg.eigvalsh(partial_T(rho)),sorted(ev))
        if V==crit: assertclose(val,1)
    return raw_state,gamma,crit

def compute(mode,k):
    states={}
    E={}
    for sig,label in [(1,'plus'),(-1,'minus')]:
        phi=np.array([phase(mode,k,sig,h*arm) for arm in A])
        rho,gm,critical=qubits(phi)
        states[sig]=(phi,rho)
        E['gamma_'+label]=gm
        E['W_'+label]=1+2*abs(sin(2*gm))
        E['Vcrit_'+label]=critical
    delta=A.T@(states[1][0]-states[-1][0])/2
    if mode=='rigid':
        assertclose(delta,[-15*D/155648,0.])
        delta[1]=0.
    row=dict(mode=mode,k=k,phase4=delta[0],phase6=delta[1],R=delta[1]/delta[0])
    for j,label in enumerate(['4','6']):
        diff=marg(states[1][1],j)-marg(states[-1][1],j)
        row['P'+label]=.5+np.abs(np.linalg.eigvalsh(diff)).sum()/4
    if mode=='rigid':
        for label in ('plus','minus'):
            assertclose(E['gamma_'+label],0.)
            E['gamma_'+label]=0.
            E['W_'+label]=E['Vcrit_'+label]=1.
        row['R']=0.
        row['P6']=.5
    return {**row,**E}

def evaluate(c,k):
    def peval(arr):
        val=0.
        for a in arr[::-1]: val=val*(k-.25)+float(Fraction(a))
        return val
    return peval(c['num'])/peval(c['den'])
def run(certificate):
    rows=[compute('rigid',1)] # k is ignored in this row
    rows[0]['k']='inf'
    maxerr=0.
    for m in ('S','F','C'):
        for k in (.25,.3572594266,.5,1.,2.,4.,10.,100.):
            vals=compute(m,k)
            fn=certificate["models"][m]
            pred=[scale*evaluate(fn[key],k) for key,scale in
                    zip(['u4','u6','Gplus','Gminus'],[2*h*D,2*h*D,h*h*D,h*h*D])]
            err=max(abs(a-b) for a,b in zip(pred,[vals[k2] for k2 in
                    ['phase4','phase6','gamma_plus','gamma_minus']]))
            assert err<1e-12 and abs(vals['R']-evaluate(fn['R'],k))<1e-9
            maxerr=max(maxerr,err)
            rows.append(vals)
    print('25 cases, 50 states, 300 dephasing tests, max absolute phase error',maxerr)
    return rows
if __name__=='__main__':
    rows=run(json.loads((ROOT/'zertifikat.json').read_text()))
    for r in rows:
        if r['k']==1 or r['mode']=='rigid': print(r)
