#!/usr/bin/env python3
"""MTP-P0. Rechenprüfung an den Entwurfsdaten, kein Kontakt zu Geräten."""
import argparse
import ast
import cmath
import csv
import hashlib
import itertools
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parent
Q = ROOT / 'quellen'
QSHA = '871ac4d03bb6e292f2db80b9d5a2843a2cbfab2669393d75809cccd5636e2a7d'

def check(ok, why):
    if not ok:
        raise ValueError(why)

def near(a, b):
    check(abs(a-b) < 1e-10, (a, b))

def read(f):
    return json.loads((Q/f).read_bytes())

def sources(repo):
    sha = lambda f: hashlib.sha256(f.read_bytes()).hexdigest()
    check(sha(Q/'Quellen.json') == QSHA, 'Quellenverzeichnis')
    items = read('Quellen.json')
    for n, ref in items['files'].items():
        check(sha(Q/n) == ref['sha256'], n)
        if repo:
            check(sha(repo/ref['path']) == ref['sha256'], ref['path'])
    return items['commit'], len(items['files'])

def geometry():
    spec = read('eingaben.json')
    data = {d['id']: d for d in spec['components']}
    with (Q/'koordinaten.csv').open(encoding='utf-8', newline='') as f:
        csvrows = list(csv.DictReader(f))
    check(len(csvrows) == len(data) == 35, 'Bezugsstellen')
    coords = {d['id']: tuple(float(d[x+'_mm']) for x in 'xyz') for d in csvrows}
    check(set(coords) == set(data) and len(set(coords.values())) == 35, 'Koordinaten')
    w, h = spec['coordinate_system']['board_mm']
    for key,(x,y,z) in coords.items():
        check(tuple(data[key][k+'_mm'] for k in 'xyz') == (x,y,z), key)
        check(data[key]['measurement'] == 'NOT_RUN', key)
        check(0 < x < w and 0 < y < h and z == spec['coordinate_system']['beam_height_mm'], key)
    check(spec['gates']['collection_ABCD']=='OPEN', 'Relaisstatus')
    check('k==="crystal"?40:k==="source"?36:26' in (Q/'layout.cjs.txt').read_text(), 'Symbolbreiten')
    def distance(a,b):
        return math.dist(coords[a], coords[b])
    def segment(keys,axis,sign):
        ids=keys.split()
        ds=[]
        for i,j in zip(ids, ids[1:]):
            d=(coords[j][axis]-coords[i][axis])*sign
            check(d>0, (i,j))
            near(d,distance(i,j))
            ds.append(d)
        return ds
    plus_A = segment('PBS0 DM L1A FA QA HA PA L2A+ FC_A+',0,-1)
    minus_A = segment('PA L2A- FC_A-',1,-1)
    plus_B = segment('PBS0 DB L1B FB QB HB PB L2B+ FC_B+',1,-1)
    minus_B = segment('PB L2B- FC_B-',0,1)
    # Vektorreflexion an den in der Datei angegebenen Trennflächen
    for u,v,z in [('DM','PA','FC_A-'),('DB','PB','FC_B-'),('MP2','DM','PBS0'),
                  ('PBS0','DB','BD1'),('PBS0','M1','M2'),('M1','M2','PBS0')]:
        a=math.radians(data[v]['surface_normal_azimuth_deg'])
        normal=math.cos(a),math.sin(a)
        inc=tuple((coords[v][i]-coords[u][i])/distance(u,v) for i in range(2))
        dot=sum(p*q for p,q in zip(inc,normal))
        for i in range(2):
            near(inc[i]-2*dot*normal[i],(coords[z][i]-coords[v][i])/distance(v,z))
    for tail, folded in [(plus_A,minus_A),(plus_B,minus_B)]:
        near(tail[-2],folded[0])
        near(tail[-1],folded[1])
    col = spec['collection']
    f,g = col['f1_mm'],col['f2_mm']
    glass = col['pbs_mm']*(1-1/col['n_pbs'])
    for branch in (plus_A,plus_B):
        near(sum(branch[2:-1])-glass, f+g)
        near(branch[-1],g)
    # Wenn PA in einer Alternativanordnung entfällt, d12 muss neu geprüft werden.
    x_without_pa = coords['L1A'][0] - f - g
    near(x_without_pa-coords['L2A+'][0],glass)
    # Direkte Insertion vor QA/QB. Abgezogen werden nur die halben
    # Symbolbreiten der zwei Nachbarn aus layout.cjs, keine realen Abmessungen.
    gaps = {k: distance('F'+k,'Q'+k)-26 for k in 'AB'}
    check(gaps['A']==24 and gaps['B']==14, 'Zwischenräume')
    # Zwei benachbarte Module für die Leitung zum Westrand. Die Adapter
    # dürfen hier nur als zentrierte 70 x 40 Szenariorechtecke auftreten.
    mounts={d['id']: d['dimensions_mm'] for d in read('Bauteile.json')}
    a,b,_=mounts['H01']
    length,width,_=mounts['H05']
    start,stop=coords['FA'][0],coords['PA'][0]
    path=['FA','QA','HA','HB','PA']
    span=start-stop
    # Maximiere die kleinste der vier Kantenlücken für vorgegebene
    # zentrierte, achsparallele Rechtecke in einer gemeinsamen Ebene.
    def fit(widths):
        minimum = [(left+right)/2 for left,right in zip(widths,widths[1:])]
        slack = span-sum(minimum)
        result={'Mindestspanne_mm':sum(minimum),'Rest_mm':slack}
        if slack>=0:
            x=[start]
            for gap in minimum:
                x.append(x[-1]-gap-slack/4)
            near(x[-1], stop)
            result.update(Luecke_mm=slack/4, X_mm=dict(zip(path,x)))
        return result
    options={'Symbole_26':fit([26]*5), 'H01_quer':fit([b]*5),
             'H01_parallel':fit([a]*5), 'H01_nur_Platten_quer':fit([a,b,b,b,a])}
    layouts=[fit(q) for q in itertools.product((a,b),repeat=5)]
    valid=[t for t in layouts if t['Rest_mm']>0]
    # Bei festem FA und PA sowie drei neuen 26-mm-Positionen ist x_HA
    # mindestens 272 mm. Bei Berührung genügt QA=320 mm, HB=246 mm.
    xha=stop+2*26
    near(xha-coords['HA'][0],2)
    check(coords['QA'][0]-xha>=26 and start-coords['QA'][0]>=26,'Grenzlage')
    check(len(valid)==3,'H01 Orientierung')
    # Neue Anordnung in A. Test gegen alle 31 Reservierungen der Zeichnung.
    # Die vier FC-Punkte gehören zu den L2-Baugruppen und zählen nicht doppelt.
    xy = {i:(x,y) for i,(x,y,_) in coords.items() if data[i]['kind']!='fiber'}
    pad = {i: {'crystal':40,'source':36}.get(data[i]['kind'],26) for i in xy}
    def clash(u,v,p,wx,wy):
        return (abs(p[u][0]-p[v][0])<(wx[u]+wx[v])/2 and
                abs(p[u][1]-p[v][1])<(wy[u]+wy[v])/2)
    pairs=list(itertools.combinations(xy,2))
    check(len(pairs)==465 and not any(clash(u,v,xy,pad,pad) for u,v in pairs),'Layout')
    proposal=xy.copy()
    for i,x in options['H01_quer']['X_mm'].items():
        proposal[i]=(x,coords['FA'][1])
    check(not any(clash(u,v,proposal,pad,pad) for u,v in pairs),'Symbolvorschlag')
    # Lokaler H01-Test mit zwei zusätzlichen hypothetischen H05-Sockeln.
    pa_clearance = {i:distance('PA','L2A'+i)-(length+edge)/2
                    for i,edge in [('+',b),('-',a)]}
    near(pa_clearance['+']-pa_clearance['-'],(a-b)/2)
    # Grenze des zentrierten H01-Szenarios, getrennt von echten Haltern.
    old=read('Kollisionspruefung.json')
    du=distance('MP2','O04')
    dv=distance('O04','DM')
    near(b-dv,old['nominal_overlap_mm'])
    near(b-dv+10,old['worst_case_overlap_mm'])
    near(du+dv,2*b)
    core=('MP2','DB','L1B')
    min_hits=99
    for widths in itertools.product((a,b),repeat=3):
        wx=dict(zip(core,widths))
        wy={i:a+b-wx[i] for i in core}
        hits=sum(clash(u,v,xy,wx,wy) for u,v in itertools.combinations(core,2))
        min_hits=min(min_hits,hits)
    check(min_hits==1,'Dreiergruppe')
    # Geometrische Kabelachse. Kein angenommener Mindestbiegeradius.
    sx,sy,_=coords['FC_A-']
    lead = length/2-g
    keep=[i for i,(x,y) in xy.items() if x-pad[i]/2<sx and y-pad[i]/2<sy-lead]
    check(not keep, ('SW-Rechteck',keep))
    return dict(Flaeche_mm=[w,h],Hoehe_mm=coords['PA'][2],Anzahl=len(coords),
                PBS0_bis_FC_A_mm=sum(plus_A),PBS0_bis_FC_B_mm=sum(plus_B),
                PA_bis_FC_A_mm=sum(minus_A),PB_bis_FC_B_mm=sum(minus_B),
                L1_bis_L2_geometrisch_mm=sum(plus_A[2:-1]),
                L1_bis_L2_reduziert_mm=f+g,ohne_PA_Korrektur_mm=glass,
                ohne_PA_X_L2A_mm=x_without_pa,ohne_PA_X_FC_A_mm=x_without_pa-g,
                ohne_PA_bei_unveraendertem_d12_C_pro_mm=glass/(f*g),
                Symbolraum_F_bis_Q_mm=gaps,Statik_Freiheitsgrad_mm=span,
                HA_X_min_26_mm=xha,HB_X_zu_HA_min_26_mm=stop+26,
                Varianten=options,H01_A_lokal_positive_Spielraume_von_32=len(valid),
                H01_H05_Planluecken_PA_mm=pa_clearance,Symbolpaare_geprueft_je_Layout=len(pairs),
                DM_O04_H01_Ueberlapp_mm=b-dv,O04_Y_bei_Doppelberuehrung_mm=coords['MP2'][1]+b,
                MP2_DB_L1B_min_Kollisionen_bei_Achsentausch=min_hits,
                DB_L1B_Ueberlapp_bei_X35_mm=a-distance('DB','L1B'),
                FC_A_plus_bis_Westen_mm=coords['FC_A+'][0],
                FC_A_minus_bis_Sueden_mm=sy,FC_A_minus_X_mm=sx,
                H05_A_bis_Rand_ab_FC_mm=lead,FC_A_minus_Westroute_obere_Schranke_mm=sx+sy,
                Status='TEILPRUEFUNG_2D_KEINE_MONTAGEFREIGABE')


