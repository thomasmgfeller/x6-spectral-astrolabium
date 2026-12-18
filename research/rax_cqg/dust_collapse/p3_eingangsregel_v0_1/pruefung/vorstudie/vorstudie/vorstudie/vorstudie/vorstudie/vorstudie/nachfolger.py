# SPDX-License-Identifier: Apache-2.0
"""Eine neue Zelle mit einem Trägervorgänger. Nur die vorwärts übertragenen Werte."""
from intervall import I,B,num,ZERO,ONE
from speicher import sq,total
S=num('786361718748578919257229775609/200000000000000000000000000000000')
G=num('3/1099511627776')
def schritt(t,u,k,h,g=G,last=ZERO,ziel=None,momente=None):
    # t enthält die frühesten bis neuesten vier Zeiten. Im freien Fall ist ziel=None.
    c=(-8,16,-9,1+g)
    r=[t[3]-v for v in t[:3]]+[ZERO]
    A=total(i*x for i,x in zip(c,r,strict=True))
    D=total(i*sq(x)for i,x in zip(c,r,strict=True))
    if momente is not None:
        A=A.meet(momente[0]);D=D.meet(momente[1])
    def feld(d):
        p1=A+g*d
        p2=D+2*A*d+g*sq(d)
        v0=S*(19+p2)/(2*k)
        m=(h*u+k*(1-d+v0))/(h-k)if ziel is None else u+ziel/h
        w=S*(1+m-v0)
        F=k*(1+m-d)-w*p1+last
        dm=(-k+S*p1)/(h-k)if ziel is None else ZERO
        dw=S*(dm-S*p1/k)
        df=k*(dm-1)-dw*p1-g*w
        return F,df,w,dw,m,p1,p2
    assert (h-2*k).a>0 and g.a>=0
    if ziel is None:
        # w' fällt auf dem ganzen positiven Halbstrahl. Wegen w(5)<0
        # liegen alle physikalischen Lösungen vor d=5.
        assert feld(ZERO)[3].b<0 and feld(num(5))[2].b<0
        oben=5
    else:
        # Bei 0<w<1 ist k d=k(1+m)+last-w P1 <= k(1+m)+last-A für A<0.
        assert A.b<0 and (1+u+ziel/h+(last-A)/k).b<2*B
        oben=2
    df=feld(I(0,oben*B))[1]
    assert df.b<0
    links,rechts=num('0.9'),num('1.1')
    assert feld(links)[0].a>0 and feld(rechts)[0].b<0
    d=I(links.a,rechts.b)
    for i in range(12):
        m=I(d.mid(),d.mid())
        n=d.meet(m-feld(m)[0]/feld(d)[1])
        assert n is not None
        if n.width()>=d.width():break
        d=n
    F,_,w,_,m,p1,p2=feld(d)
    assert F.zero() and 0<w.a and w.b<B
    # Zwei unabhängige Darstellungen. Starke Auslöschung in h*(m-u) vermeiden.
    p=w*p1-last
    assert p.meet(k*(1+m-d))is not None
    natural=p+S*(19+p2)/2
    mu=natural.meet(h*(m-u))if ziel is None else ziel
    assert mu is not None
    b=ZERO if ziel is None else mu-natural
    einzel=[-i*w*(d+x)for i,x in zip(c,r,strict=True)]
    f=einzel.copy();f[-1]+=p
    assert (total(f)+last).zero()
    assert (h*(m-u)-b-natural).zero()
    C=(total(sq(v)for v in einzel)+sq(p)+sq(mu))/(4*h)
    return dict(d=d,w=w,U=m,t=t[-1]+d,mu=mu,b=b,C=C,P1=p1,P2=p2,A=A,D=D,Fstrich=df),f
