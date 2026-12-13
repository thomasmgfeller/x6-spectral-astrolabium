"""Offline verification with the Python standard library. Run without -O."""
import argparse
import hashlib
import json
from itertools import product
from math import ceil, floor, isqrt
from original.brueche import inverse_seed
from rand import (HERE,I,Q,FREE,POS,ZERO,DEVICE,K,archive,edges,rel,read,assemble,
                  eval_system,reference,offset,fields,current,fourth_origin,extended_graph,layer,square)

def box(v,digits=12):
    den=10**digits
    return [str(Q(floor(v.l*den),den)),str(Q(ceil(v.h*den),den))]

def sqrt_box(v):
    assert v.l>=0
    scale=10**18
    return I(Q(isqrt(floor(v.l*scale**2)),scale), Q(isqrt(floor(v.h*scale**2))+1,scale))

def independent_rows(y,w,clocks,u):
    d=[19+sum((c*square(y[b]-y[a]) for (a,b),c in edges.items() if b==j),I()) for j in POS]
    for i in clocks:
        val=current(y,w,edges,i,I())
        if i==2:
            val+=K*(u-y[2]+y[0])
        d.append(val)
    return d

def certify(side,kind,drive,seeds,clock_side=None):
    clocks=(*FREE,) if kind.startswith('fixed') else (*FREE,2)
    y=fields(clock_side or side)[0];w=fields(side)[1];u=offset()+drive
    if kind=='fixed_viertel':
        for j in (7,8,9,10): w[j]=w[j]/4
    centre=[I(v) for v in seeds[side+'_'+kind]]
    def evaluate(z):
        return eval_system(*assemble(y,w,z,clocks),clocks,edges,I(),K,u)
    values,jac=evaluate(centre)
    a=inverse_seed(jac)
    s=Q(1,10**6)
    radii=[s]*len(clocks)+[s/(100 if side=='heavy' else 1600)]*len(POS)
    domain=[v+I(-r,r) for v,r in zip(centre,radii,strict=True)]
    _,j=evaluate(domain)
    columns=list(zip(*j))
    def dot(row,col):
        return sum((coef*col[i] for i,coef in row),I())
    ratios=[];images=[]
    for i,row in enumerate(a):
        q=sum((I(int(i==h))-dot(row,col)).mag()*radii[h] for h,col in enumerate(columns))/radii[i]
        ratios.append(q)
        images.append(q+dot(row,values).mag()/radii[i])
    assert max(ratios)<1 and max(images)<1,(side,kind,float(max(ratios)),float(max(images)))
    z=[v+I(-r*e,r*e) for v,r,e in zip(centre,radii,images,strict=True)]
    ys,ws=assemble(y,w,z,clocks)
    direct=independent_rows(ys,ws,clocks,u)
    assert all(a.l<=0<=a.h for a in direct)
    # Central differences are exact for each coordinate of these nominal polynomials.
    mid_y,mid_w=([I(v.mid()) for v in arr] for arr in (y,w))
    nominal_u=I(u.mid())
    _,midjac=eval_system(*assemble(mid_y,mid_w,centre,clocks),clocks,edges,I(),K,nominal_u)
    h=Q(1,1024)
    for n in range(len(centre)):
        p,m=centre.copy(),centre.copy();p[n]+=h;m[n]-=h
        f1=independent_rows(*assemble(mid_y,mid_w,p,clocks),clocks,nominal_u)
        f0=independent_rows(*assemble(mid_y,mid_w,m,clocks),clocks,nominal_u)
        for i,(x,v) in enumerate(zip(f1,f0,strict=True)):
            check=(x-v)/(2*h);assert check.l==check.h==midjac[i][n].l==midjac[i][n].h
    order={ab:ys[ab[1]]-ys[ab[0]] for ab in sorted(rel)}
    wrong=[list(e) for e,v in order.items() if v.h<0]
    gap=I(min(v.l for v in order.values()),min(v.h for v in order.values()))
    assert all(ws[i].l>0 and ws[i].h<1 for i in range(23) if i not in ZERO)
    assert all(ws[i].l==ws[i].h==0 for i in ZERO)
    device=all((ys[b]-ys[a]).mag()<8 for a,b in DEVICE+((15,18),))
    legal=gap.l>0 and device
    if kind!='transfer':assert legal
    window=[(v-ys[3])/(ys[7]-ys[3]) for v in ys]
    inside=[i for i,v in enumerate(window) if v.l>=Q(15,32) and v.h<=Q(17,32)]
    possible=[i for i,v in enumerate(window) if v.h>=Q(15,32) and v.l<=Q(17,32)]
    rec={'Zeilen':len(direct),'Jacobi_Eintraege':len(centre)**2,'q_oben':box(I(max(ratios)))[1],
         'Bildnorm_oben':box(I(max(images)))[1],'kleinste_Uhrluecke':box(gap),'G2':box(current(ys,ws,edges,2,I())),
         'Y2':box(ys[2]),'x':box(ys[2]-ys[0]),'Fenster_sicher':inside,'Fenster_moeglich':possible,
         'Geraet_im_Zweig':device,'kausal_zulaessig':legal,'verletzte_Relationen':wrong,
         'Uhren':[box(v,15) for v in ys],'Gewichte':[box(v,18) for v in ws]}
    return ys,ws,rec

