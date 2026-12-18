# SPDX-License-Identifier: Apache-2.0
"""Feld von #564. Variable Kopplung und Verzweigungsnachweis über den Lastbereich."""
import sys,json,hashlib,itertools
from pathlib import Path
D=Path(__file__).resolve().parent
V=D/'vorstudie'
sys.path[:0]=[str(D),str(V)]
import reihen as r
import ablesen as reader
import zweitweg as numtest
from reihen import I,B,ONE,ZERO,Band,num,f,m,runfield,advance,FEHL,HALB,contact,enc,load
assert I is reader.I
def save(name,data):
    raw=(json.dumps(enc(data,24),ensure_ascii=False,sort_keys=True,separators=(',',':'))+'\n').encode()
    dest=D/'daten'/(name+'.json')
    if '--generate' in sys.argv:dest.write_bytes(raw)
    else:assert raw==dest.read_bytes(),name

assert hashlib.sha256((D/'Plan.json').read_bytes()).hexdigest()==(D/'Plan.sha256').read_text().split()[0]
plan=load(D/'Plan.json')
assert plan['Grenze']==30 and plan['Ziel']==24 and plan['Radnenner']==[32768,65536]
cfg=plan['Transfer']
cases=dict(r.cases)
tt,_=r.alt.v.early(cfg['W'])
for k,mul,u in itertools.product(cfg['k'],cfg['m'],cfg['U']):
    key=f'{k} | {mul} | {u}'
    assert key not in cases
    cases[key]=r.alt.v.state(tt,num(k),num(mul)*k,num(u))