def equipment():
    rows=read('BOM_und_RFQ_Daten.json')['bom']
    bom={d['id']:d for d in rows}
    counts={k:sum(d['status']==k for d in rows) for k in ('HOLD','OPEN','VERIFIED')}
    check(len(bom)==len(rows)==83 and counts==dict(HOLD=51,OPEN=32,VERIFIED=0),'RFQ')
    det=read('Referenzvertrag.json')
    check(det['hardware_status']=='NOT_RUN' and det['channel_map']==['A+','A-','B+','B-'],'Kanäle')
    def item(k,n,s):
        d=bom[k]
        check(d['quantity']==n and d['status']==s and d['hardware_status']=='NOT_RUN',k)
        return d
    for i,k in enumerate(det['channel_map']):
        f=item('FIB-'+k,1,'OPEN')
        l=item('COUP-'+k,1,'HOLD')
        check(f['layout_ids']==['FC_'+k] and '2 m, FC/PC beidseitig; SM bei 810 nm' in f['requirement'],k)
        check(l['layout_ids']==['L2'+k] and 'f 8 mm' in l['requirement'],k)
        check(k in item('DET-'+str(i),1,'HOLD')['component'],k)
        check(k in item('CAB-'+str(i),1,'OPEN')['component'],k)
    check('FC/PC' in item('COUP-MNT',4,'HOLD')['requirement'],'MNT')
    check('4 gleichzeitig' in item('TDC-01',1,'HOLD')['requirement'],'Zeitstempel')
    item('ROT-01',2,'HOLD')
    item('ROT-02',6,'HOLD')
    for k in ('A','B'):
        for p,s in [('H','OPEN'),('Q','OPEN'),('P','HOLD')]:
            check(item('ANA-'+p+'-'+k,1,s)['layout_ids']==[p+k],p+k)
        for p in ('LP','BP'):
            check(item('FIL-'+p+'-'+k,1,'HOLD')['layout_ids']==['F'+k],p+k)
    # Nur Datenliterale lesen. Es wird kein Treibercode ausgeführt.
    literals={}
    for block in ast.parse((Q/'drivers.py.txt').read_bytes()).body:
        if isinstance(block,ast.Assign) and len(block.targets)==1:
            name=getattr(block.targets[0],'id',None)
            if name in ('ANGLES','CHANNELS'):
                literals[name]=ast.literal_eval(block.value)
    check(literals['CHANNELS']==[1,2,3,4],'Treiber')
    schedule=set(literals['ANGLES'].values())
    check(schedule==set(itertools.product([0,22.5],[11.25,-11.25])),'CHSH')
    scan=set(itertools.product([k*11.25 for k in range(5)],[0,-22.5]))
    check(len(scan)==10 and not (scan & schedule),'HB-Profil')
    pol=read('Spezifikation.json')
    allocation=pol['new_allocations']['pump_background_per_channel_upper_s']
    flux=0.003*405e-9/(6.62607015e-34*299792458)
    od=math.log10(flux/allocation)
    scenario=pol['results']['filter_worst_3mW_OD6']
    near(od,scenario['required_od'])
    near(flux*1e-6/scenario['pump_background_upper_s'],1)
    return dict(BOM=counts,Kanalkette=det['channel_map'],Treiberkanaele=literals['CHANNELS'],
                Faserentwurf_je_Kanal_m=2,Asphaeren=4,Fuenfachskoppler=4,
                Plattenprofil_nur_ideale_Winkelpaare=len(scan),davon_im_bestehenden_CHSH_Profil=0,
                OD_gesamte_Sperrkette_Szenario_3mW=od,
                OPL_Aenderung_810nm_pro_Grad_nm=810/360, OPL_810nm_Viertelwelle_nm=810/4,
                Status='BESCHAFFUNG_UND_EINBAU_HOLD')


