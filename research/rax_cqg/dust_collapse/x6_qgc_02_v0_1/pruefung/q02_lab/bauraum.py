"""X6-QGC-02. Grundriss, nominale Strahlhüllen und Kontrollen. Kein Gerätezugriff."""
import argparse
import cmath
import hashlib
import itertools
import json
import math
from pathlib import Path

R = Path(__file__).resolve().parent
P = 'experiments/photonic-two-qubit/'
M = 'research/rax_cqg/dust_collapse/x6_qgc_01_v0_1/mtp-p0/'
SOURCE = [
    P+'optics/gaussian-layout-v0.1/eingaben.json',
    P+'mechanics/halter-v0.1/Bauteile.json',
    P+'optics/rfq-bom-v0.1/BOM_und_RFQ_Daten.json',
    P+'hardware/detection-qualification-v0.1/Referenzvertrag.json',
    M+'Messplan.json', M+'p0_lab/Anschluss.json', P+'optics/gaussian-layout-v0.1/layout.cjs'
]

def check(ok, msg):
    if not ok:
        raise ValueError(msg)

def near(a, b):
    check(abs(a-b) < 1e-10, (a,b))

def dump(x):
    return json.dumps(x,ensure_ascii=False,indent=2,allow_nan=False)+'\n'

def extract(root):
    data=[(root/f).read_bytes() for f in SOURCE]
    opt,mech,proc,det,run,lab=map(json.loads,data[:-1])
    check(b'k==="crystal"?40:k==="source"?36:26' in data[-1],'Symbolbreiten')
    fc=next(d for d in opt['components'] if d['id']=='FC_A+')
    rows={d['id']:d for d in proc['bom']}
    ids=['FIB-A+','FIB-A-','FIB-B+','FIB-B-','COUP-MNT','ROT-01','ROT-02',
         'ANA-Q-A','ANA-H-A','DET-0','DET-1','DET-2','DET-3','TDC-01']
    return {
      'commit':'b30d5e5109c87fe5e23d2bcc7ca832f6fcc5546f',
      'sha256':{f:hashlib.sha256(raw).hexdigest() for f,raw in zip(SOURCE,data)},
      'xy_mm':opt['coordinate_system']['board_mm'],
      'reserved_xy_kind':{d['id']:[d['x_mm'],d['y_mm'],d['kind']]
                          for d in opt['components'] if d['kind']!='fiber'},
      'fc_a_plus_mm':[fc[key+'_mm'] for key in 'xyz'],
      'lambda_nm':fc['wavelength_nm'],
      'f_mm':opt['collection']['f2_mm'],
      'mfd_um':opt['collection']['fiber_mfd_um'],
      'rectangles_mm':{d['id']:d['dimensions_mm'][:2] for d in mech if d['id'] in ('H01','H04','H05')},
      'gap_mm':lab['Geometrie']['Varianten']['H01_quer']['Luecke_mm'],
      'cable_requirement':rows['FIB-A+']['requirement'],
      'baseline':{i:[rows[i]['quantity'],rows[i]['status']] for i in ids},
      'before':det['channel_map'],'after':run['channel_map_proposal'],'status':run['status']
    }

def validate(p):
    check(p['status']=='NOT_READY','P0')
    check(p['before']==['A+','A-','B+','B-'],'CHSH')
    check(p['after']==['module port 0','module port 1','B+','B-'],'P0 maps')
    b=p['baseline']
    for c in p['before']:
        check(b['FIB-'+c]==[1,'OPEN'],c)
    check(b['COUP-MNT']==[4,'HOLD'] and b['ROT-01']==[2,'HOLD'] and b['ROT-02']==[6,'HOLD'],'holders')
    check('2 m, FC/PC beidseitig' in p['cable_requirement'],'FC')
    check(p['xy_mm']==[800,600] and p['fc_a_plus_mm'][2]==75,'table')
    check(float(p['lambda_nm'])==810 and p['f_mm']==8 and p['mfd_um']==5,'optics')

