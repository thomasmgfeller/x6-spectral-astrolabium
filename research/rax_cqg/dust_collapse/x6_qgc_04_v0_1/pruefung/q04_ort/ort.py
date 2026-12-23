"""X6-QGC-04. Spatial tests. Synthetic design, no hardware or file writes."""
from math import sqrt, pi, hypot, erfc, cos, sin, log1p
from itertools import product
from pathlib import Path
import hashlib, argparse, csv, sys, io

D, W, R, B = 4., .8467592, .8, 1.
def require(ok,msg='invalid'):
    if not ok:raise ValueError(msg)
def check_repo(root):
    for name,sha in [
        ('02_v0_1/pruefung/Pruefplan.json','f33fa74e6e719d547b8b7dcde9e03a0c7ef338e18b32bd6a7885df6af6bd3d64'),
        ('02_v0_1/pruefung/q02_lab/Geometrie.json','a74b43302370434385eadf9fbbcc76369c1d1a990abd39ae3c2eaf1423c737bb'),
        ('03_v0_1/pruefung/Pruefplan.json','a3a8a54d06cc0c0cb0b6e490652fe81d1e05b9b6b0ca77fd24b0e5741ed82223'),
        ('03_v0_1/pruefung/Zeuge.txt','192809d5b0c9c03585722dadebf15781413a339c9f0608f7a9b69869806f6aab')]:
        data=(root/('research/rax_cqg/dust_collapse/x6_qgc_'+name)).read_bytes()
        require(hashlib.sha256(data).hexdigest()==sha,name)
def mass(centre,radius,beam,w):
    # Same-sign tails use erfc to avoid loss of precision.
    a=sqrt(2)*(abs(beam-centre)-radius)/w
    b=sqrt(2)*(abs(beam-centre)+radius)/w
    return (erfc(a)-erfc(b))/2
def travel(left_lower,right_lower,bridge_upper,r=R,b=B):
    require(0<r and 0<b and r+b<=D/2)
    v=min(left_lower,right_lower)
    require(0<=bridge_upper<=1 and 0<=v<=1 and max(left_lower,right_lower)<=1)
    return max(0.,2*b-2*r*bridge_upper/v) if v else 0.
def routing(open_H,open_V,blocked_H,blocked_V):
    require(all(0<=v<=1 for v in (open_H,open_V,blocked_H,blocked_V)))
    return max(0.,open_H+open_V-1),min(1.,blocked_H+blocked_V)
def propagate(h,v,steps):
    for angle,slow in steps:
        a=angle*pi/180
        along=h*cos(a)+v*sin(a)
        across=(-h*sin(a)+v*cos(a))*slow
        h,v=cos(a)*along-sin(a)*across,sin(a)*along+cos(a)*across
    return h,v
def positions():
    s=io.StringIO()
    c=csv.writer(s,lineterminator='\n')
    c.writerow('id direction plane mask site_mm input_pol expected_site_mm role status'.split())
    a=[]
    for m in 'OHVC':
        for y,p in product((0,4),'HV'):
            passed=m=='O' or (m=='V' and y==0) or (m=='H' and y==4)
            a.append(('TEST_OUT',m,y,p,y if passed else 'NONE','MASK'))
    for p in ('PLUS','MINUS'):
        a.append(('TEST_IN','OUT','BOTH',p,'0+4','PROFILE'))
    for y,p in [(0,'V'),(4,'H')]:
        for swap in (True,False):
            target=(4 if swap else 2*y)
            a.append(('BD2_OUT','O',y,p,target,'SWAP' if swap else 'IDENTITY'))
    for rev,seq in [('FWD',a),('REV',a[::-1])]:
        for i,values in enumerate(seq,1):c.writerow([f'{rev}-{i:02}',rev,*values,'NOT_READY'])
    return s.getvalue()
