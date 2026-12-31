# SPDX-License-Identifier: Apache-2.0
"""N930-932. Independent rotation bound by a matrix polynomial and Duhamel."""
from fractions import Fraction as F
from pathlib import Path
from collections import Counter
from math import factorial, isqrt
from itertools import combinations, product
import json

def read(name):
    return json.loads(Path(__file__).with_name(name+'.json').read_bytes())

eps,eta,H,m=map(F, ('1e-6','1e-5','.010','1e-10'))
lag=F('5e-8')
k0=F('.00001225')
klo,khi=k0*F('.995'),k0*F('1.005')
scale=10**24

def dec(x,lower=False):
    n=x*scale//1 if lower else -(-x*scale//1)
    return ('-' if n<0 else '')+f'{abs(n)//scale}.{abs(n)%scale:024d}'

def interval(x,y):
    assert x<=y
    return [dec(x,True),dec(y)]

def sqrt_upper(x):
    a=F(isqrt(x*scale**2//1)+1,scale)
    assert a*a>x
    return a

def rotor(old):
    lo,hi=F('9.94'),F('10.001')
    v=eta+eps*H
    p=eps+H*v
    r=F('.05')
    d=eps+r*p+F('5e-8')
    last,on,off=map(F,('.098012','.099340','.099385'))
    force=F('.0001')*(hi*H+2*eps+r*p-on)
    total=F(old['drive_1_torque_max'])+2*force
    assert total<20*eps and F(old['drive_2_torque_max'])<10*eps
    assert r*force<eps and lo-r*v>0 and off+F('1e-7')+d<lo*H-eps
    # Each idle follower reacts only after compression. The trigger
    # angle is its mark + 1e-7 +/- d, before each independent delay.
    def event(mark):
        return (mark+F('1e-7')-eps-d)/hi,(mark+F('1e-7')+eps+d)/lo+lag
    def elapsed(dx):
        assert dx>2*d
        return (dx-2*d)/hi-lag,(dx+2*d)/lo+lag
    w0,w1=elapsed(on-last)
    w0-=lag  # T includes one more delay after the later off edge.
    t0,t1=elapsed(off-on)
    a,b=event(off)
    assert w0>=F('.000132') and t0>0 and b+lag<H
    energy=v**2+force**2/F('.0001')
    assert energy<1
    info=dict(total_torque_max=dec(total),each_new_torque_max=dec(force),
              added_stores_max=dec(energy),storage=interval(w0,w1),
              pulse=interval(t0,t1),on=interval(*event(on)),
              release_C=interval(a,b+lag))
    return info,t0,t1

def rotation(t0,t1):
    # Coordinates (s*u_B, u_C, sqrt(2*k/m)*h). The time-scaled
    # generator is skew. Evaluate its reference first column only.
    p0,p1=493,497
    assert p0**2<2*klo/m<=2*khi/m<p1**2
    ref=495*1000*F('4.5e-6')
    degree=28
    x,y,z=F(1),F(0),F(0)
    u,v,w=x,y,z
    for i in range(1,degree+1):
        x,y,z=-ref*z/i,ref*z/i,ref*(x-y)/i
        u,v,w=u+x,v+y,w+z
    norm=sqrt_upper(2*ref**2)
    remainder=norm**(degree+1)/factorial(degree+1)
    nominal=sqrt_upper(u*u+(v-1)**2+w*w)+remainder
    gap=max(abs(t0*995*p0-ref),abs(t1*1005*p1-ref))
    perturb=sqrt_upper(2*gap**2)
    rho=nominal+perturb
    assert rho<F('.26')
    # For an orthogonal map R with |R e1 - e2| <= rho,
    # 1-R21 <= rho^2/2, |(R22,R23)| <= rho.
    gain=1-rho**2/2
    leakage=rho*sqrt_upper((2*eta)**2+(p1*eps)**2)
    info=dict(degree=degree,reference_coefficient=dec(ref),
              remainder_max=dec(remainder),reference_distance_max=dec(nominal),
              perturbation_max=dec(perturb),distance_max=dec(rho),
              gain=interval(gain,F(1)),additive_error_max=dec(leakage))
    return info,gain,leakage,p0,p1

def receiver(data,t1,gain,leakage,p0,p1):
    before=data['receiver']['cases']
    high=F(before['signed_positive'][1])
    assert max(abs(F(x)) for name in ('quiet','signed_negative','open_branch')
               for x in before[name])<=high
    # During all phases the two free centres coast and the three
    # weighted internal variables stay inside one invariant ball.
    norm=sqrt_upper(high**2+(2*eta)**2+(p1*eps)**2)
    stroke=norm/p0
    force=1005*khi*stroke
    energy=m*norm**2/4
    assert stroke<F('.0001') and force<25000 and energy<1
    # Before engaging C, B's centre magnitude is at most
    # (4.02 + eta + end_slip_max)/2, even after crossing the leads.
    centre=(F('4.02')+eta+F(data['receiver']['end_slip_max']))/2
    assert centre>eta and centre+norm/2<4
    assert eps+4*H<F('.041')
    t=F(data['rotor']['release'][0])
    qB=max(abs(F(x)) for x in data['receiver']['q2'])+norm*(H-t)
    qC=2*(eps+eta*H)+norm*(t1+lag)
    assert qB<F('1e-5') and qC<F('3.40925e-6')
    def output(inp,link):
        if link==0:
            return -2*eta,2*eta
        values=[link*F(x)*g for x in inp for g in (gain,F(1))]
        return max(-norm,min(values)-leakage),min(norm,max(values)+leakage)
    def margin(pair,sign):
        a,b=pair
        assert a<=b
        if sign==0:
            return F('.00096')-max(abs(a),abs(b))
        lo,hi=sorted((sign*a,sign*b))
        return min(lo-F('.0093'),F('.025')-hi)
    direction={1:'signed_positive',-1:'signed_negative',0:'quiet'}
    branches={}
    safety=F(1)
    for d in (1,-1,0):
        for l,r in product((1,0,-1),repeat=2):
            inp=before[direction[d*l] if l else 'open_branch']
            out=output(inp,r)
            safety=min(safety,margin(list(map(F,inp)),d*l),margin(out,d*l*r))
            branches[f'{d},{l},{r}']=interval(*out)
    assert safety>eps
    return dict(branches=branches,margin_min=dec(safety,True),speed_norm_max=dec(norm),
                qB_max=dec(qB),qC_max=dec(qC),stroke_max=dec(stroke),
                force_max=dec(force),relative_energy_max=dec(energy),
                B_centre_max=dec(centre))

def cases(base,old,branches):
    assert all(F(x)>eps for x in base['margins'])
    assert F(base['graph']['peak_plus_contact'])<25000
    routes=old['receiver']['cases']['routes']
    assert len(routes)==55
    counts=Counter()
    signed=Counter()
    rows={}
    for key,expected in routes.items():
        edges=[divmod(j,3) for j,k in enumerate(key) for _ in range(int(k))]
        assert len(edges)==9
        row=''
        for triple in combinations(edges,3):
            dist=Counter((i,n) for e in triple for i,n in enumerate(e))
            if any(n==2 for i,n in dist):
                row+='-'
                continue
            ns=sorted(dist.values())+[0,0]
            i,=[j for j,p in enumerate(base['profiles']) if p['ns']==ns]
            assert i==sum(n==3 for n in ns)
            row+=str(i)
            counts[str(i)]+=1
            for mode,goal in zip(('C','0','-50','50','100'),(1 if i else -1,0,-1,1,1)):
                a,b=map(F,base['profiles'][i]['modes'][mode]['read'][1])
                if max(abs(a),abs(b))<F('.00096'):
                    source=0
                elif F('.0093')<a<=b<F('.025'):
                    source=1
                elif -F('.025')<a<=b<-F('.0093'):
                    source=-1
                else:
                    raise AssertionError('unresolved source')
                for l,r in product((1,0,-1),repeat=2):
                    lo,hi=map(F,branches[f'{source},{l},{r}'])
                    target=goal*l*r
                    if not target:
                        assert max(abs(lo),abs(hi))<F('.000959')
                    else:
                        assert all(F('.009301')<target*x<F('.024999') for x in (lo,hi))
                    signed[str(target)]+=1
        assert row==expected
        rows[key]=row
    assert counts==base['graph']['counts']=={'0':232,'1':48,'2':16}
    assert sum(signed.values())==296*45
    return dict(routes=rows,profiles=dict(counts),outcomes=dict(signed),checks=sum(signed.values()))

def run():
    ref=read('vergleich')
    timing,t0,t1=rotor(ref['rotor'])
    matrix,*terms=rotation(t0,t1)
    bounds=receiver(ref,t1,*terms)
    return dict(timing=timing,matrix=matrix,mechanics=bounds,
                cases=cases(read('vorstufe'),ref,bounds['branches']))

if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions required')
    print(json.dumps(run(),sort_keys=True,indent=2))