# Rechtecke [x,y,Breite in X,Breite in Y], alle Abmessungen in mm.
def clearance(a,b):
    # Negative Werte bedeuten eine Überschneidung in beiden Achsen.
    return max(abs(a[k]-b[k])-(a[k+2]+b[k+2])/2 for k in (0,1))

def frames(rect):
    lo=[min(r[k]-r[k+2]/2 for r in rect.values()) for k in (0,1)]
    hi=[max(r[k]+r[k+2]/2 for r in rect.values()) for k in (0,1)]
    pairs=list(itertools.combinations(rect,2))
    smallest=min(clearance(rect[i],rect[j]) for i,j in pairs)
    return dict(bounds=[lo,hi],size=[hi[i]-lo[i] for i in (0,1)],pairs=len(pairs),
                min_grid_clearance=smallest)

def bd(p,mask=True,pilot=True,extra=False,wide=False,branch=False,d=4):
    pads=p['rectangles_mm']
    L,T=pads['H05']
    clear=p['gap_mm']
    station=[max(pads['H01'])]*2 if wide else pads['H01'][::-1]
    blocks={'IN':(L,T),'O0':(L,T),'BD1':pads['H04'],'BD2':pads['H04']}
    # Austauschplatz bzw. vierter Retarder und Pilotabgriff sind einzeln wählbar.
    chain=['IN','POL','Wprep','BD1']+(['Test'] if mask else [])+['Q+','Wt']
    chain+=['Q+2','W45'] if extra else ['Q-']
    chain+=['BD2']+(['Tap'] if pilot else [])+['Wmix','Qa','Wa','PBS','O0']
    rect={}
    edge=0
    y=0
    for k in chain:
        if k=='BD1': y=d/2
        if k=='BD2': y=d
        w,h=blocks.get(k,station)
        rect[k]=[edge+w/2,y,w,h]
        edge+=w+clear
    step=(station[1]+L)/2+clear
    rect['O1']=[rect['PBS'][0],d+step,T,L]
    if branch:
        check(pilot,'pilot tap')
        rect['REF']=[rect['Tap'][0],d-step,T,L]
    summary=frames(rect)
    near(summary['min_grid_clearance'],clear)
    summary['axial_spans']=[rect['O0'][0]-rect['IN'][0],rect['PBS'][0]-rect['IN'][0]+step]
    return rect,summary

def mzi(p):
    # Vergleichsskizze, achsparallele 50×50-Felder für Ecken und Phasenplätze.
    L,T=p['rectangles_mm']['H05']
    s,t=p['rectangles_mm']['H01']
    gap=p['gap_mm']
    a=s+gap
    x=L+2*gap+t+s/2
    rect={'IN':[L/2,0,L,T],'POL':[L+gap+t/2,0,t,s]}
    for k,i,j in [('C0',0,0),('M0',3,0),('M1',0,3),('C1',3,3),('M2',5,3),('M3',3,5),
                  ('C2',5,5),('mix',1,3),('phi',2,3),('ref1',1,0),('ref2',2,0),
                  ('axis',4,5),('ref3',4,3)]:
        rect[k]=[x+i*a,j*a,s,s]
    off=(s+L)/2+gap
    rect['O0']=[x+5*a+off,5*a,L,T]
    rect['O1']=[x+5*a,5*a+off,T,L]
    summary=frames(rect)
    near(summary['min_grid_clearance'],gap)
    def path(*keys):
        return sum(math.dist(rect[i][:2],rect[j][:2]) for i,j in zip(keys,keys[1:]))
    trials=[path('IN','C0',u,'C1',v,'C2',w)
            for u,v,w in itertools.product(('M0','M1'),('M2','M3'),('O0','O1'))]
    for d in trials: near(d,trials[0])
    summary['axial_spans']=[trials[0]]*2
    return rect,summary

