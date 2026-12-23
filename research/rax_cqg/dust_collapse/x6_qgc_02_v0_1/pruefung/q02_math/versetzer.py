#!/usr/bin/env python3
"""X6-QGC-02. Exact two-displacer calculation in Q[z]/(z^8+1).
No X6 imports, no external packages, no device or network calls.
"""
from fractions import Fraction as R
from functools import lru_cache
import json,sys

class K:
    """z=exp(i*pi/8), z^8=-1. Polynomial basis 1,z,...,z^7."""
    __slots__=('v',)
    def __init__(self,x):
        self.v=tuple(x) if isinstance(x,(tuple,list)) else (R(x),)+(0,)*7
    def __eq__(self,b):
        return self.v==num(b).v
    def __neg__(self):
        return K(tuple(-x for x in self.v))
    def __add__(self,b):
        return K(tuple(x+y for x,y in zip(self.v,num(b).v)))
    __radd__=__add__
    def __sub__(self,b):
        return self+(-num(b))
    def __rsub__(self,b):
        return num(b)+(-self)
    def __mul__(self,b):
        res=[0]*8
        for j,x in enumerate(self.v):
            if x:
                for k,y in enumerate(num(b).v):
                    if y:
                        res[(j+k)%8]+=x*y if j+k<8 else -x*y
        return K(res)
    __rmul__=__mul__
    def bar(self):
        return K((self.v[0],)+tuple(-x for x in self.v[:0:-1]))
    def sq(self):
        return self*self.bar()
    def text(self):
        a,b=self.v[0],self.v[2]
        assert self==a+b*(z(2)+z(-2))
        if not b:return str(a)
        return (str(a)+('+' if b>0 else '') if a else '')+str(b)+'*sqrt(2)'
def num(x):
    return x if isinstance(x,K) else K(x)
@lru_cache(None)
def z(n):
    v=[0]*8
    v[n%8]=R(1 if n%16<8 else -1)
    return K(v)
r=R(1,2)
i=z(4)
def cos(k):return r*(z(k)+z(-k))
def sin(k):return -i*r*(z(k)-z(-k))
def mat(a,b,c,d):return tuple(map(num,(a,b,c,d)))
def diag(a,b):return mat(a,0,0,b)
def adj(A):
    a,b,c,d=A
    return mat(a.bar(),c.bar(),b.bar(),d.bar())
def sc(x,A):return tuple(num(x)*v for v in A)
def add(*args):return tuple(map(sum,zip(*args)))
def prod(A,*args):
    for B in args:
        a,b,c,d=A
        e,f,g,h=B
        A=mat(a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h)
    return A
def state(A,rho):return prod(A,rho,adj(A))
def observable(A,E):return prod(adj(A),E,A)
def tr(A):return A[0]+A[3]
def mean(A,rho):return tr(prod(A,rho))
def conjugate(A):return tuple(x.bar() for x in A)
I=diag(1,1)
Z=diag(1,-1)
X=mat(0,1,1,0)
Y=mat(0,-i,i,0)
H=diag(1,0)
V=diag(0,1)
O=diag(0,0)
mixed=sc(r,I)
def eigen(A,s=1):return sc(r,add(I,sc(s,A)))
def average(A,B):return sc(r,add(A,B))
def coherence(rho,g): # multiply rho_10 by g
    a,b,c,d=rho
    return mat(a,b*num(g).bar(),c*g,d)
def D(k):return diag(1,z(2*k)) # phase in 45 degree units
@lru_cache(None)
def W(h): # fast axis h*11.25 deg
    return mat(cos(h),sin(h),sin(h),-cos(h))
@lru_cache(None)
def plate(h,delay): # delay in 22.5 degree units
    f=z(delay)
    return add(sc(r*(1+f),I),sc(r*(1-f),W(h)))
def Q(h):return plate(h,4)
Had=sc(cos(2),mat(1,1,1,-1))
A={'Z':prod(W(0),Q(0)), 'X':prod(W(-2),Q(-4)), 'Y':prod(W(0),Q(-4))}
axis={'Z':Z,'X':X,'Y':Y}
assert Had==W(2) and W(4)==X and Q(-4)==sc(i,prod(X,Q(4)))
assert prod(Q(-4),Q(4))==sc(i,I)

def shift(lanes,direction=1,phase_h=1,phase_v=1):
    """Controlled translation of horizontal polarization. Lane indices in d."""
    dest={}
    for n,T in lanes.items():
        for offset,L,g in ((direction,H,phase_h),(0,V,phase_v)):
            dest[n+offset]=add(dest.get(n+offset,O),sc(g,prod(L,T)))
    return dest
def plate_between(first,T0,T1):
    # T0 acts on lane 0 (initial V), T1 on lane 1 (initial H).
    return {0:prod(T0,first[0]),1:prod(T1,first[1])}
def code(T0,T1=None,second=1,phases=(1,1,1,1)):
    h1,v1,h2,v2=phases
    lanes=shift({0:I},1,h1,v1)
    return shift(plate_between(lanes,T0,T0 if T1 is None else T1),second,h2,v2)
