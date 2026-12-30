# SPDX-License-Identifier: Apache-2.0
"""N879–N880. Exact certificates on the unmodified, passively loaded N876 model."""
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
import json
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from gegen import I

l=F(1,200)
H=F(1,100)
ep,ex,er = F("1e-5"),F("1e-7"),F("1e-8")

def mag(x):
    return max(-x.l,x.u)

def bound(x):
    return [str(x.l),str(x.u)]

def overlap(b):
    # Check the constants on the N876 domain. Entire W,s,Y columns obey
    # |mass|<69, |slope|<2, |time gap|<0.1, sum |coefficients|<=28.
    D,N=4500,560
    dm=4*F(".1")*28
    flow=2*69+dm*F(".1")
    assert 28*flow<D and 11*(2*69+flow)+dm*2<D
    assert 28*2*69+dm*2<D
    assert 8*69+16*F(".1")*2<N and 16*F(".1")**2<N
    q=D*H**2/2
    P=N*b/24/(1-q)
    Q=N*P/30/(1-q)
    Y=Q*l**6
    p=N*P*l**5/5+D*Q*l**7/7
    assert Y<F("2.45e-9")<ex and p<F("2.29e-6")<ep
    # Separate Volterra iteration bound on [0,l]. The positive series for
    # the last pair is majorised by the derivative of the first series in D.
    r=D*l**2
    Y2=N**2*b*l**6/720/(1-2*r/56)
    p2=N**2*b*l**5/120/(1-2*r/42)
    assert 0<Y2<Y and 0<p2<p
    return dict(Y=str(Y),pY=str(p),series_Y=str(Y2),series_pY=str(p2))

def gradients():
    # Order z,u,w,r,y,s. Three copies move together in the nominal test.
    z,u,w,r,y,s=[I(F(t)-F(R),F(t)+F(R)) for t,R in zip(
        ('.50','.53','.55','.58','.60','.58'),
        ('.015','.007','.004','.0002','.002','.0001'))]
    h,g,d,e,j,k=w-u,w-z,s-w,s-u,y-w,y-r
    m=F('68.5')+3*h**2-8*g**2
    f=3*h-8*g
    a=F('68.5')+d**2-27*e**2
    b=d-27*e
    c=F('68.5')+3*k**2-8*j**2
    G=3*k-8*j
    return [-8*m-16*g*f, 3*m+6*h*f+162*d*e,
            5*m-2*f**2-3*(a+2*d**2)+8*(c-16*j**2),
            48*j*k,-8*c-16*j*G,3*a+6*b*d]

def impulse(acc_z,common,df,a0):
    acc=[acc_z]+common
    # |acc_i| bounds the displacement divided by t²/2. Two corrections
    # for w based on its known initial acceleration plus O(t²).
    disp=[F(1,2)*x for x in acc]
    for _ in range(3):
        g=sum(f*x for f,x in zip(df,disp))
        disp[2]=I(a0/2)+g*I(0,H**2)*(F(1,12))
    assert g.l>0 or g.u<0
    M=mag(g)
    m=min(abs(g.l),abs(g.u))
    alpha=F(2,9)*M if g.u<0 else F(0)
    assert a0-alpha*H**2>0
    gap=min((a0-alpha*t**2)*m*t**4/4 for t in (l,H))
    pmax=a0*H+M*H**3/3
    error=pmax*ep+ep**2/2+a0*ex+er
    assert gap>error
    return dict(g_over_t2=bound(g),sign=1 if g.l>0 else -1,
                abs_J_min=str(gap),abs_p_max=str(pmax),
                error=str(error),remaining=str(gap-error))

def run():
    if not __debug__: raise SystemExit('Run without -O')
    data=Path(__file__).with_name('stufe.json').read_bytes()
    assert sha256(data).hexdigest()=='1342f1e6173bd5a043afb7688374faa09b4d8c59f29873122016f945382f18d1'
    old=json.loads(data)
    assert old['counts']=={'0':232,'1':48,'2':16}
    unit=F(old['unit'])
    m=F('68.5')+3*F('.02')**2-8*F('.05')**2
    a=F('68.5')+F('.03')**2-27*F('.05')**2
    bare=m*F('.34')
    a0=bare+3*a*F('.03')-8*m*F('.05')
    assert a0==F("2.050134")
    df=gradients()
    both={}
    for i,row in old['profiles'].items():
        loads={k:I(*[unit*x for x in v]) for k,v in row['loads'].items()}
        common=[loads[k] for k in ['208','211','212','215']]
        common.append(I(*[unit*x/1000 for x in row['sliders']['212']]))
        z=loads['207']
        assert z.u<0 if i=='0' else z.l>0
        both[i]=dict(control=overlap(mag(z)),J=impulse(z,common,df,a0))
        assert both[i]['J']['sign']==(1 if i=='0' else -1)
        trial={str(b):impulse(I(2*b),common,df,a0) for b in [-50,0,50,100]}
        if i=='0': prescribed=trial
        assert trial==prescribed
    assert {k:x['sign'] for k,x in prescribed.items()}=={'-50':1,'0':-1,'50':-1,'100':-1}
    return dict(passive_profiles=both,prescribed=prescribed,a0=str(a0),
                bare=str(bare),gradient=list(map(bound,df)))

if __name__=='__main__':
    print(json.dumps(run(),sort_keys=True,indent=2))