def jones():
    # Physikalische Ausbreitungsreihenfolge, lokale Basis (H,V).
    def wave(x, theta, retard):
        a=math.radians(theta)
        c,s=math.cos(a),math.sin(a)
        h,v=x
        u,w=c*h+s*v,retard*(c*v-s*h)
        return c*u-s*w,s*u+c*w
    def q(x,theta): return wave(x,theta,1j)
    def h(x,theta): return wave(x,theta,-1)
    def analyser(x,angle,half):
        y=q(x,angle)
        return y if half is None else h(y,half)
    def herald(j,angle,half):
        a=analyser((0,1),angle,half)[j]
        b=-analyser((1,0),angle,half)[j]
        near((abs(a)**2+abs(b)**2)/2,0.5)
        return a,b
    def p(x):
        near(abs(x[0])**2+abs(x[1])**2,1)
        return abs(x[0])**2
    def mixer(x,phi):
        a,b=x[0],x[1]*cmath.exp(1j*phi)
        return (a+b)/math.sqrt(2),(a-b)/math.sqrt(2)
    def path(x,phi):
        z=mixer(x,phi)
        y=mixer(z,-math.pi/2)
        return p(z),p(y)
    def plate(x,phi):
        t=h(q(x,45),math.degrees(phi)/4)
        return p(h(t,0)),p(h(t,-22.5))
    trials=read('P0.json')
    check(trials['observable']=='Z with 0 = +1' and trials['hardware']=='NOT_READY','P0')
    check([d['phi_pi'] for d in trials['trial_set']]==['0','1/4','1/2','3/4','1'],'Phasen')
    # B- bzw. B+ in getrennten Stichproben. Singulett nach den Filtern.
    inputs=[]
    for j in (1,0):
        sign=2*j-1
        x=herald(j,45,0)
        near(x[1]/x[0],sign*1j)
        dual=analyser(x,0,0)
        near(dual[1]/dual[0],sign)
        pol=herald(j,45,None)
        near(pol[1]/pol[0],sign*1j)
        near(p(q(pol,45)),j)
        inverted=analyser(herald(j,45,45),0,0)
        near(inverted[1]/inverted[0],-sign)
        inputs.append((dual,pol))
    # Gegenprobe zu einem scheinbar neutralen Viertelwellenplättchen.
    rev=analyser(herald(1,0,22.5),0,0)
    near(rev[1]/rev[0],-1)
    single=analyser(herald(1,0,0),0,0)
    near(p(single),1)
    near(p(analyser(herald(0,0,0),0,0)),0)
    reference=[]
    for k in range(361):
        phi=math.radians(k)
        z=(1+math.cos(phi))/2
        y=(1-math.sin(phi))/2
        for (dual,pol),target in zip(inputs,[(z,y),(1-z,1-y)]):
            for out in (path(dual,phi),plate(pol,phi)):
                near(out[0],target[0])
                near(out[1],target[1])
        # Separater X-Test am idealen logischen Ausgang der dualen Pfade.
        for dual,_ in inputs:
            near(p(mixer(mixer(dual,phi),0)),0.5)
        near(path(rev,phi)[0],1-z)
        # Einzelport erfordert einen zusätzlichen kohärenten Teiler.
        pair=path(mixer(single,0),phi)
        near(pair[0],z)
        near(pair[1],y)
        # Vergleich beider Matrixspalten mit derselben globalen Phase.
        # HA QA = exp(i(pi/4 - phi/2)) D(pi/2) H D(phi) D(-pi/2)
        factor=cmath.exp(1j*(math.pi/4-phi/2))
        for x in [(1,0),(0,1)]:
            left=h(q(x,45),math.degrees(phi)/4)
            right=mixer((x[0],-1j*x[1]),phi)
            near(left[0],factor*right[0])
            near(left[1],factor*1j*right[1])
        for index in range(2):
            near(sum(path(x,phi)[index] for x in [(1,0),(0,1)])/2,0.5)
            near(sum(plate(x,phi)[index] for x in [(1,0),(0,1)])/2,0.5)
        if k<=180 and k%45==0:
            t=trials['trial_set'][k//45]
            near(z,t['p0_ideal'])
            near(1-z,t['p1_ideal'])
            near(t['p0_mixed'],0.5)
            reference.append(dict(phi_grad=k,p0_Z_Bminus=z,p0_Y_Bminus=y,
                                  p0_Z_Bplus=1-z,p0_Y_Bplus=1-y,p0_gemischt=0.5))
    return dict(P0_Bminus_und_Gegenkontrollen=reference,Phasenproben_mit_Randpunkten=361,
                Polarisationsmatrix_Spalten_je_Winkel=2,
                Status='IDEALMODELL_KEINE_GERAETEVERIFIKATION')


def clean(x):
    if isinstance(x,dict): return {k:clean(v) for k,v in x.items()}
    if isinstance(x,list): return [clean(v) for v in x]
    if isinstance(x,float): return round(x,9) or 0.0
    return x


if __name__ == '__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--repo',type=Path,help='Zusätzlich Quellpfade im Git-Arbeitsbaum prüfen')
    cli.add_argument('--json',action='store_true',help='Neuberechnung auf stdout ausgeben')
    opts=cli.parse_args()
    commit,n=sources(opts.repo)
    result=clean(dict(Commit=commit,Quellen=n,Geometrie=geometry(),Anschluss=equipment(),
                      Jones=jones(),Hardware='NOT_RUN',Freigabe='NOT_READY'))
    if opts.json:
        print(json.dumps(result,indent=2,ensure_ascii=False,allow_nan=False))
    else:
        check(result==json.loads((ROOT/'Anschluss.json').read_bytes()),'Ergebnisvergleich')
        print('Rechenkontrolle bestanden. Hardware NOT_RUN. Freigabe NOT_READY.')