assert len(cases)==51
old=load(V/'daten/Reihen.json')
cuts=load(V/'daten/Anschluss.json')
def branch(row,i):
    # Verzweigung für den gesamten Lastwürfel, einschliesslich Rundung und Leseintervall.
    o=[x+(32+2*i)*FEHL for x in row['O']]
    j=[x+FEHL for x in row['J']]
    assert min(x.a for x in o)>0
    d=1
    while min(d*x.a-16*y.b for x,y in zip(o,j,strict=True))<0:d*=2
    margin=min(d*x.a-16*y.b for x,y in zip(o,j,strict=True))
    if d>1:
        reject=max(16*y.a-(d//2)*x.b for x,y in zip(o,j,strict=True))
        assert reject>0,(i,o,j,d)
        margin=min(margin,reject)
    return d,I(margin,margin)

def mechanism(seq,H,e,mode,tag,point):
    eta=ONE/e
    state=f.initial()
    n=128 if mode=='Regel' else 512
    obs=[];ns=[];margins=[]
    for i,(time,j,C) in enumerate(seq):
        if i:assert all(v not in j for p in numtest.PAIRS for v in p)
        z=advance(state,j,C,H,ONE/n,eta)
        assert 'Sperre' not in z,(tag,e,mode,point,i,z.get('Danach'))
        state=z
        row=z['records'][-1]
        ns.append(n)
        if point:
            obs=m.measure(obs,row,time if i<2 else None,[tag,mode,e,i,n])
            for a,b in [('P','tempo'),('J','winkel'),('T','rad')]:
                for v,y in zip(row[a],obs[-1][b],strict=True):nearest(v,y)
            if i<2:nearest(time,obs[-1]['feld'])
        if mode=='Regel' and i<len(seq)-1:
            if point:n=reader.wahl(obs[0]['tempo'],[a['winkel']for a in obs],n)
            else:
                d,margin=branch(row,i)
                n*=d
                margins.append(margin)
    if point and mode=='Regel':assert ns==numtest.entscheidungen(obs)
    return ns,state['records'],obs,margins

def nearest(x,y):
    assert (x-num(y)/10**11).norm()<=r.readout.UNIT//2

def check(row,i,n,last,eta):
    assert min(x.a for x in row['J']+row['T']+row['P'])>HALB
    if not i:return {}
    q=[x/eta for x in row['T']]
    l=r.sq(1+eta); z=[r.sq(v)/2 for v in q]
    C=row['Feder']; mid=row['Frequenz'][1]
    for a,b in zip(row['Frequenz'],[2*C,mid,15*C/8],strict=True):f.meet(a,b)
    for j,mult in ((0,-ONE/4),(1,-3*ONE/4),(4,45*ONE/64),(5,15*ONE/64)):
        f.meet(l*z[j+1]-z[j],mult*C)
    f.meet(mid,4*((1+l)*z[3]-z[2]-l*z[4]))
    # Jede Energie liegt höchstens mu vom wahren Wert entfernt. Vermeide
    # Mehrfachzählung der Lastfehler in den Differenzen.
    delta=FEHL/eta
    assert min(x.a for x in q)>delta.b and max(x.b for x in q)<num(128).sqrt().a
    mu=num(128).sqrt()*I(0,delta.b)+r.sq(I(0,delta.b))/2
    r1=(4*(1+l*l)*mu/(1+3*l)).b
    r3=(64*(1+l*l)*mu/(45+15*l)).b
    r2=(8*(1+l)*mu).b
    # 10^-60 zusätzliche Auswärtsreserve für Rechenrundungen der Endpunktformeln.
    # Die zentrale Rechnung und die tatsächliche Ablesung arbeiten auf 10^-72.
    rc=min(r1,r3)+10**12
    rw=r2+10**12
    c=C+I(-rc,rc);w=mid+I(-rw,rw)
    active=r.readout.active([x+delta for x in q],eta,c,w)
    m.contains(active,row['Aktiv'])
    angles=[]
    for speed in row['Vorher']:
        prior=speed+FEHL*(32+2*(i-1))
        change=speed*row['S']+(n+last)*FEHL
        assert prior.a>0 and change.a>0
        a=change/prior
        assert a.a>active.b
        m.contains(a,row['S'])
        angles.append(a)
    return dict(C=c,Mitte=w,Aktiv=active,A=angles[0],B=angles[1],Positiv=c.a>0 and w.a>0)

def status(a):
    if a.norm()<=B//50:return 'im Band'
    if a.a>B//50:return 'zu lang'
    if a.b< -B//50:return 'zu kurz'
    return 'offen'

def experiment(tag):
    s,d,H=runfield(cases[tag],Band,30)
    sp,dp,hp=runfield(cases[tag],ZERO,30)
    results={};streams={}
    for e,mode in itertools.product(plan['Radnenner'],['Regel','Fest']):
        eta=ONE/e
        key=f'{mode}-{e}'
        ns,records,_,margins=mechanism(s,H,e,mode,tag,False)
        nx,points,raw,_=mechanism(sp,hp,e,mode,tag,True)
        assert ns==nx and len(nx)==33
        numtest.pruefe(sp,points,hp,nx,eta)
        values=reader.lesen(raw,e,mode)
        assert [v['N'] for v in values]==ns
        calib=d[1]/records[1]['S']
        steps=[];targets=[]
        prev=raw[1]['feld']
        for i,(n,a,z,obs) in enumerate(zip(ns,records,points,values,strict=True)):
            assert min(x.a for x in a['O'])>0 and a['kleinsteReserve'].a>B
            assert a['S'].b<B//2
            p=check(a,i,n,ns[i-1],eta)
            p.update(Ort=contact(i),N=n,Tempo=a['O'],Reserve=a['kleinsteReserve'],Spanne=a['S'])
            if i<len(margins):p['Spielraum']=margins[i]
            steps.append(p)
            if not i:continue
            for j in range(2):
                o=a['Vorher'][j]
                f.meet(o,records[i-1]['O'][j])
                f.meet(a['J'][j]*n-records[i-1]['J'][j]*ns[i-1],o*a['S'])
                if mode=='Regel':
                    assert (16*records[i-1]['J'][j]*ns[i-1]).b<=n*records[i-1]['O'][j].a
                    assert a['O'][j].a*100>86*records[i-1]['O'][j].b
            for name,truth in [('C',z['Feder']),('Mitte',z['Frequenz'][1]),('Aktiv',z['Aktiv']),('A',z['S']),('B',z['S'])]:
                m.contains(obs[name],truth)
                m.contains(p[name],obs[name])
            assert p['Positiv'] and obs['Positiv']
            if i==1:
                rate=(d[1]+2*FEHL)/p['A']
                m.contains(rate,calib)
                m.contains(rate,obs['Gang'])
                if mode=='Regel' and tag in old:assert rate.pack(24)==old[tag]['Versuch'][str(e)]['Gang']
                continue
            # Zielwerte gelangen ausschliesslich in die Auswertung.
            y=m.quant(sp[i][0])
            nearest(sp[i][0],y)
            targets.append(y)
            err=obs['Schaetzung']/(reader.tick(y)-reader.tick(prev))-1
            prev=y
            bound=rate*p['B']/(d[i]+2*FEHL)-1
            true=calib*a['S']/d[i]-1
            m.contains(err,dp[1]*z['S']/(points[1]['S']*dp[i])-1)
            m.contains(bound,err)
            m.contains(bound,true)
            p.update(Anzeige=bound,Direkt=true,Status=status(bound),Nulllast=err)
            if tag in old and n==128:
                baseline=old[tag]['Versuch'][str(e)]['Kontakte'][i-1]
                assert baseline['Ort']==contact(i)
                assert true.pack(24)==baseline['Direkt']
                assert bound.pack(24)==baseline['Anzeige']
        results[key]=dict(Gang=rate,Kontakte=steps)
        streams[key]=dict(Messung=raw,Lesung=values,Ziele=targets)
        if tag in old and mode=='Regel':
            baseline=cuts[tag]['Verlauf'][str(e)]
            rr,stop=r.clock(s,H,128,e)
            assert contact(len(rr))==baseline['Sperre'] and enc(stop['Danach'],24)==baseline['Versuch']
            assert all(v.b<0 for v in stop['Danach'])
            results[key]['AlteSperre']=contact(len(rr))
    return tag,results,streams

if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions müssen aktiv sein.')
    from concurrent.futures import ProcessPoolExecutor
    jobs=int(sys.argv[sys.argv.index('--jobs')+1]) if '--jobs' in sys.argv else 4
    allruns={};signals={}
    with ProcessPoolExecutor(jobs) as pool:
        for tag,result,data in pool.map(experiment,cases):
            allruns[tag]=result
            signals[tag]=data
    save('Vergleich',allruns)
    save('Signale',signals)
    print('PASS 51 Fälle, 204 Folgen bis X30, 78 frühere Sperren, 2 Gitter und 9 Grössen je Kontakt.')
