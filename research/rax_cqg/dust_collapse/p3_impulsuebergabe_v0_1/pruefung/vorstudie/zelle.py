# SPDX-License-Identifier: Apache-2.0
"""Lokale Felder, Bewegungskopplung und nach aussen gerundete Einschliessungen."""
from intervall import I,B,num,ONE,ZERO,span,pt
from speicher import total,energy,sq,dot,add,mul,pack,bit,read,maximum
from nachfolger import S,G

def join(a,b):return I(a.a,b.b)
def sym(n):return I(-num(n).b,num(n).b)
class Lip:
    """Intervall und Lipschitz-Konstante bezüglich der Maximumsnorm auf (p,b,mu)."""
    def __init__(self,x,l=B):self.x=x;self.l=l
    @staticmethod
    def lift(y):
        if isinstance(y,Lip):return y
        return Lip(num(y),0)
    def __add__(self,y):
        y=self.lift(y);return Lip(self.x+y.x,self.l+y.l)
    __radd__=__add__
    def __neg__(self):return Lip(-self.x,self.l)
    def __sub__(self,y):return self+-y
    def __rsub__(self,y):return -self+y
    def __mul__(self,y):
        y=self.lift(y)
        return Lip(self.x*y.x,-(-(self.x.norm()*y.l+self.l*y.x.norm())//B))
    __rmul__=__mul__
    def __truediv__(self,y):return self*(ONE/y)

class Zelle:
    def __init__(self,t,u,k,H,P,co):
        self.labels=list(co)
        self.i=self.labels.index(10)
        self.r=[t[10]-t[i]if i!=10 else ZERO for i in self.labels]
        self.k,self.H,self.u,self.P=k,H,u,P
        self.c=[num(co[i])+(G if i==10 else ZERO)for i in self.labels]
        self.a=total(self.c)
        self.A=total(c*r for c,r in zip(self.c,self.r))
        self.D=total(c*sq(r)for c,r in zip(self.c,self.r))
        self.Pt=[P.get('t'+str(i),ZERO)-P['t*']for i in self.labels]
        self.Pu=P['u10']-P['u*']
        self.gegen=P['u*']
        self.time=t[10]
    def geo(self,x):
        p,b,mu=x
        U=self.u+mu/self.H;d=1+U-p/self.k;v=U-b/self.k;w=S*(1+v)
        P1=self.A+self.a*d;P2=self.D+d*(2*self.A+self.a*d)
        return d,v,U,w,P1,P2
    def bild(self,x,s,h,faktor):
        # Stationarität in d, v und U. Hauptdiagonalanteile von p und mu links.
        p,b,mu=x;k=self.k;H=self.H;L=faktor*H
        d,v,U,w,P1,P2=self.geo(x)
        ell=[-c*w*(d+r)for c,r in zip(self.c,self.r)]
        A=[s*y+s*s*(l+(p if i==self.i else 0)+p-w*P1)+h*l/(2*H)
            for i,(l,y)in enumerate(zip(ell,self.Pt))]
        basis=w*P1+w*sum(c*a for c,a in zip(self.c,A))/L
        xp=(basis+k*(s*self.Pt[self.i]+s*s*(ell[self.i]-w*P1))/L)/(1-k*(2*s*s+h/(2*H))/L)
        xb=S*(19+P2)/2+S*sum(c*(d+r)*a for c,r,a in zip(self.c,self.r,A))/L
        xm=(basis+xb-s*H*self.Pu/L)/(1+(2*s*s*H+h/2)/L)
        return xp,xb,xm
    def fest(self,s,h,faktor,box,loops=8):
        x=box
        for _ in range(loops):
            y=self.bild(x,s,h,faktor)
            x=tuple(v.meet(w)for v,w in zip(x,y,strict=True))
            assert all(w is not None for w in x)
        return x
    def kontraktion(self,faktor):
        box=(sym(4),sym(3),sym(12))
        unit=I(0,B)
        # Das Intervall im dritten Zähler wird für den Bildtest durch Teilung
        # des Programmwegs verkleinert. Der Nenner bleibt stets positiv.
        y=self.bild(tuple(Lip(z)for z in box),unit,unit,faktor)
        ell=max(v.l for v in y)
        assert ell<B
        for k in range(8):
            s=I(B*k//8,B*(k+1)//8)
            r=self.bild(box,s,unit,faktor)
            assert all(x.norm()<z.b for x,z in zip(r,box)),(r,box)
        return box,ell
    def werte(self,x):
        d,v,U,w,P1,P2=self.geo(x);p,b,mu=x
        ell=[-c*w*(d+r)for c,r in zip(self.c,self.r)]
        C=(total(sq(e)for e in ell)+sq(mu)+sq(p))/(4*self.H)
        j={'t'+str(i):l+(p if i==10 else ZERO)for i,l in zip(self.labels,ell)}
        j.update({'t*':w*P1-p,'u10':mu,'u*':-mu})
        return dict(d=d,v=v,U=U,w=w,mu=mu,p=p,b=b,C=C,P1=P1,P2=P2,t=self.time+d,
                    abstand=d+I(min(r.a for r in self.r),min(r.b for r in self.r))),j
    def frei(self):
        # Globales Wurzelargument, unabhängig vom späteren Schaltansatz.
        k,H=self.k,self.H
        assert k.a>104*B and H.a>4*k.b and self.A.a>-103*B and self.a.a>=-25*B
        assert self.u.b<num('0.009').a and (H/k).b<num('4.001').a
        def fun(d):
            p1=self.A+self.a*d; p2=self.D+d*(2*self.A+self.a*d)
            b=S*(19+p2)/2;u=(H*self.u+k*(1-d)+b)/(H-k)
            w=S*(1+u-b/k)
            du=(S*p1-k)/(H-k);dw=S*(du-S*p1/k)
            return k*(1+u-d)-w*p1,k*(du-1)-dw*p1-w*self.a,w,p1,b
        assert fun(I(0,5*B))[1].b<0
        a=num('0.9');b=num('1.1')
        assert fun(a)[0].a>0 and fun(b)[0].b<0
        d=join(a,b)
        for _ in range(8):
            m=pt(d.mid());d=d.meet(m-fun(m)[0]/fun(d)[1])
            assert d is not None
        F,_,w,P1,b=fun(d);p=w*P1
        assert F.zero()and w.a>0 and w.b<B
        x=(p,b,p+b)
        y,j=self.werte(x)
        assert y['d'].meet(d) and y['w'].meet(w)
        return x,y,j
    def bilanz(self,x,s,h,faktor,x0):
        k,H=self.k,self.H
        y,j=self.werte(x);w=y['w']
        p,b,mu=[v-u for v,u in zip(x,x0)]
        dd=mu/H-p/k;dv=mu/H-b/k
        d0=1+self.u+x0[2]/H-x0[0]/k
        # Exakte Differenz von G um die stationäre freie Lösung.
        dG=(sq(mu)/H-(sq(p)+sq(b))/k-w*self.a*sq(dd)-2*S*dv*(self.A+self.a*d0)*dd)/2
        j=mul(j,s);P=self.P
        wt=total(v*(P.get(n,ZERO)+v/2)for n,v in j.items()if n.startswith('t'))
        wm=j['u10']*(self.Pu+j['u10'])
        y.update(Wt=wt,Wm=wm,Feld=faktor*H*dG,Impuls=j['u10'],Rest=P['u10']+j['u10'],
                 dd=dd,dv=dv,dU=mu/H)
        y['Last']=wt+wm+y['Feld']+h*(1+y['C'])
        return y
