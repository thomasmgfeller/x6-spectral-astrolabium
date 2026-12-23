"""M2 reserves two diagnostic planes in M1. No orders, no device interface."""
from pathlib import Path
import sys,math,csv,io,json
from math import pi,sqrt,hypot,erfc
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))
from q04_mechanik import mechanik as m
from q04_ort import ort

def check(t,x):
    if not t:raise ArithmeticError(x)
def layout(extra=37.5):
    result={}
    for key,(x,y,l,h) in m.M.items():
        if key=='Test':
            result['T0']=[x,2,35,50]
        if key=='Tap':
            result['D']=[x+extra,4,35,50]
        result[key]=[x+extra*((x>=227.5)+(x>=440)),y,l,h]
    return result
G=layout()
L=m.lengths(G)[0]
q=m.qin(m.roots(L)[1])
def beam(x):
    v=q+x-G['IN'][0]
    return m.radius(v),1/(1/v).real if abs(v.real)>1e-10 else math.inf
def bound(name,sites,z=.000814):
    # Uniform planning assumption for BOTH axes: w0 in .10 ... .115, reduced distance plus 10.
    x,y,l,h=G[name]
    distance=abs(x-G['IN'][0]+q.real)+l/2+10
    r=max(hypot(w,z*distance/(pi*w)) for w in (.100,.115))
    return sites+.2+6*r,r
def table():
    out=io.StringIO();w=csv.writer(out,lineterminator='\n')
    w.writerow('station x_mm y_mm width_x_mm width_y_mm beam_z_mm release'.split())
    for key,rect in G.items():w.writerow([key,*rect,75,'HOLD'])
    return out.getvalue()
def run():
    check((ROOT/'M2.csv').read_text()==table(),'layout')
    gaps=[(m.gap(v,G[k]),a,k) for a,v in G.items() for k in G if a<k]
    check(len(gaps)==171 and min(gaps)[0]>=2.5,'gap')
    check(min(m.gap(v,layout(37.49)[k]) for a,v in layout(37.49).items() for k in G if a<k)<2.5,'necessity in family')
    dims=[max(v[j]+v[j+2]/2 for v in G.values())-min(v[j]-v[j+2]/2 for v in G.values()) for j in (0,1)]
    check(dims==[762.5,195] and m.lengths(G)==[692.5,692.5,542.5],'size')
    print('X6-QGC-04 | M2 | DESIGN_ONLY | 19 fields | 171 planar pairs | minimum gap %.1f mm'%min(gaps)[0])
    print('dx dy',dims,'| axial spans O0 O1 REF',m.lengths(G))
    print('d %.9f mm | waist x %.6f | w0 %.9f mm | Z %.9f mm | divergence %.9f mrad'%(m.roots(L)[1],G['IN'][0]-q.real,m.radius(1j*q.imag),q.imag,1000*m.LAM/(pi*m.radius(1j*q.imag))))
    check(abs(G['IN'][0]-q.real-381.25)<1e-7,'waist')
    print('station | x | w | R | nominal width | conditional width incl allowance | w_max in field')
    for key,sites in [('BD1',4),('T0',4),('Test',4),('Q+',4),('Wt',4),('Q-',4),('BD2',8),('D',8),('Tap',0),('Wmix',0),('Qa',0),('Wa',0),('PBS',0)]:
        x=G[key][0]
        print('%s %.2f %.9f %.7f %.8f %.8f %.8f'%(key,x,*beam(x),m.width(q,G[key],sites),*bound(key,sites)))
    check(bound('BD2',8)[0]<10,'BD2')
    check(bound('D',8)[0]<11,'guard')
    print('If sides not stopped: full Tap %.8f mm'%bound('Tap',8)[0])
    h=bound('D',8)[1]
    check(3*h+.1<2,'D intake')
    print('D half opening 2.0 | clearance to nearest 3w envelope %.7f mm | 1-D ideal Gaussian tail at 1.9 mm %.4g'%(2-.1-3*h,erfc(sqrt(2)*1.9/h)))
    # Axial separation and typical 30 mm perturbation, no refractive-index inference.
    d=m.roots(L)[1]
    for path in [L,L-30,L-150]:
        print('Effective path %.1f | unchanged output, coupled %.9f'%(path,m.eta(m.through(q,path,m.F,m.F+d))))
    fr,sr=m.independent(q+L-150)
    print('REF independent ideal f %.9f mm | spacing %.9f mm | transmission %.9f'%(fr,sr,m.eta(m.through(q,L-150,fr,sr))))
    m.near(m.eta(m.through(q,L-150,fr,sr)),1)
    print('99 percent axial-only error %.6f mm'%(2*q.imag*sqrt(1/.99-1)))
    r=beam(G['Test'][0])[0]
    for w in (r,.35):
        lower=ort.mass(0,.8,.1,w)/2-.002
        upper=ort.mass(2,1,.1,w)+.002
        print('Mask w %.9f | outer floor %.9f | bridge ceiling %.9f | travel floor %.9f mm'%(w,lower,upper,ort.travel(lower,lower,upper)))
    m.near(beam(515)[0],.340618022429048)
    # Air-equivalent uncoupled design for the signal arms at fixed fibre offsets.
    print('PASS | required independent containment, real ABCD, fixture volumes and port mapping remain OPEN')
if __name__=='__main__':
    if '--csv' in sys.argv:sys.stdout.write(table())
    else:run()