def same_response(y,w):
    past={a for a,b in rel if b==21}|{21}
    t=(7*y[3]+9*y[7])/16
    assert all(t.l>y[i].h for i in past)
    original=current(y,w,edges,2,I())
    record={}
    for n in (2,5):
        new=rel|{(a,b) for a in past for b in range(23,23+n)}
        assert all(i!=j and ((i,k) in new) for i,j in new for h,k in new if j==h)
        def depth(g,i,j):
            return sum((i,v) in g and (v,j) in g for v in range(28))
        assert all(depth(new,a,b)==depth(rel,a,b) for a,b in rel)
        added_edges={(a,b):layer(new,a,b) for a,b in new-rel}
        yy=y+[t]*n;ww=w+[I() for _ in range(n)]
        assert current(yy,ww,edges|added_edges,2,I()).data()==original.data()
        gradients=[]
        for b in range(23,23+n):
            assert current(yy,ww,edges|added_edges,b,I()).data()==['0','0']
            d=19+sum((c*square(t-y[a]) for (a,j),c in added_edges.items() if j==b),I())
            assert d.l>0
            gradients.append(d)
        record[str(23+n)]={'Relationen':len(new),'D_neu_unten':box(gradients[0])[0],'G2':box(original)}
    return record

def mixed(y):
    origin=fourth_origin();ideals=list(map(set,origin['Alte_Ideale']))
    assert origin['U']==[7,8,9,10,18]
    rows=[]
    def row(g,j):
        return {a:layer(g,a,j) for a,b in g if b==j and layer(g,a,j)}
    d16,d18=({0:Q(-8),1:Q(16),2:Q(-9),15:Q(1)-Q(1,10**11)},
             {2:Q(-8),15:Q(16),16:Q(1)-Q(1,10**11),17:Q(1)-Q(1,10**11),20:Q(1),23:Q(1)})
    for triple in product(range(len(ideals)),repeat=3):
        a,b,c=triple
        if ideals[a]<=ideals[b]<=ideals[c]:
            g=extended_graph(origin,triple)
            assert row(g,16)==d16 and row(g,18)==d18 and (2,16) in g
            rows.append(triple)
    assert (0,0,0) in rows and len(rows)==300
    margin=Q(1,1024)
    t=[v+I(-margin,margin) if i in FREE else v for i,v in enumerate(y)]
    rhs=(19+sum((coef*square(t[16]-t[i]) for i,coef in d16.items() if i!=2),I()))/9
    allowed=t[16]-sqrt_box(rhs)
    rem=19+sum((coef*square(t[18]-t[i]) for i,coef in d18.items() if i not in (2,23)),I())
    low=(rem-8*square(t[18]-allowed)).l
    assert low>0
    return {'Ursprung':origin['U'],'Starttripel':[0,0,0],'Anbindungen':len(rows),
            'Y2_aus_D16_und_Ordnung':box(allowed),'D18_unten':box(I(low))[0]}