def wave(x,a,r):
    c,s=math.cos(a),math.sin(a)
    u=c*x[0]+s*x[1]
    v=r*(c*x[1]-s*x[0])
    return c*u-s*v,s*u+c*v

def cascade(x,a,compact):
    q=math.pi/4
    out=wave(wave(x,q,1j),a,-1)
    if compact: return wave(out,-q,1j)
    return wave(wave(out,q,1j),q,-1)

def rays(d):
    # Ausgabe je Eingang H / V als (H bei 2d, V bei d) bzw. (H bei d, V bei 0).
    def separate(dx,swap=True):
        return [d,dx] if swap else [d+dx,0]
    check(separate(d)==[d,d] and separate(-d)==[d,-d],'BD orientation')
    check(separate(d,False)==[2*d,0] and separate(-d,False)==[0,0],'swap')
    for k in range(361):
        phi=math.radians(k)
        theta=(phi-math.pi)/4
        for u,v in [(1,0),(0,1)]:
            short=cascade((u,v),theta,True)
            long=cascade((u,v),theta,False)
            # W(45) Q(45) = -i Q(-45). Phase bis auf gemeinsamen Vorfaktor.
            for x,y in zip(short,long): near(-1j*x,y)
            near(short[0],cmath.exp(2j*theta)*v)
            near(short[1],-cmath.exp(-2j*theta)*u)
        for sign in (1,-1):
            y=cascade((math.sqrt(.5),sign*math.sqrt(.5)),theta,True)
            z=wave(y,math.pi/8,-1)
            near(abs(z[0])**2,(1+sign*math.cos(phi))/2)
        # Unnormierte Nutzleistungen, perfekte Maske, beide Basisamplituden gleich gross.
        for h,v in ((1,1),(0,0),(1,0),(0,1)):
            z=wave(cascade((math.sqrt(.5)*h,math.sqrt(.5)*v),theta,True),math.pi/8,-1)
            near(abs(z[0])**2,(h+v+2*h*v*math.cos(phi))/4)
            near(abs(z[1])**2,(h+v-2*h*v*math.cos(phi))/4)
    return {'locations_correct':separate(d),'opposite_BD':separate(-d),
            'without_swap':separate(d,False),'opposite_without_swap':separate(-d,False),
            'leakage_locations':[0,2*d],'angles_including_both_ends':361}

def gaussian(p,rect,summary,d):
    lam=float(p['lambda_nm'])*1e-6
    r=p['mfd_um']*.0005
    w0=p['f_mm']*lam/(math.pi*r)
    zr=math.pi*w0*w0/lam
    w=lambda z:w0*math.hypot(1,z/zr)
    m=rect['Test'][0]-rect['IN'][0]
    end=max(summary['axial_spans'])
    wide=w(end)
    mask=w(m)
    # Die normierte 1D-Randverteilung hat Standardabweichung w/2.
    def tail(delta):
        return math.erfc(math.sqrt(2)*(d/2-delta)/mask)/2
    near(tail(0),math.erfc(d/(math.sqrt(2)*mask))/2)
    near(tail(d/2),.5)
    near(tail(d),1-tail(0))
    check(2*3*wide>d and d+6*wide<15 and 3*d+6*wide>15,'apertures')
    return dict(w0=w0,rayleigh=zr,mask_z=m,mask_w=mask,mask_tail=tail(0),
                mask_amplitude_overlap=math.exp(-d*d/(2*mask*mask)),
                max_w=wide,radius_factor=3,single_diameter=6*wide,common_diameter=d+6*wide,
                three_locations_centered=2*d+6*wide,three_locations_offcenter=3*d+6*wide,
                allowance_if_clear_15=(15-d-6*wide)/2,
                centered_circular_loss_bound_per_plane=math.exp(-18))