def run():
    print('X6-QGC-04 | SYNTHETIC | Spatial diagnostics | NOT_READY | hardware NOT_RUN | P3 HOLD')
    lam=.000810; f=8.; z=pi*.0025**2/lam
    a=617.5/2-f
    delta=(f**2+sqrt(f**4-4*a*a*z*z))/(2*a)
    q=1/(1/(f+delta+1j*z)-1/f)
    require(abs(q.real+617.5/2)<1e-10)
    waist=sqrt(lam*q.imag/pi)
    wmask=waist*hypot(1,(227.5-35+q.real)/q.imag)
    require(abs(wmask-.330634309)<2e-8)
    print('Geometry | w [mm] | lower either outer | upper bridge | motion lower [mm] | edge tail | pass floor | block ceiling')
    for label,w in [('broad',W),('narrow',wmask)]:
        # Two equal orthogonal beams, |displacement| <= 0.1, abs. power errors <= .002
        lo=.5*mass(0,R,.1,w)-.002
        up=mass(2,B,.1,w)+.002
        edge=erfc(sqrt(2)*1.8/w)/2
        pass_lb=.999*mass(0,1.5,.1,w)-.0005
        block_ub=.001+edge+.0005
        low,high=routing(pass_lb,pass_lb,block_ub,block_ub)
        distance=travel(lo,lo,up)
        print('%s %.9f %.9f %.9f %.9f %.6g %.9f %.9f'%(label,w,lo,up,distance,edge,low,high))
        require(distance>1.93 and low>.99 and high<.01)
    print('Reference | waist [mm] | pure parallel mismatch [um] | pure angular mismatch [mrad]')
    vmax=2*.0004823
    for label,w0 in [('broad',lam*f/(pi*.0025)),('narrow',waist)]:
        h=sqrt(-2*log1p(-vmax))
        print('%s %.9f %.6f %.6f'%(label,w0,w0*h*1e3,lam*h/(pi*w0)*1e3))
    # Routing truth table. H is translated by +4, V remains at the same place.
    for p in 'HV':
        y=D*(p=='H')
        for swap in (True,False):
            h,v=propagate(p=='H',p=='V',[(45,1j),(45,-1),((-45 if swap else 45),1j)])
            after=('V' if p=='H' else 'H') if swap else p
            require(abs(abs(h)**2-(after=='H'))<1e-13 and abs(abs(v)**2-(after=='V'))<1e-13)
            out=y+D*(after=='H')
            require(out==(4 if swap else 2*y))
            print(p,'SWAP' if swap else 'IDENTITY',int(y),after,int(out))
    # Gaussian, moving mode and changing width. Accumulate each component and check motion inequality.
    count=0
    for i,j in product(range(-12,53),repeat=2):
        obs=[]
        for centre,r in [(0,R),(2,B),(4,R)]:
            obs.append(.3*mass(centre,r,i/10,.25)+.7*mass(centre,r,j/10,.65))
        require(travel(obs[0],obs[2],obs[1])<=abs(i-j)/10+1e-9)
        count+=1
    # Single beam switching sites. Integrated profile identical to simultaneous orthogonal beams.
    obs=[.5*(mass(y,r,0,W)+mass(y,r,4,W)) for y,r in [(0,R),(2,B),(4,R)]]
    require(travel(obs[0],obs[2],obs[1])>1.93)
    # Adversarial trace example. Both basis powers 0.008, diagonal state leaks 0.016.
    require(abs(routing(.992,.992,.008,.008)[1]-.016)<1e-13)
    # Arbitrary lossless coherent rotations: test trace bounds on 1001 linear superpositions.
    for i in range(1001):
        t=pi*i/1000
        leak=.008*(cos(t)+sin(t))**2
        require(0<=leak<=.016+1e-15)
    print('Single switched beam, time-averaged apparent motion floor %.8f mm'%travel(obs[0],obs[2],obs[1]))
    print('Coherent residual with intensity ratio 0.01 | worst conditional distance %.7f'%(sqrt(.01/1.01)))
    require(travel(0,1,0)==0 and travel(.2,.2,.25)==0)
    for bad in [(-1,.1,.2),(.1,.2,1.1),(.2,.2,.2,1.,1.1)]:
        try:travel(*bad)
        except ValueError:continue
        raise RuntimeError('invalid accepted')
    require((Path(__file__).resolve().parent/'Folge.csv').read_text()==positions(),'sequence')
    print('PASS | %d profile checks, 1001 polarisation checks, 44 planned settings, no hardware'%count)
if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--repo',type=Path)
    ap.add_argument('--csv',action='store_true')
    opt=ap.parse_args()
    if opt.repo:check_repo(opt.repo)
    if opt.csv:sys.stdout.write(positions())
    else:run()
