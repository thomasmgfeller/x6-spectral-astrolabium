# SPDX-License-Identifier: Apache-2.0
from decimal import Decimal as D, localcontext
from fractions import Fraction as F


def run(precision):
    log=[]
    boxes={}
    with localcontext() as ctx:
        ctx.prec=precision
        H=D(19)/3528
        d=D(144)/35
        K=H*d*d
        c=(1,-9,16,-8)
        def enter(t,p,x):
            # x=(u-64)/d, p in units of d
            k=len(t)+1
            incoming=[(c[i],z) for i,z in enumerate(t[::-1][:4])]
            if k<=4:
                incoming+=[(5*c[k-1],D(0))]
                for n in (1,1,2,2,2,2):
                    incoming+=[(c[i],D(z)/d) for i,z in enumerate((-8,-16,-32),n+k-1) if i<4]
            w=(531+K*sum(C*(x-z)**2 for C,z in incoming))/4096
            q=p[:]+[-w*sum(C*(x-z) for C,z in incoming)]
            for j,z in enumerate(t[::-1][:4]):
                q[-2-j]+=w*c[j]*(x-z)
            return w,q
        t,p,w=[],[],[]
        for z in (1,2,3):
            a,p=enter(t,p,D(z))
            t.append(D(z))
            w.append(a)
            if z==1:assert abs(p[0])<D('1e-60')
        def step(name,t,p):
            if len(t)==8:return
            old=t[-4:]
            a=-2*K*sum(C*z for C,z in zip(c[::-1],old))/4096
            b=(531+K*sum(C*z*z for C,z in zip(c[::-1],old)))/4096
            v=old[0]
            # r=x-v, a r² + (av+b) r - p/8 = 0
            B=a*v+b
            disc=B*B+a*p[-4]/2
            assert min(abs(a),abs(disc))>D('1e-28')
            if disc<0:
                log.append(f'{name} next disc={disc:.9g} none')
                return
            roots=sorted(v+(-B+s*disc.sqrt())/(2*a) for s in (-1,1))
            for idx,x in enumerate(roots,1):
                y,q=enter(t,p,x)
                assert abs(y-(a*x+b))<D('1e-45')
                assert abs(q[-5])<D('1e-40')
                assert min(abs(x-t[-1]),abs(y),abs(1-y))>D('1e-28')
                state='early' if x<=t[-1] else ('weight' if not 0<y<1 else 'ok')
                label=name+str(idx)
                boxes[label]=(F(x),state)
                log.append(f'{label} x{len(t)+1}={x:.12g} w={y:.12g} {state}')
                if state=='ok':step(label,t+[x],q)
        def f(x):
            return w[0]-18*w[1]+48*w[2]-8*x*enter(t,p,x)[0]
        for name,L,R in [('1',5,6),('2',10,11)]:
            l,r=D(L),D(R)
            assert f(l)*f(r)<0
            for _ in range(4*precision):
                x=(l+r)/2
                if x in (l,r) or not f(x):break
                if f(l)*f(x)<0:r=x
                else:l=x
            y,q=enter(t,p,x)
            slope=-8*(y-x*K*(64*x+2)/4096)
            assert abs(f(x))<D('1e-60') and 0<y<1 and abs(slope)>D('0.01')
            log.append(f'{name} x4={x:.12g} w={y:.12g} slope={slope:.12g} sensitivity={1/abs(slope):.12g}')
            boxes[name]=(F(x),"ok")
            step(name,t+[x],q)
    certify(boxes)
    return log

class I:
    def __init__(self,l,h=None):
        self.l,self.h=F(l),F(l if h is None else h)
    def __add__(self,o):
        o=iv(o)
        return I(self.l+o.l,self.h+o.h)
    __radd__=__add__
    def __neg__(self):return I(-self.h,-self.l)
    def __sub__(self,o):return self+-o
    def __rsub__(self,o):return o+-self
    def __mul__(self,o):
        o=iv(o)
        a=[x*y for x in (self.l,self.h) for y in (o.l,o.h)]
        return I(min(a),max(a))
    __rmul__=__mul__
    def __truediv__(self,o):return self*(F(1)/o)
    def __pow__(self,n):
        assert n==2
        return self*self
def iv(x):return x if isinstance(x,I) else I(x)

def certify(data):
    c=(1,-9,16,-8)
    d=F(144,35)
    K=F(19,3528)*d*d
    def col(t,x):
        j=len(t)
        coeff=[(c[i],z) for i,z in enumerate(t[::-1][:4])]
        if j<4:
            coeff.append((5*c[j],I(0)))
            for n in [1,1,2,2,2,2]:
                coeff.extend((c[k],I(v/d)) for k,v in enumerate((-8,-16,-32),n+j) if k<4)
        w=(531+K*sum(a*(x-b)**2 for a,b in coeff))/4096
        return w,-w*sum(a*(x-b) for a,b in coeff)
    def visit(path,t,w,p):
        j=len(t)
        if j==8:return
        def f(x):
            if j==3:return w[0]-18*w[1]+48*w[2]-8*x*col(t,x)[0]
            return p[-4]-8*(x-t[-4])*col(t,x)[0]
        if j==3:
            assert f(I(3)).l>0 and f(I(0)).l>0
            # Explicit negative third root, outside the ordered domain
            assert f(I(-100)).h<0
        prior=t[-1] if j==3 else None
        for suffix in '12':
            key=path+suffix
            z,state=data[key]
            e=F(1,10**(60-10*(j-3)))
            x=I(z-e,z+e)
            if prior is not None:assert prior.h<x.l
            prior=x
            assert (f(I(x.l))*f(I(x.h))).h<0
            y,s=col(t,x)
            if j==3:
                deriv=-8*(y-K*x*(64*x+2)/4096)
                assert (deriv*deriv).l>F(1,100)
            if state=='early':
                assert x.h<t[-1].l
                continue
            assert state=='ok' and x.l>t[-1].h and 0<y.l<=y.h<1
            q=p[:]+[s]
            for i,v in enumerate(t[::-1][:4]):q[-2-i]+=c[i]*y*(x-v)
            visit(key,t+[x],w+[y],q)
    t,p,w=[],[],[]
    for x in map(I,[1,2,3]):
        y,s=col(t,x)
        for i,v in enumerate(t[::-1]):p[-1-i]+=c[i]*y*(x-v)
        t.append(x)
        p.append(s)
        w.append(y)
    visit('',t,w,p)

out=run(84)
assert out==run(140)
print(*out,sep='\n')
print('PASS N59 | 84 and 140 digits | rational sign brackets')
