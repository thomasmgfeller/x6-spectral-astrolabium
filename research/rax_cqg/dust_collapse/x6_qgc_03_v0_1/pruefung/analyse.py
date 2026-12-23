"""Eight analyser orientations. Jones and real-vector calculations are separate."""
from math import cos,sin,pi,radians,sqrt,hypot
from itertools import product
from pathlib import Path
import csv,sys,io,random
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))
from quelle.optik import wave
QW={'Z':(0,0),'Y':(-45,0),'X':(-45,-22.5)}
X,Y,Z=(1.,0.,0.),(0.,1.,0.),(0.,0.,1.)
def check(ok,msg):
    if not ok:raise ArithmeticError(msg)
def near(a,b,t=3e-12):check(abs(a-b)<=t,(a,b))
def dot(a,b):return sum(i*j for i,j in zip(a,b,strict=True))
def cross(a,b):
    x,y,z=a;u,v,w=b
    return y*w-z*v,z*u-x*w,x*v-y*u
def mul(s,v):return tuple(s*x for x in v)
def add(*vs):return tuple(map(sum,zip(*vs,strict=True)))
def sub(x,y):return add(x,mul(-1,y))
def unit(a):return (sin(a),0.,cos(a))
def angles(axis):
    b,a=QW[axis]
    for r in (1,-1):
        for k in range(4):
            s=(-1)**k
            yield (b+45*(1-r),a+45*k,r,s,s*r if axis=='Y' else s)
def analytic(axis,q,w,dq,dw):
    b,a=map(radians,QW[axis])
    n=unit(2*(b+dq));m=unit(4*(a+dw))
    d=sin(w/2)**2
    if axis=='Y':return mul(-d*sin(q),cross(n,m))
    proj=mul(dot(n,m),n)
    return mul(d,add(proj,mul(cos(q),sub(m,proj))))
def direct(axis,q,w,dq,dw,ns=8):
    # Q02 wave() takes its axis in degrees. Inputs are x+, y+, z+.
    result=[]
    for u in [(2**-.5,2**-.5),(2**-.5,1j*2**-.5),(1,0)]:
        val=0
        for b,a,r,s,chi in list(angles(axis))[:ns]:
            z=wave(wave(u,b+dq*180/pi,q),a+dw*180/pi,w)
            val+=chi*(abs(z[0])**2-abs(z[1])**2)
        result.append(val/ns)
    return tuple(result)
def table():
    b=io.StringIO()
    w=csv.writer(b,lineterminator='\n')
    w.writerow(['mask','axis','phi_deg','prep_deg','Qa_deg','Wa_deg','r','s','weight','factor_CK','state'])
    for mask,axis,sign in [('O','Y',-1),('H','X',1),('V','X',-1)]:
        for beta,a,r,s,c in angles(axis):
            w.writerow([mask,axis,90,22.5,beta,a,r,s,c,c*sign,'NOT_READY'])
    return b.getvalue()
def maxerr(l,a,j):
    # common axis offsets up to a, additional nonrepeatability per plate up to j, both in degrees
    th=radians(a)
    c=sin(pi/l)**2
    ex=c+2*sin(th)+1-cos(6*th)+sin(2*pi/l)*sin(6*th)
    ey=1-(1-c)*cos(2*pi/l)*cos(6*th)
    return (ex+8*radians(j))/2,(ey+8*radians(j))/2
def run():
    check(table()==(ROOT/'Stellungen.csv').read_text(),'table')
    rng=random.Random(362302)
    for axis in QW:
        good=[]
        for mask in range(1,256):
            for r in (0,1):
                coeff=[((-1)**k)*((mask>>(4*r+k))&1) for k in range(4)]
                if sum(coeff) or coeff[0]!=coeff[2] or coeff[1]!=coeff[3]:break
            else:
                if mask.bit_count() and mask%16==mask>>4:good.append(mask)
        check(good==[255],good)
        for i in range(512):
            z=[rng.uniform(-pi,pi) for _ in range(4)]
            v=analytic(axis,*z)
            near(hypot(*sub(v,direct(axis,*z))),0)
            check(hypot(*v)<=1+1e-13,'norm')
            near(dot(analytic('X',*z),analytic('Y',*z)),0)
            near(dot(analytic('Z',*z),analytic('Y',*z)),0)
    print('PASS | Jones versus vector calculation, 1536 tests. Full eight-cell balance unique under specified constraints.')
    for a,v in [('X',mul(-1,X)),('Y',mul(-1,Y)),('Z',Z)]:
        near(hypot(*sub(v,direct(a,pi/2,pi,0,0))),0)
        print(a,'physical projection',tuple(round(i) for i in v))
    print('L | worst absolute probability error (percentage points) on sampled retardance corners, nominal axes')
    for l in (100,200,300):
        print(l,end=' ')
        for ns in (1,4,8):
            err=0.
            for axis,k,j in product(QW,(-1,1),(-1,1)):
                ideal=analytic(axis,pi/2,pi,0,0)
                v=direct(axis,pi/2+2*pi*k/l,pi+2*pi*j/l,0,0,ns)
                err=max(err,hypot(*sub(v,ideal))/2)
            print('%d: %.7f'%(ns,100*err),end='  ')
        print()
    print('L | common offset deg | extra residual deg | X/Z bound pp | Y bound pp')
    for l,a,j in [(100,.1,.1),(300,.1,.1),(300,.05,.05),(300,.05,.01),(300,0,0),(100,0,0)]:
        b=maxerr(l,a,j)
        for axis,i,k,p,t in product(QW,(-1,1),(-1,1),(-1,1),(-1,1)):
            v=direct(axis,pi/2+i*2*pi/l,pi+k*2*pi/l,radians(p*a),radians(t*a))
            e=hypot(*sub(v,analytic(axis,pi/2,pi,0,0)))/2
            check(e<=b[axis=='Y']+1e-14,'bound')
        print('%d %.3f %.3f %.7f %.7f'%(l,a,j,b[0]*100,b[1]*100))
if __name__=='__main__':
    if '--csv' in sys.argv:sys.stdout.write(table())
    else:run()