def norm_check(lanes):
    assert add(*(prod(adj(t),t) for t in lanes.values()))==I
def physical_read(rho):
    return {name:mean(Z,state(U,rho)) for name,U in A.items()}
def run():
    # Validate the readout on every input, including unknown relative phases.
    for name,T in A.items():
        assert observable(T,Z)==observable(Z,axis[name])
    plus=state(W(2),H)
    minus=state(W(-2),H)
    assert plus==eigen(X) and minus==eigen(X,-1)
    assert state(W(0),H)==H and state(W(4),H)==V
    assert average(plus,minus)==mixed
    # Equal preparation settings remove the X and Z components but not Y.
    for P in [I,X,Y,Z]:
        assert average(state(W(2),P),state(W(-2),P))==average(state(X,P),state(Z,P))
    assert average(state(W(2),eigen(Y)),state(W(-2),eigen(Y)))==eigen(Y,-1)
    wt=add(sc(R(3,5),plus),sc(R(2,5),minus))
    assert mean(X,wt)==R(1,5)
    # The reduced spatial density is diagonal, but the joint code remains pure.
    enc=shift({0:I})
    assert enc[0]==V and enc[1]==H
    for rho in [H,V,plus,minus,eigen(Y),mixed]:
        assert tr(prod(enc[1],rho,adj(enc[0])))==0
        assert prod(enc[1],rho,adj(enc[0]))[1]==rho[1]
    assert prod(enc[1],plus,adj(enc[0]))[1]==r
    # Non-ideal plate: common Jones matrix on both locations with full output.
    rows=[]
    errors=0
    for k in range(8): # phi=k*45 degrees
        h=4+k
        M=prod(Q(-4),W(h),Q(4))
        M4=prod(W(4),Q(4),W(h),Q(4))
        assert M==sc(i,M4)==sc(i*z(-k),prod(X,D(k)))
        assert prod(Q(-4),W(h-8),Q(4))==sc(-1,M)
        lanes=code(M)
        norm_check(lanes)
        assert lanes=={0:O,1:M,2:O}
        # Both BD omitted: identical T on a single axis, so the terminal
        # probabilities do not certify spatial separation. Independently
        # retaining only one lane after BD1 breaks that equivalence.
        for keep,sign in [(1,1),(0,-1)]:
            selected={n:(T if n==keep else O) for n,T in enc.items()}
            mid=shift(plate_between(selected,M,M))[1]
            y=state(prod(W(2),mid),plus)
            assert tr(y)==r
            assert physical_read(sc(2,y))=={'X':sign,'Y':0,'Z':0}
        # Omitting both the swap and the Q sign change eliminates the middle port.
        unswapped=code(prod(Q(4),W(h),Q(4)))
        assert unswapped[1]==O
        # Common motor offset +11.25 degrees -> +45 degrees, no extra loss.
        offset=code(prod(Q(-4),W(h+1),Q(4)))
        assert offset[1]==sc(i*z(-k-1),prod(X,D(k+1)))
        assert offset[0]==offset[2]==O
        # Common retardance error in the middle plate: only equal loss after
        # centre-postselection. All 16 delays, including complete failure.
        for delay in range(16):
            imperfect=prod(Q(-4),plate(h,delay),Q(4))
            amp=r*(1-z(delay))
            assert imperfect==add(sc(i*r*(1+z(delay)),I),sc(amp,M))
            ports=code(imperfect)
            assert ports[1]==sc(amp,M)
            assert ports[0]==sc(i*r*(1+z(delay)),V)
            assert ports[2]==sc(i*r*(1+z(delay)),H)
            assert tr(state(ports[1],plus))==r*(1-cos(delay))
        # Ideal geometrically reversed translator, without residual delay.
        inverse=code(D(k),second=-1)
        assert inverse=={-1:O,0:D(k),1:O}
        # Same optical H/V phase pair for both crystals cancels up to global phase.
        same=code(M,phases=(z(3),z(-1),z(3),z(-1)))
        assert same[1]==sc(z(2),M)
        unequal=code(M,phases=(z(3),z(-1),z(2),z(1)))
        assert unequal[1]==sc(z(4),prod(M,diag(1,z(-3))))
        # Physical MTP output frame Z.
        G=prod(W(2),lanes[1])
        U=prod(Had,D(k))
        assert G==sc(i*z(-k),prod(Z,U))
        assert prod(W(6),M,Z)==sc(i*z(-k),U)
        assert prod(W(2),inverse[0])==U
        for name,T in A.items():
            assert observable(prod(T,G),Z)==observable(U,axis[name])
        rho=state(G,plus)
        measured=physical_read(rho)
        assert measured=={'Z':cos(2*k),'X':0,'Y':-sin(2*k)}
        assert state(G,mixed)==mixed
        assert average(rho,state(G,minus))==mixed
        assert physical_read(state(G,H))=={'X':1,'Y':0,'Z':0}
        assert physical_read(state(G,V))=={'X':-1,'Y':0,'Z':0}
        # The phase scan of plus and its mixture is compatible with a
        # measure-and-prepare device: dephase in the X basis before G.
        x_measure=lambda P:average(P,state(X,P))
        assert state(G,x_measure(plus))==rho
        assert state(G,x_measure(minus))==state(G,minus)
        assert state(G,x_measure(mixed))==mixed
        assert state(G,x_measure(H))==mixed
        wrong=prod(W(2),Q(-4),W(4-k),Q(4))
        assert physical_read(state(wrong,plus))=={'X':0,'Y':sin(2*k),'Z':cos(2*k)}
        # Dephasing on the labelled paths before the Hadamard and after it.
        before=state(G,coherence(plus,0))
        after=coherence(rho,0)
        hidden=coherence(rho,i)
        assert before==mixed
        assert physical_read(after)=={'X':0,'Y':0,'Z':cos(2*k)}
        assert physical_read(hidden)=={'X':sin(2*k),'Y':0,'Z':cos(2*k)}
        assert physical_read(coherence(rho,R(3,5)))=={'X':0,'Y':-R(3,5)*sin(2*k),'Z':cos(2*k)}
        # Fixed marker overlap gamma=<env_H|env_V> and differential path loss.
        for gamma in [0,R(3,5),i,1]:
            aux=state(G,coherence(plus,gamma))
            b=gamma*z(2*k)
            assert physical_read(aux)=={'X':0,'Y':i*r*(b-b.bar()),'Z':r*(b+b.bar())}
        unequal_loss=state(prod(G,diag(1,r)),plus)
        assert tr(unequal_loss)==R(5,8)
        assert physical_read(sc(R(8,5),unequal_loss))=={
                  'X':R(3,5),'Y':-R(4,5)*sin(2*k),'Z':R(4,5)*cos(2*k)}
        # Conjugating the entire optical train cannot be detected by real ports.
        for T in A.values():
            J=prod(T,G)
            assert state(J,plus)[0]==state(conjugate(J),plus)[0]
        # Common unitary errors. Correct locations, equal transition powers.
        for T in [prod(plate(4,6),D(k)),prod(plate(3,8),D(k)),
                  prod(Q(-4),plate(h,6),Q(4)),prod(Q(-3),W(h),Q(4)),
                  prod(plate(-4,3),W(h),plate(4,5)),prod(W(4),Q(4),W(h),Q(3))]:
            l=code(T)
            norm_check(l)
            a,b,c,d=T
            assert l=={0:diag(0,d),1:mat(0,b,c,0),2:diag(a,0)}
            assert b.sq()==c.sq() and a.sq()==d.sq()==1-b.sq()
            for P in [H,V,plus,eigen(Y)]:
                assert tr(state(l[1],P))==b.sq()
                assert tr(state(l[0],P))==d.sq()*P[3]
                assert tr(state(l[2],P))==a.sq()*P[0]
            errors+=1
        # Common imperfect swap. 3*pi/4 delay leaves perfect conditional contrast.
        bad=code(prod(plate(4,6),D(k)))
        q=cos(1)*cos(1)
        assert tr(state(bad[1],plus))==q
        assert state(prod(W(2),bad[1]),plus)==sc(q,rho)
        broad=add(*(state(prod(W(2),v),plus) for v in bad.values()))
        assert broad==add(sc(q,rho),sc(1-q,mixed))
        # Incorrect swap in just one lane. H branch now has lost 1/2 power.
        diff=code(prod(X,D(k)),prod(plate(4,4),D(k)))
        norm_check(diff)
        assert tr(state(diff[2],plus))==R(1,4)
        assert tr(state(diff[1],plus))==R(3,4)
        assert tr(state(diff[0],plus))==0
        assert mean(X,sc(R(4,3),state(prod(W(2),diff[1]),plus)))==R(1,3)
        if k<=4:
            rows.append({'phi_deg':45*k,'W_index_11_25deg':h,
                         'p0_Z':rho[0].text(),
                         'p0_Y':(r*(1+measured['Y'])).text(),
                         'p0_X':'1/2','Y':measured['Y'].text()})
    return {'status':'PASS','evidence':'EXACT_IDEAL_MODEL','hardware':'NOT_RUN',
            'phases_checked':8,'nonideal_transforms_checked':errors,'retardance_cases':128,'rows':rows}
if __name__=='__main__':
    if not __debug__:raise SystemExit('Do not disable assertions')
    res=run()
    if '--json' in sys.argv:print(json.dumps(res,indent=2))
    else:
        print('PASS | Acht Phasen, beide Eingabespalten, drei Analysebasen, alle drei Orte.')
        print('PASS | Drei- und Vierplattenfolge, Ausgangsrahmen Z, inverse Alternative.')
        print('PASS | 48 gestörte Folgen und 128 Retardanzfälle, Seitenlicht und Mischfehler.')
        print('phi | p0(Z) | p0(Y) | p0(X) | <Y>')
        for j in res['rows']:print(*(j[x] for x in ['phi_deg','p0_Z','p0_Y','p0_X','Y']),sep=' | ')
        print('Exaktes Einphotonenmodell. Hardware NOT_RUN. P3 HOLD.')
