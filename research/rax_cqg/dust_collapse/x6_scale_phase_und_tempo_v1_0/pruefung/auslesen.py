# SPDX-License-Identifier: Apache-2.0
"""Vorwärts- und Rückleseproben. Das Lesegerät wird ideal ausgewertet."""
from math import sqrt
from fractions import Fraction as Q
from itertools import product
from flug import g,gp,schritt
from raum import A,B,C,L
import grenzen

def integrand(v,x):
    k=2-g(x)
    return k/sqrt(k*k+4*(v*v-1))

def integral(v,n=256):
    assert not n%2
    return float(L)/(3*n)*sum((1 if i in (0,n) else 2 if i%2==0 else 4)*integrand(v,i/n)
                                for i in range(n+1))

def flug(v,d,I):
    w=sqrt(4*v*v-3)
    eta=w*((float(A)+d)/v-I)-float(B)
    return w,eta

def ray(name,d,v,e=0.):
    if name[0]=='R':
        w,eta=1.,e
    else:
        w,eta=flug(v,d,integral(v))
    return dict(name=name,delta=d,v=v,eps=e,reserve=2. if name[0]=='R' else 0.,w=w,eta=eta)

def strahlen():
    return [ray('F-',-1/64,127/128),ray('F0',0.,1.),ray('F+',1/64,129/128),
            ray('Z-',1/64,127/128,-1/16),ray('Z+',-1/64,129/128,1/16),
            ray('R0',1/32,0.,-1/16),ray('R+',-1/32,5/4,1/16)]

def raster(bounds):
    daten=['Modell;delta;v;epsilon;w;eta;u_Leser;Zusatzlage;Zusatzimpuls;E_ein;delta_gelesen;v_gelesen;epsilon_gelesen']
    anzahl={}
    for m in ('F','Z','R'):
        gesehen=set()
        for j in range(-8,9):
            v=1+j/(4 if m=='R' else 1024)
            if m!='R':
                I=integral(v)
                low,high=map(lambda a:float(Q(a)),bounds[j+8]['I'])
                assert low-1e-14<=I<=high+1e-14
                assert abs(integral(v,128)-I)<1e-12
                w=sqrt(4*v*v-3)
                aus_v=sqrt((w*w+3)/4)
                J=integral(aus_v,512)
            for i,k in product(range(-8,9),([0] if m=='F' else range(-4,5))):
                d=i/(16 if m=='R' else 512)
                eps=k/64
                if m=='R':
                    eta,w=eps,1.
                    les=.75-eta
                    b,pb=-(4+d+v*les),-4*v
                    vv=-pb/4
                    dd=-b-4-vv*les
                    ee=.75-les
                    reserve=2
                else:
                    w,eta=flug(v,d,I)
                    les=(.75-eta)/w
                    b,pb=eps,0.
                    vv=aus_v
                    dd=vv*((.75+float(B))/w+J-les)-float(A)
                    ee=b
                    reserve=0
                assert max(abs(d-dd),abs(v-vv),abs(eps-ee))<1.e-12
                assert 1/16<=(.125-eta)/w<(.625-eta)/w<=11/16
                ein=.5+2*v*v+reserve
                assert abs(ein-(w*w/2+2+pb*pb/8)) < 1.e-12
                key=tuple(round(x,9) for x in (w,les,b,pb))
                assert key not in gesehen
                gesehen.add(key)
                daten.append(';'.join([m]+[f'{x:.10f}' if abs(x)>5e-11 else '0.0000000000'
                                           for x in (d,v,eps,w,eta,les,b,pb,ein,dd,vv,ee)]))
        anzahl[m]=len(gesehen)
    assert anzahl=={'F':289,'Z':2601,'R':2601}
    return anzahl,('\n'.join(daten)+'\n').encode()

def kraft(w):
    # Von der Quadratur unabhängige Newton-Rechnung, p=X^-1(x), q=Y^-1(y).
    p,q,vx,vy=w
    l,r=16*p+6.5,16*q+6.5
    return vx/(1+g(l)),vy/(2-g(r)),16*gp(l),-16*gp(r)

def J(t):
    r=16*t+6.5
    return 0. if r<=0 else t+.375 if r>=1 else r**5*(7+r*(-14+r*(10-2.5*r)))/16

def vorzone(ray,n):
    v,d=ray['v'],ray['delta']
    u=-.625
    w=(u,u*v+d,1.,2*v)
    E=.5+2*v*v
    err=0.
    minz=minr=10.
    lines=[]
    for j in range(n//2+1):
        p,q,vx,vy=w
        x,y=p+J(p),2*q-J(q)
        ell=(x+y)/3
        d0=x-y-.375
        H=g((16*ell+9.5)/7)
        dH=gp((16*ell+9.5)/7)*16/7*(vx+vy)/3
        z=x-H*d0-.125
        r=4+(y+H*d0)/2
        vz=(1-H)*vx+H*vy-dH*d0
        vr=((1-H)*vy+H*vx+dH*d0)/2
        t=-.625+j/n
        Vx=(1-(1+g(16*p+6.5))**2)/2
        Vy=(4-(2-g(16*q+6.5))**2)/2
        T=(vx*vx+vy*vy)/2
        err=max(err,abs(T+Vx+Vy-E))
        minz=min(minz,vz)
        minr=min(minr,vr)
        assert -.75-1e-10<=z<=-.1875
        if j%(n//256)==0:
            lines.append(';'.join([ray['name']]+[f'{a:.9f}' if abs(a)>5e-10 else '0.000000000'
                for a in (t,z,r-4-t,vz,vr,4*H*(1-H)*d0,T,Vx,Vy,T+Vx+Vy)]))
        if j<n//2:w=schritt(kraft,w,1/n)
    assert minz>.08 and minr>.04
    return (err,abs(z+.125-ray['w']*t-ray['eta']),abs(vz-ray['w']),abs(r-4-t),abs(vr-1)),lines

def run():
    begr=grenzen.grenzen()
    bounds=grenzen.einschluss()
    counts,rows=raster(bounds)
    rays=strahlen()
    history=['Strahl;u;z;Zeigerfehler;Flugtempo;Zeigertempo;Federlage;Kinetik;V_x;V_y;Energie']
    maximum=[0.]*5
    for ray in rays[:5]:
        for n in (4096,8192):
            val,lines=vorzone(ray,n)
            assert max(val)<1.e-7,val
            if n==8192:
                history.extend(lines)
                maximum=list(map(max,maximum,val))
    def groesse(x):return next('1e'+str(i) for i in range(-13,0) if x<10.**i)
    begr.update(Durchgangsintegrale=bounds,Leseraster=counts,
                Maximalfehler_unter=dict(zip(['Energie','Ausgangsort','Flugtempo','Zeigerlage','Zeigertempo'],
                map(groesse,maximum))),Schritte_pro_Einheit=[4096,8192])
    return begr,rows,('\n'.join(history)+'\n').encode(),rays

