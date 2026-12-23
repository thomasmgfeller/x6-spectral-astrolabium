"""X6-QGC-04. Mechanical projections and circular Gaussian air-space model."""
from pathlib import Path
from math import sqrt, pi, atan, hypot, dist
from itertools import combinations
from hashlib import sha256
import argparse, csv, io, json

HERE=Path(__file__).resolve().parent
BASE=Path('research/rax_cqg/dust_collapse')
SRC={
 '02/q02_lab/Geometrie.json':'a74b43302370434385eadf9fbbcc76369c1d1a990abd39ae3c2eaf1423c737bb',
 '02/budget.py':'072e0a11e139770d0ccd6e9aa0419e5ce5e18ebb14f21dd1d1cb690bdc71c0be',
 '02/original/original/design_inputs.json':'2f4a42b850cf74887d11ec7226f7afd3eb3c974b3d2b22fcc9c0a9fbd7314928',
 '02/Oeffnung.txt':'63eb3312e65fa50e01cc6ef295c993333b2a72dc7f672aa3d63dd33f751c2faa',
 '02/Geometrie_Zusatz.py':'dc47c8f55c325b73e65a1ec9baab892f9d086469d73ddff83eb59ea9a020b343',
 '03/q03_halter/Lauf.txt':'222dd642a9a0fa1a27cb3c60e0bf8b066702615e5f9cf11a09fb51e5a8caac33',
 '03/q03_halter/halter.py':'9c9364309a5aeba44013267f6e47fbffe35ada676a81bb307f8e66c1c0836b9a'}
G={'IN':[35,0,70,40],'POL':[90,0,35,50],'Wprep':[127.5,0,35,50],
   'BD1':[177.5,2,60,40],'Test':[227.5,2,35,50],'Q+':[265,2,35,50],
   'Wt':[302.5,2,35,50],'Q-':[340,2,35,50],'BD2':[390,4,60,40],
   'Tap':[440,4,35,50],'Wmix':[477.5,4,35,50],'Qa':[515,4,35,50],
   'Wa':[552.5,4,35,50],'PBS':[590,4,35,50],'O0':[645,4,70,40],
   'O1':[590,66.5,40,70]}
G0=dict(G,REF=[440,-58.5,40,70])
M=dict(G0)
M.update({'Q+':[258.75,2,22.5,90],'Wt':[290,2,35,50],'Q-':[321.25,2,22.5,90],
          'Wmix':[477.5,4,30,90],'O0':[652.5,4,70,40]})
LAM=.000810
RF=.0025
ZF=pi*RF*RF/LAM
F=8.
def need(b,reason):
    if not b: raise ValueError(reason)
def near(v,u,eps=2e-10):
    need(abs(v-u)<eps,(v,u))
def originals(repo):
    docs={}
    for k,h in SRC.items():
        n,s=k.split('/',1)
        p=repo/BASE/('x6_qgc_'+n+'_v0_1')/'pruefung'/s
        raw=p.read_bytes()
        need(sha256(raw).hexdigest()==h,k)
        if k.endswith('.json'):docs[k]=json.loads(raw)
    g=docs['02/q02_lab/Geometrie.json']
    need(G==g['bd_rectangles'],'geometry')
    need(g['variants']['with_tap_fibre']['axial_spans']==[610,617.5],'spans')
    a=docs['02/original/original/design_inputs.json']
    near(LAM,a['lambda_d_um']/1000)
    near(RF,a['fiber_mfd_um']/2000)
def gap(a,b):
    return max(abs(a[j]-b[j])-(a[j+2]+b[j+2])/2 for j in (0,1))
def check_geometry(g):
    dims=[max(r[j]+r[j+2]/2 for r in g.values())-min(r[j]-r[j+2]/2 for r in g.values()) for j in (0,1)]
    gaps=[gap(a,b) for a,b in combinations(g.values(),2)]
    need(len(gaps)==136 and min(gaps)>=2.5,'clearance')
    return dims,min(gaps)
def lengths(g):
    x=g['IN'][0]
    return [g['O0'][0]-x]+[g[a][0]-x+dist(g[a][:2],g[b][:2]) for a,b in [('PBS','O1'),('Tap','REF')]]
def layout():
    s=io.StringIO()
    w=csv.writer(s,lineterminator='\n')
    w.writerow(['station','x_mm','y_mm','width_x_mm','width_y_mm','beam_z_mm','release'])
    for k,rect in M.items():w.writerow([k,*rect,75,'HOLD'])
    return s.getvalue()
def lens(q,f=F):
    return 1/(1/q-1/f)
def roots(L,f=F):
    b=L/2-f
    D=f**4-4*b*b*ZF**2
    need(b>0 and D>=0,'positive real branches')
    t=f*f+sqrt(D)
    return 2*b*ZF**2/t,t/(2*b)
def radius(q):
    return sqrt(-LAM/(pi*(1/q).imag))
def qin(d):
    return lens(F+d+1j*ZF)
def eta(q):
    return 4*ZF*q.imag/abs(q+1j*ZF)**2
def through(q,l,f,s):
    return lens(q+l,f)+s
def independent(q):
    a=sqrt(ZF*abs(q)**2/q.imag-ZF**2)
    f=1/(q.real/abs(q)**2+a/(a*a+ZF**2))
    return f,a