def run():
    prov=read('Herkunft.json')
    for f,v in prov['quellen'].items():
        assert hashlib.sha256((HERE/f).read_bytes()).hexdigest()==v['sha256']
    seal=read('Prognose.json')
    assert seal['vertrag_sha256']==hashlib.sha256((HERE/'Pruefvertrag.md').read_bytes()).hexdigest()
    assert seal['offset_u']==offset().data() and seal['k']==str(K)
    seeds=read('Startzentren.json')
    entries={};data={}
    for s,kind,drive in [('heavy','fixed',0),('light','fixed',0),('heavy','cal',0),('heavy','drive',Q(1,8)),('light','transfer',0)]:
        ys,ws,entry=certify(s,kind,drive,seeds)
        ident=s+'_'+kind;entries[ident]=entry;data[ident]=(ys,ws)
        if entry['kausal_zulaessig']:
            entry['Nullerweiterung']=same_response(ys,ws)
    crossed={}
    for weight_side,clock_side in [('heavy','light'),('light','heavy')]:
        kind='fixed_'+clock_side+'_uhren'
        ys,ws,rec=certify(weight_side,kind,0,seeds,clock_side)
        assert rec['kausal_zulaessig']
        crossed[weight_side+'_Gewichte_'+clock_side+'_Uhren']=rec
    from gewicht import forecast
    locked=read('Gewichtsprognose.json')
    assert locked==forecast()
    prediction=I(*locked['Vorhersage'])
    _,_,quarter=certify('heavy','fixed_viertel',0,seeds)
    actual=I(*quarter['G2']); difference=actual-prediction
    assert quarter['kausal_zulaessig'] and difference.mag()<Q(1,10**7)
    quarter.update(Vorhersage=box(prediction),Gegenrechnung_minus_Prognose=box(difference),
                   Prognose_SHA256=hashlib.sha256((HERE/'Gewichtsprognose.json').read_bytes()).hexdigest())
    pred=I(*seal['leicht_G2_vorhersage'])
    oldy_light,_=fields('light')
    assert pred.data()==(K*(oldy_light[2]-oldy_light[0]-offset())).data()
    comparison={}
    for group in ['Zwei_Links_Nennpunkt','Zwei_Links_Parameterrechteck']:
        vals={}
        for side in ['heavy','light']:
            z=archive['Randpraeparationen'][side][group]
            y=[I(*v) for v in z['rohe_Uhren']];w=[I(*v) for v in z['Gewichte']]
            # The two uncertain couplings do not touch site 2.
            vals[side]=(y[2]-y[0],current(y,w,edges,2,I()))
        xh,gh=vals['heavy'];xl,gl=vals['light']
        dx=xl-xh;dg=gl-gh
        assert dx.h<0 and dg.l>0
        comparison[group]={'Delta_x':box(dx,15),'Delta_G2':box(dg),'Sekantensteigung':box(dg/dx),
                           'schwer_G2':box(gh),'leicht_G2':box(gl),'leicht_x':box(xl,15),'schwer_x':box(xh,15)}
        # Secondary test, all seven independent clock coordinates; common conjugate convention.
        from original.modell import COLLAR
        coeff=dict(edges)
        if group=='Zwei_Links_Parameterrechteck':
            for ab in ((22,7),(22,21)):
                coeff[ab]+=I(-Q(1,10**7),Q(1,10**7))
        observations={}
        for side in ('heavy','light'):
            rec=archive['Randpraeparationen'][side][group]
            y=[I(*a) for a in rec['rohe_Uhren']]
            w=[I(*a) for a in rec['Gewichte']]
            observations[side]={j:(y[j]-y[0],current(y,w,coeff,j,I())) for j in COLLAR if j!=0}
        contributions={}
        for j in observations['heavy']:
            xh,gh=observations['heavy'][j]
            xl,gl=observations['light'][j]
            contributions[j]=(xl-xh)*(gl-gh)
        work=sum(contributions.values(),I())
        assert work.h<0
        comparison[group]['Sieben_Uhren_Skalarprodukt']=box(work,15)
        comparison[group]['Beitraege']={k:box(v,15) for k,v in contributions.items()}
    # Include the full local light box even if Y2 and all free fields vary independently.
    y,w=data['light_fixed'];r=Q(1,1024)
    yy=[v+I(-r,r) if j in (*FREE,2) else v for j,v in enumerate(y)]
    ww=[I(max(0,v.l-r),v.h+r) if j in POS else v for j,v in enumerate(w)]
    light_res=current(yy,ww,edges,2,I())+K*(offset()-yy[2]+yy[0])
    assert light_res.l>0 and entries['light_transfer']['verletzte_Relationen']
    mix={key:mixed(data[key][0]) for key in ['heavy_fixed','heavy_cal','heavy_drive']}
    return {'Vertrag_SHA256':seal['vertrag_sha256'],'Prognose_SHA256':hashlib.sha256((HERE/'Prognose.json').read_bytes()).hexdigest(),
            'k':str(K),'Offset':box(offset()),'Vorhersage_leicht':box(pred),'Vergleich':comparison,'lokales_Residuum_leicht':box(light_res),
            'Differenz_leicht_zu_Prognose':box(reference('light')[1]-pred),'N23':entries,'Gewichtstest_Viertel':quarter,'Kreuzkontrolle':crossed,'N28_gemischt':mix,
            'P3':'HOLD','Pilotradien_NOT_RUN':8,'P3_Punkte_NOT_RUN':60}

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Bitte ohne -O starten.')
    ap=argparse.ArgumentParser();ap.add_argument('--erzeugen',action='store_true');opt=ap.parse_args()
    report=run();text=json.dumps(report,ensure_ascii=False,sort_keys=True,indent=2)+'\n'
    dest=HERE/'Ergebnisse.json'
    if opt.erzeugen:dest.write_text(text)
    else:assert dest.read_text()==text
    print('PASS: acht lokale Gleichungssysteme, Stromvergleich, Nullerweiterungen und 300 gemischte Anbindungen.')