def board(p,widths):
    # Ein freies achsparalleles Rechteck darf bis zur ersten Blockkante oder
    # bis zum Plattenrand nach links und unten geschoben werden. An diesen
    # endlich vielen Startpositionen ist die nächsthöhere Blockkante bindend.
    W,H=p['xy_mm']
    keep=[]
    for x,y,k in p['reserved_xy_kind'].values():
        r={'crystal':20,'source':18}.get(k,13)
        keep.append((x-r,y-r,x+r,y+r))
    check(len(keep)==31,'four fibre positions inside the coupling assemblies')
    xs={0}|{r[2] for r in keep}
    ys={0}|{r[3] for r in keep}
    def maxheight(w):
        hs=[0]
        for x,y in itertools.product(xs,ys):
            if x+w>W: continue
            top=min([H]+[b for a,b,v,z in keep if x<v and x+w>a and y<z])
            hs.append(top-y)
        return max(hs)
    limits={str(w):maxheight(w) for w in sorted(set(widths))}
    near(maxheight(495),77)
    near(maxheight(385),177)
    near(maxheight(605),77)
    near(maxheight(680),77)
    near(maxheight(126.5),600)
    return limits

def tidy(x):
    if isinstance(x,float): return float('%.11g'%x)
    if isinstance(x,list): return [tidy(v) for v in x]
    if isinstance(x,dict): return {k:tidy(v) for k,v in x.items()}
    return x

def evaluate(p):
    validate(p)
    d=4
    r,s=bd(p,d=d)
    near(r['Test'][0],227.5)
    near(s['axial_spans'][0],610)
    near(s['axial_spans'][1],617.5)
    # Gleiches Raster mit breiteren Köpfen erzeugt Kollisionen.
    larger={k:[x,y,50,h] if w==35 else [x,y,w,h] for k,(x,y,w,h) in r.items()}
    check(frames(larger)['min_grid_clearance']<0,'fixed grid')
    # Zwei individuelle benachbarte Bügel würden sich in derselben Ebene schneiden.
    check(clearance([0,0,35,50],[0,d,35,50])<0,'selective mounts')
    opt={}
    for key,kw in [('minimal',dict(mask=False,pilot=False)),('with_tap_only',dict(mask=False)),
                   ('with_mask_only',dict(pilot=False)),('with_tap_fibre',dict(branch=True)),
                   ('four_plates',dict(extra=True)),('head_50',dict(wide=True))]:
        opt[key]=bd(p,**kw)[1]
    alter,comp=mzi(p)
    extents=[s['size'],comp['size']]+[v['size'] for v in opt.values()]
    limits=board(p,[n for size in extents for n in size])
    for w,h in extents:
        check(limits[str(w)]<h and limits[str(h)]<w,'onboard')
    start=p['fc_a_plus_mm'][0]+r['IN'][0]-p['f_mm']
    return tidy(dict(unit='mm except angles and fractions',status='DESIGN_ONLY',
            hardware='NOT_RUN',assembly='HOLD',bd_rectangles=r,base=s,variants=opt,
            fixed_centres_50mm=frames(larger),rays=rays(d),beam=gaussian(p,r,s,d),
            routing={'input_direct_length_excluding_gap':start,'remaining_of_2000':2000-start},
            mzi_rectangles=alter,mzi=comp,board_max_height_at_width=limits))

if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--repo',type=Path,help='Originaldateien im Arbeitsbaum prüfen')
    cli.add_argument('--inputs',action='store_true',help='Neue Eingaben aus --repo ausgeben')
    cli.add_argument('--json',action='store_true',help='Neuberechnung ausgeben')
    args=cli.parse_args()
    if args.inputs:
        check(args.repo is not None,'--repo')
        print(dump(extract(args.repo)),end='')
    else:
        p=json.loads((R/'Vorgaben.json').read_bytes())
        if args.repo: check(extract(args.repo)==p,'Quellenstand')
        result=evaluate(p)
        if args.json:
            print(dump(result),end='')
        else:
            check(result==json.loads((R/'Geometrie.json').read_bytes()),'Referenz')
            print('Rechenkontrolle bestanden. Geometrieszenario, Hardware NOT_RUN, Montage HOLD.')