def width(q,rect,span):
    u=rect[0]-M['IN'][0]
    return span+6*max(radius(q+u+sign*rect[2]/2) for sign in (-1,1))
def envelope(u):
    return max(hypot(w,.000814*u/(pi*w)) for w in (.09,.10))
def run():
    need(layout()==(HERE/'Layout.csv').read_text(),'layout')
    print('X6-QGC-04 | M1 | DESIGN_ONLY | Montage HOLD | Hardware NOT_RUN | P3 HOLD')
    for k,g in [('QGC-02',G0),('M1',M)]:
        print(k,'dimensions / minimum gap / 136 pairs / axial O0 O1 REF in mm',check_geometry(g),lengths(g))
    need(check_geometry(M)==([687.5,195.0],2.5),'box')
    need(lengths(M)==[617.5,617.5,467.5],'lengths')
    wide=M['Wmix'][:];wide[2]=35
    near(gap(wide,M['REF']),0.)
    near(gap(M['Wmix'],M['REF']),2.5)
    print('Wmix to REF gap, width 35 and 30 respectively',gap(wide,M['REF']),gap(M['Wmix'],M['REF']))
    lo=M['Q-'][0]+M['Q-'][2]/2
    hi=M['BD2'][0]-M['BD2'][2]/2
    print('Empty waist interval x %.2f to %.2f mm'%(lo,hi))
    L,_,LR=lengths(M); X=M['IN'][0]
    near(8+6*radius(qin(0)+L),13.080555,1e-6)
    print('QGC-02 uncorrected global 3w width %.6f mm'%(8+6*radius(qin(0)+L)))
    print('Matched roots at L %.1f mm, ZF %.10f mm'%(L,ZF))
    for label,d in zip(('wide','focus'),roots(L)):
        q=qin(d);Z=q.imag
        near(q.real,-L/2)
        near(through(q,L,F,F+d),1j*ZF)
        near(independent(q+L)[0],F)
        near(independent(q+L)[1],F+d)
        w0=radius(1j*Z)
        print('%s offset %.9f mm | centre x %.6f | Z %.9f | w0 %.9f | half divergence %.9f mrad'%(label,d,X-q.real,Z,w0,1000*LAM/(pi*w0)))
        print('BD1 two sites %.6f | BD2 three sites %.6f | reserve per side %.6f mm'%(width(q,M['BD1'],4),width(q,M['BD2'],8),(10-width(q,M['BD2'],8))/2))
        need((width(q,M['BD2'],8)<10)==(label=='focus'),'aperture')
        print('model eta for axial lengths 617.5, 610, 587.5, 467.5 mm')
        for length in (L,610,L-30,LR):
            e=eta(through(q,length,F,F+d))
            near(e,1/(1+((length-L)/(2*Z))**2))
            print('%.1f %.10f'%(length,e))
        print('99 percent axial-only error %.7f mm'%(2*Z*sqrt(1/.99-1)))
    print('x | w [mm] | R [mm] | Gouy [rad]')
    for x in (147.5,177.5,207.5,227.5,258.75,290,321.25,332.5,343.75,360,390,420,440,477.5,515,552.5,590,652.5):
        a=q+x-X;v=0. if abs(a.real)<1e-9 else a.real
        near(radius(a),w0*hypot(1,v/Z))
        print('%7.2f %.9f %s %+.9f'%(x,radius(a),('%+.9f'%(1/(1/a).real)) if abs(v)>1e-9 else 'infinity',atan(v/Z)))
    print('Input offset perturbation [um] | waist x | w0 [mm]')
    for u in (-6,0,6):
        qp=qin(d+u*.001)
        x=X-qp.real;w=radius(1j*qp.imag)
        need(lo<x<hi and abs(x-343.75)<10 and .09<w<.10,'waist shift')
        print('%+.0f %.8f %.9f'%(u,x,w))
    fr,sr=independent(q+LR)
    near(through(q,LR,fr,sr),1j*ZF)
    print('REF rematch f %.9f mm, spacing %.9f mm, ideal eta %.9f'%(fr,sr,eta(through(q,LR,fr,sr))))
    dc=roots(L-30)[1]
    near(through(qin(dc),L-30,F,F+dc),1j*ZF)
    print('Example reduced total length %.1f offset %.9f mm, Z %.9f mm'%(L-30,dc,qin(dc).imag))
    print('Conditional example: upper wavelength 814 nm, effective waist distance, wmax, width with .1 mm errors')
    for n,u,span in [('BD1',206.25,4),('BD2',86.25,8),("Tap3",106.25,8),("Tap1",106.25,0),("TapFull3",123.75,8),("TapFull1",123.75,0)]:
        A=span+.2+6*envelope(u)
        print('%s %.2f %.9f %.9f'%(n,u,envelope(u),A))
        need((A<=9.8)==(n not in ("Tap3","TapFull3")),n)
    near(width(q,M['BD2'],8),9.369939643,1e-8)
    print('PASS | nominal geometry, roots, reverse coupling and numerical counterexamples only')
if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repo',type=Path)
    parser.add_argument('--csv',action='store_true')
    a=parser.parse_args()
    if a.repo:originals(a.repo)
    if a.csv: print(layout(),end='')
    else:run()
