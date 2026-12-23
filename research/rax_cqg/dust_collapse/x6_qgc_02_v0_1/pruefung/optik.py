"""X6-QGC-02. Independent direct propagation in (position,polarisation)."""
import math,cmath,csv,io,json,itertools,sys
from pathlib import Path
from math import pi,sin,cos,radians
R=Path(__file__).resolve().parent
def need(ok,why):
    if not ok:raise ValueError(why)
def close(a,b):need(abs(a-b)<3e-12,(a,b))
def wave(s,a,d=pi):
    c,t=cos(radians(a)),sin(radians(a))
    p=cmath.exp(1j*d)
    x,y=s
    f=c*x+t*y
    g=(-t*x+c*y)*p
    return c*f-t*g,t*f+c*g
def propagate(v,a,delay=pi):return {k:wave(s,a,delay) for k,s in v.items()}
def bd(v,delta=1):
    out={}
    for k,(h,w) in v.items():
        out.setdefault(k+delta,[0j,0j])[0]+=h
        out.setdefault(k,[0j,0j])[1]+=w
    return out
def norm(v):return sum(abs(x)**2 for s in v.values() for x in s)
axes={'Z':(0,0),'X':(-45,-22.5),'Y':(-45,0)}
def through(phi,axis,sign=1,mask=(1,1),has_bd=True,err=(0,)*6,prep=None):
    h=wave((1,0),sign*22.5) if prep is None else prep
    v=bd({0:h}) if has_bd else {1:h}
    v={x:tuple(z*mask[x] for z in vec) for x,vec in v.items()}
    before=norm(v)
    for a,d,e,r in zip((45,(45+phi/4)%90,-45),(pi/2,pi,pi/2),err[:3],err[3:],strict=True):
        v=propagate(v,a+e,d+r)
    if has_bd:v=bd(v)
    close(norm(v),before)
    # The reference accepts only the central site. Loss remains in the total.
    central=wave(v.get(1,(0,0)),22.5)
    q,w=axes[axis]
    out=wave(wave(central,q,pi/2),w)
    p=tuple(abs(z)**2 for z in out)
    leak=sum(norm({k:t}) for k,t in v.items() if k!=1)
    close(sum(p)+leak,before)
    return (*p,leak)
def model(phi,axis,sign):
    v={'X':0,'Y':-sin(radians(phi)),'Z':cos(radians(phi))}[axis]
    return (1+sign*v)/2
def settings():
    rows=list(csv.DictReader((R/'original/Stellungen.csv').read_text().splitlines()))
    need(len(rows)==15,'input')
    b=io.StringIO()
    w=csv.writer(b,lineterminator='\n')
    w.writerow('id input phi_deg axis Wprep_deg design_weight Q1_deg Wphi_deg Q2_deg WH_deg QA_deg WA_deg B_port p0_subgroup p0_pooled status'.split())
    for j,r in enumerate(rows):
        a=r['logical_axis']
        f=int(r['phi_deg'])
        need(int(r['setting_id'])==j and r['B_port']=='B-' and r['status']=='DESIGN_ONLY','contract')
        signs=[1,-1] if r['input']=='mix' else [1]
        pp=0
        for s in signs:
            p0,p1,leak=through(f,a,s)
            close(p0,model(f,a,s))
            close(p1,1-p0);close(leak,0)
            pp+=p0/len(signs)
            w.writerow((j,r['input'],f,a,s*22.5,1/len(signs),45,(45+f/4)%90,-45,22.5,*axes[a],'B-',f'{model(f,a,s):.12f}',r['p0_ideal'],'NOT_READY'))
        close(pp,float(r['p0_ideal']))
    return b.getvalue()
def test():
    n=0
    for t,a,s in itertools.product(range(361),axes,[1,-1]):
        x=through(t,a,s)
        y=through(t,a,s,has_bd=False)
        for u,v in zip(x,y):close(u,v)
        close(x[0],model(t,a,s))
        n+=1
    print('PASS | With and without both displacers, identical ideal readout in',n,'cases.')
    peak=0.
    # Independently project the logical target H D directly onto X,Y,Z eigenstates.
    inputs=[(1,0),(0,1)]+[(2**-.5,c*2**-.5) for c in (1,-1,1j,-1j)]
    for t,a,u in itertools.product(range(361),axes,inputs):
        x,y=u
        y*=cmath.exp(1j*radians(t))
        A,B=(x+y)*2**-.5,(x-y)*2**-.5
        ideal=abs({'Z':A,'X':(A+B)*2**-.5,'Y':(A-1j*B)*2**-.5}[a])**2
        v,w,l=through(t,a,prep=u)
        close(v,ideal);close(w,1-ideal);close(l,0)
        peak=max(peak,abs(v-ideal))
    print('PASS | 6498 H D comparisons with 6 inputs and 3 axes. Error under 3e-12.')
    print('mask(V,H) | Z0 p0,p1 | Z180 | X90 | Y90 | no BD Z0')
    for mask in ((1,1),(0,1),(1,0),(0,0)):
        h,v=mask[1],mask[0]
        print(mask,end=' ')
        for t,a in [(0,'Z'),(180,'Z'),(90,'X'),(90,'Y')]:
            p0,p1,edge=through(t,a,mask=mask)
            mean={'Z':h*v*cos(radians(t)), 'Y':-h*v*sin(radians(t)), 'X':(h*h-v*v)/2}[a]
            close(p0+p1,(h*h+v*v)/2)
            close(p0-p1,mean)
            print('| %.2f,%.2f'%(p0,p1),end=' ')
        print('| %.2f,%.2f'%through(0,'Z',mask=mask,has_bd=False)[:2])
    for t in range(361):
        for a in axes:
            p,r,e=through(t,a,err=(0,0,0,0,-pi/4,0))
            close(e,math.sin(pi/8)**2);close(p/(p+r),model(t,a,1))
    print('PASS | Common middle retardance 3pi/4 leaves conditional probabilities ideal. Side fraction %.8f'%math.sin(pi/8)**2)
    # A rectangular stress sample only. Retardance offsets refer to the three shared optical elements.
    for angle,rd in [(.1,0),(0,2*pi/100),(.1,2*pi/100)]:
        worst=leak=0
        for d in itertools.product((-1,1),repeat=6):
            err=tuple(u*mag for u,mag in zip(d,[angle]*3+[rd]*3))
            for t in range(0,360,45):
                for a in axes:
                    p,r,e=through(t,a,err=err)
                    worst=max(worst,abs(p/(p+r)-model(t,a,1)))
                    leak=max(e,leak)
        print('corners: +/- %.1f deg, +/- %.6f rad | conditional peak %.8f | peak side %.8f'%(angle,rd,worst,leak))
    # Spectral-blind pilot counterexample. Two equally weighted spectral wings have opposite shifts.
    a=math.acos(.90)
    v=sum(through(0,'Z',err=(0,math.degrees(t)/4,0,0,0,0))[0] for t in (-a,a))/2
    close(v,.95)
    print('PASS | perfect centre pilot, two spectral components of opposite phase deviation -> p0 %.2f'%v)
if __name__=='__main__':
    if '--table' in sys.argv:print(settings(),end='')
    else:
        need(settings()==(R/'Winkel.csv').read_text(),'Winkel')
        test()
