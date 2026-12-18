# SPDX-License-Identifier: Apache-2.0
"""Vergleich am gleichen Eingangsfeld und Änderung der Messkopplung."""
import sys,json,hashlib,itertools
from pathlib import Path
ROOT=Path(__file__).resolve().parent
BASE=ROOT/'basis'
sys.path[:0]=[str(BASE),str(ROOT)]
import messreihe as old
from messreihe import (runfield, clock, ONE, ZERO, B, I, num, sq, total, Band,
    f, alt, m, enc, contact, pruefe, advance)
from leser import FEHL,HALB,estimate
import lesung as readout
assert I is readout.I
assert (B,HALB)==(10**72,3*readout.UNIT//2)
def load(p):return json.loads(p.read_bytes())
def write(name,obj):
    p=ROOT/'daten'/(name+'.json')
    raw=(json.dumps(enc(obj,24),ensure_ascii=False,separators=(',',':'),sort_keys=True)+'\n').encode()
    if '--generate' in sys.argv:p.write_bytes(raw)
    else:assert raw==p.read_bytes(),p

plan=load(ROOT/'Plan.json')
assert hashlib.sha256((ROOT/'Plan.json').read_bytes()).hexdigest()==(ROOT/'Plan.sha256').read_text().split()[0]
denoms=sorted([plan['Hauptnenner'],*plan['Vergleich']])
assert denoms==[16384,32768,65536,131072] and plan['Hauptnenner']==32768
cases=dict(old.cases)
groups={t:'Basis' for t in cases}
for group,cfg in [('Transfer',load(BASE/'Uebertragung.json')),('Neu',plan['Neue_Faelle'])]:
    times,_=alt.v.early(cfg['W'])
    for k,mul,u in itertools.product(cfg['k'],cfg['m'],cfg['U']):
        tag=f'{k} | {mul} | {u}'
        assert tag not in cases
        groups[tag]=group
        cases[tag]=alt.v.state(times,num(k),num(mul)*k,num(u))
assert len(cases)==39

def proof(r,i,K,eta):
    # Nur Zertifikat, kein Zugriff des Lesers auf diese Grössen.
    assert min(x.a for x in r['J']+r['T']+r['P'])>HALB
    if not i:return
    q=[x/eta for x in r['T']]
    l=sq(1+eta); z=[sq(v)/2 for v in q]
    C=r['Feder']; mid=r['Frequenz'][1]
    for a,b in zip(r['Frequenz'],[2*C,mid,15*C/8],strict=True):f.meet(a,b)
    for j,mult in ((0,-ONE/4),(1,-3*ONE/4),(4,45*ONE/64),(5,15*ONE/64)):
        f.meet(l*z[j+1]-z[j],mult*C)
    f.meet(mid,4*((1+l)*z[3]-z[2]-l*z[4]))
    # Jede Energie liegt höchstens mu vom wahren Wert entfernt. Vermeide
    # Mehrfachzählung der Lastfehler in den Differenzen.
    delta=FEHL/eta
    assert min(x.a for x in q)>delta.b and max(x.b for x in q)<num(128).sqrt().a
    mu=num(128).sqrt()*I(0,delta.b)+sq(I(0,delta.b))/2
    r1=(4*(1+l*l)*mu/(1+3*l)).b
    r3=(64*(1+l*l)*mu/(45+15*l)).b
    r2=(8*(1+l)*mu).b
    # 10^-60 zusätzliche Auswärtsreserve für Rechenrundungen der Endpunktformeln.
    # Die zentrale Rechnung und die tatsächliche Ablesung arbeiten auf 10^-72.
    rc=min(r1,r3)+10**12
    rw=r2+10**12
    c=C+I(-rc,rc);w=mid+I(-rw,rw)
    active=readout.active([x+delta for x in q],eta,c,w)
    m.contains(active,r['Aktiv'])
    angles=[]
    for speed in r['Vorher']:
        prior=speed+FEHL*(32+2*(i-1))
        change=K*speed*r['S']+2*FEHL
        assert prior.a>0 and change.a>0
        a=change/(K*prior)
        assert a.a>active.b
        m.contains(a,r['S'])
        angles.append(a)
    return dict(C=c,Mitte=w,Aktiv=active,A=angles[0],B=angles[1],
                Positiv=c.a>0 and w.a>0,Radius=I(rc,rc),Abstand=I(min(a.a for a in angles)-active.b,min(a.a for a in angles)-active.b))

def evaluate(seq,d,rec,n,e,fixed=None,switch=False):
    rate=d[1]/rec[1]['S']; out=[]
    for i,r in enumerate(rec):
        eta=ONE/(16384 if switch and i<len(rec)-1 else e)
        a=proof(r,i,ONE/n,eta)
        if not i:continue
        assert all(x.a>0 for x in r['O'])
        for o,J,prev in zip(r['Vorher'],r['J'],rec[i-1]['J'],strict=True):
            f.meet(J-prev,ONE/n*o*r['S'])
        if i==1:
            g=(d[1]+2*FEHL)/a['A']
            m.contains(g,rate)
            fixed=g if fixed is None else fixed
        else:
            compare=d[i]+2*FEHL
            a['Direkt']=rate*r['S']/d[i]-1
            a['Anzeige']=g*a['B']/compare-1
            a['Fest']=fixed*a['B']/compare-1
            m.contains(a['Anzeige'],a['Direkt'])
        a['Ort']=contact(i)
        out.append(a)
    return g,out

def measure(seq,d,rec,n,e,tag,cert):
    obs=[];g=None;results=[];targets=[]
    for i,r in enumerate(rec):
        x=m.measure(obs,r,seq[i][0] if i<2 else None,[tag,n,e,i])[-1]
        # Beleg der Rundung auf einen halben Schritt für sämtliche Zahlen.
        def nearest(q,val):
            assert (q-num(val)/10**11).norm()<=readout.UNIT//2
        if i<2:nearest(seq[i][0],x['feld'])
        for k,v in [('J','winkel'),('T','rad'),('P','tempo')]:
            for a,b in zip(r[k],x[v],strict=True):nearest(a,b)
        z=readout.read(obs,x,ONE/n,ONE/e,g)
        obs.append(x)
        if not i:continue
        a=cert[i-1]
        for p,q in [('C','Feder'),('Aktiv','Aktiv'),('A','S'),('B','S')]:
            m.contains(z[p],r[q])
            m.contains(a[p],z[p])
        m.contains(z['Mitte'],r['Frequenz'][1])
        m.contains(a['Mitte'],z['Mitte'])
        assert not a['Positiv'] or z['Positiv']
        if i==1:
            g=z['Gang'];last=x['feld']
        else:
            target=m.quant(seq[i][0])
            nearest(seq[i][0],target)
            z['Fehler']=z['Schaetzung']/(readout.tick(target)-readout.tick(last))-1
            last=target
            targets.append(target)
            m.contains(a['Anzeige'],z['Fehler'])
            m.contains(z['Fehler'],d[1]*r['S']/(rec[1]['S']*d[i])-1)
        results.append(z)
    return dict(Messung=obs,Lesung=results,Ziele=targets)

def archive(tag):
    src=BASE/'daten'
    if groups[tag]=='Transfer':
        return load(src/'Transfer_Signale.json')[tag],load(src/'Transfer.json')[tag]['Reihe'],{}
    if groups[tag]=='Neu':return None,None,{}
    suffix=tag.replace('/','-')+'.json'
    a=load(src/('Signale_'+suffix))
    return a['128_16384'],load(src/('Zeit_'+suffix))['Reihen']['128_16384'],a

def rerun(tag):
    group=groups[tag]
    s,d,H=runfield(cases[tag],Band,17)
    s0,d0,H0=runfield(cases[tag],ZERO,17)
    for a,b in zip(d[1:],d0[1:],strict=True):m.contains(a,b)
    ref,time,arch=archive(tag)
    fixed=None;tests={};point={};original={};change=None
    for e in denoms:
        rec,st=clock(s,H,128,e)
        rr,ss=clock(s0,H0,128,e)
        assert not st and not ss and len(rr)==len(rec)==20
        for x,y in zip(rec,rr,strict=True):
            for key in ('S','V','Aktiv'):m.contains(x[key],y[key])
        pruefe(s0,rr,H0,ONE/128,ONE/e)
        g,cert=evaluate(s,d,rec,128,e,fixed)
        if fixed is None:fixed=g
        obs=measure(s0,d0,rr,128,e,tag,cert)
        if e==16384 and ref:
            assert obs['Messung']==ref['Messung']
            for row,t in zip(cert[1:],time['Test'],strict=True):
                for k in ('Anzeige','Direkt'):assert row[k].pack(24)==t[k]
            assert obs['Ziele']==[u['Ziel'] for u in ref['Ergebnis']]
        tests[str(e)]=dict(Kontakte=cert,Gang=g,Reserve=old.h.minimum(*(x['kleinsteReserve']for x in rec)))
        point[str(e)]=obs
    if group=='Basis':
        for n in (32,64,128,256):
            e=32768
            x=arch[f'{n}_{e}']
            rec,st=clock(s[:15],H,n,e)
            rr,ss=clock(s0[:15],H0,n,e)
            assert len(rec)==len(rr)==len(x['Messung']) and bool(st)==bool(ss)
            g,cert=evaluate(s,d,rec,n,e)
            y=measure(s0,d0,rr,n,e,tag,cert)
            assert y['Messung']==x['Messung']
            assert all(r['Positiv'] for r in cert)
            hist=[];stop=None;g0=None
            for i,o in enumerate(x['Messung']):
                try:r=estimate(hist,o,ONE/n,ONE/e,g0)
                except ValueError as err:
                    stop=dict(Ort=contact(i),Grund=str(err));break
                hist.append(o)
                if i==1:g0=r['Gang']
            assert stop==x['Abbruch']
            original[str(n)]=dict(Fenster=len(cert),AltStop=stop,Sperre=contact(len(rec)) if st else None,
                                  Cmin=min(r['C'].a for r in cert)//10**48,
                                  Breite=max(r['Aktiv'].width() for r in y['Lesung'])//10**48+1)
    if tag in ('112 | 31/8 | 1/100','112 | 33/8 | 1/100'):
        # Bis einschliesslich X12 unverändert. Nur X13 mit anderer Radkopplung.
        z=f.initial()
        for i,(_,j,C) in enumerate(s[:16]):
            z=advance(z,j,C,H,ONE/128,ONE/(32768 if i==15 else 16384))
        g,mix=evaluate(s,d,z['records'],128,32768,switch=True)
        assert g.pack(72)==fixed.pack(72)
        assert enc(mix[:-1],72)==enc(tests['16384']['Kontakte'][:14],72)
        assert mix[-1]['Ort']=='X13' and mix[-1]['Positiv']
        change=mix[-1]
    return tag,dict(Gruppe=group,Versuch=tests,Altarchiv=original,Einzelwechsel=change),point

if __name__=='__main__':
    assert __debug__
    from concurrent.futures import ProcessPoolExecutor
    jobs=int(sys.argv[sys.argv.index('--jobs')+1]) if '--jobs' in sys.argv else 4
    results={};signals={}
    with ProcessPoolExecutor(max_workers=jobs) as pool:
        for tag,row,data in pool.map(rerun,cases):
            results[tag]=row;signals[tag]=data
            print('PASS',tag,flush=True)
    write('Reihen',results);write('Signale',signals)
