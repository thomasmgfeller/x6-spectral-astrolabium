# SPDX-License-Identifier: Apache-2.0
"""Zusatzgleichungen in physischen Koordinaten, orthogonale erste Variationen.
Hyperdualzahl (Wert, Zeit, Variation, gemischt) über den rationalen Zahlen.
"""
from fractions import Fraction as Q
from itertools import product
from rechnung import g, primitive, M, A, enc

class Jet:
    def __init__(self,a,b=0,c=0,d=0):
        self.v,self.t,self.p,self.tp=map(Q,(a,b,c,d))
    def __add__(self,k):
        k=j(k)
        return Jet(self.v+k.v,self.t+k.t,self.p+k.p,self.tp+k.tp)
    __radd__=__add__
    def __neg__(self):
        return Jet(-self.v,-self.t,-self.p,-self.tp)
    def __sub__(self,k):
        return self+(-j(k))
    def __rsub__(self,k):
        return j(k)+(-self)
    def __mul__(self,k):
        k=j(k)
        return Jet(self.v*k.v, self.v*k.t+self.t*k.v, self.p*k.v+self.v*k.p,
                   self.v*k.tp+self.tp*k.v+self.t*k.p+self.p*k.t)
    __rmul__=__mul__
    def __pow__(self,k):
        a=self.v
        if k==0:return Jet(1)
        if k==1:return self
        return Jet(a**k,k*a**(k-1)*self.t,k*a**(k-1)*self.p,
                   k*a**(k-1)*self.tp+k*(k-1)*a**(k-2)*self.t*self.p)
    def __truediv__(self,k):
        return self*j(k)**(-1)

def j(x):
    return x if isinstance(x,Jet) else Jet(x)

def shape(x):
    if x.v<0:return Jet(0),Jet(0)
    if x.v>1:return Jet(1),Jet(0)
    return x**4*(35+x*(-84+x*(70-20*x))),140*x**3*(1-x)**3

def extra(q,v):
    s,c,x,b=q
    vs,vc,vx,vb=v
    G,Gp=shape(s)
    H,Hp=shape(s-2)
    a=(1-H)**2
    det=a*(1-H)+H**2
    y=((1-H)*(x-H*c)+H*b)/det
    d=(a*b-H*(x-H*c))/det
    rx=vx-H*vc-Hp*vs*(c-2*(1-H)*y-d)
    rb=vb-Hp*vs*(y-d)
    vy=((1-H)*rx+H*rb)/det
    vd=(a*rb-H*rx)/det
    nu=vy-(1-G)*vc-Gp*vs*c
    wall=Jet(0) if abs(y.v)<=1 else 2*(y-(1 if y.v>0 else -1))**4
    return M/2*(nu**2+vd**2)-2*d**2-wall

def path(s,c1,P):
    # Path jets: t and p both differentiate in time, tp is the acceleration.
    T=Jet(s,1,1)
    G,_=shape(T)
    H,_=shape(T-2)
    L,_=shape(T-3)
    c=G*c1*(1-H)+L*Q(-3,8)
    f=0
    if s<1:
        y=c
    elif s<=2:
        v=T-1
        y=c1+16*P*(7*v**5-14*v**6+10*v**7-Q(5,2)*v**8)
        f=P*g(s-1,1)
        assert y.v==c1+16*P*primitive(s-1)
    else:
        y=c1+16*P*(T-Q(3,2))
    assert abs(y.v)<1
    # Physical output, no assumed virtual variation of any dependent variable.
    x=H*c+(1-H)**2*y
    b=H*y
    return [T,c,x,b],f

def test(q,f):
    for direction in range(4):
        def vary(speed):
            a=[Jet(u.v,u.t,int(k==direction and not speed)) for k,u in enumerate(q)]
            v=[Jet(u.t,u.tp,int(k==direction and speed)) for k,u in enumerate(q)]
            return extra(a,v)
        lhs=vary(True).tp-vary(False).p
        assert lhs==(f if direction==2 else 0),(direction,lhs,f)

def momenta():
    """Einheitsimpulse auf c und x in den äusseren Koordinaten s,c,x,b.
    Die Massenmatrix kommt aus Polarisation der Lagrangefunktion.
    Zwei rechte Seiten werden gemeinsam durch Eliminieren gelöst.
    """
    units=[[Q(i==k) for i in range(4)] for k in range(4)]
    interior=0
    for step in range(49):
        s=1+Q(step,24)
        q=[Jet(u.v) for u in path(s,A,Q(0))[0]]
        def energy(v):
            return extra(q,[Jet(x) for x in v]).v+2*v[0]**2+M*v[1]**2/2
        ground=energy([Q(0)]*4)
        diagonal=list(map(energy,units))
        matrix=[]
        for i,u in enumerate(units):
            row=[energy([x+y for x,y in zip(u,v)])-diagonal[i]-diagonal[k]+ground
                 for k,v in enumerate(units)]
            matrix.append(row+[u[1],u[2]])
        for i in range(4):
            pivot=matrix[i][i]
            assert pivot>0
            matrix[i]=[x/pivot for x in matrix[i]]
            for k in range(4):
                if k!=i:
                    multiple=matrix[k][i]
                    matrix[k]=[x-multiple*y for x,y in zip(matrix[k],matrix[i])]
        dv_c,dv_x=matrix[1][4:]
        H=g(s-2)
        chi=H+g(s-2,2)/256
        assert dv_c==16 and dv_x==16*H
        for eta in [Q(1,64),Q(1,32)]:
            K=8*eta*(1-chi)*dv_x
            assert K==128*eta*H*(1-chi)
            if 2<s<3:
                assert K>0
            else:
                assert K==0
            if s==Q(5,2):
                assert K==32*eta
        interior+=int(2<s<3)
    assert interior==23
    return dict(Massenmatrizen=49,Einheitsimpulse=98,Positive_Innenstellen=interior)

def run():
    cases=0
    for s,c1,P in product((Q(k,4) for k in range(17)), (A,-A), (Q(-1,128),Q(1,128))):
        q,f=path(s,c1,P)
        test(q,f)
        cases+=1
    # Test a wall rebound after transfer. x=c, b=y, d=0, y''=-128*(y-sign(y))^3.
    for y in (Q(3,2),Q(-3,2),Q(2),Q(-2)):
        acc=-128*(y-(1 if y>0 else -1))**3
        test([Jet(5,1),Jet(A),Jet(A),Jet(y,0,0,acc)],0)
        cases+=1
    # Negative control: leaving out the forcing term must fail.
    q,f=path(Q(3,2),A,Q(1,128))
    try:test(q,0)
    except AssertionError:pass
    else:raise AssertionError('forcing control')
    return enc(dict(Bahnstellen=cases-4,Wandproben=4,Variationen=4*cases,
                    Impulspruefung=momenta(),Koordinaten=['s','c','x','b'],Kraft_ausgelassen='erkannt'))
