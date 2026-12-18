# SPDX-License-Identifier: Apache-2.0
"""Eingangsfeld und Messaufbau aus #566. Neue Kontakte und Kontrollgruppe."""
import sys,json,hashlib,itertools
from pathlib import Path
D=Path(__file__).resolve().parent
V=D/'basis'
sys.path[:0]=[str(V),str(D)]
import winkeltest as w
from winkeltest import r,load,contact,num,B,Band,f,m,runfield,I,ONE,ZERO,FEHL,enc
import langlauf
assert langlauf.I is I
def save(name,obj):
    raw=(json.dumps(enc(obj,24),sort_keys=True,separators=(',',':'),ensure_ascii=False)+'\n').encode()
    dest=D/'daten'/(name+'.json')
    if '--generate' in sys.argv:dest.write_bytes(raw)
    else:assert raw==dest.read_bytes(),name
def plan(name):
    p=D/(name+'.json')
    assert hashlib.sha256(p.read_bytes()).hexdigest()==(D/(name+'.sha256')).read_text().split()[0]
    return load(p)
settings=plan('Plan')
end=settings['Ende']
assert end==48 and settings['Ziel']==42
extra=settings['Transfer']
cases=dict(w.cases)
tt,_=r.alt.v.early(extra['W'])
for k,mul,u in itertools.product(extra['k'],extra['m'],extra['U']):
    key=f'W2053 · {k} | {mul} | {u}'
    assert key not in cases
    cases[key]=r.alt.v.state(tt,num(k),num(mul)*k,num(u))
assert len(cases)==63
eta=ONE/65536
class Divide(Exception):pass

def simulate(s,H,tag,mode,point=False,forced=None):
    st=f.initial()
    ns=[];obs=[];margins=[]
    forced=forced or {}
    n=512 if mode=='Fest' else 128
    cut=None
    for i,(t,j,C) in enumerate(s):
        if i:assert all(key not in j for pair in w.numtest.PAIRS for key in pair)
        z=langlauf.advance(st,j,C,H,ONE/n if n else None,eta)
        if 'Sperre' in z:
            assert mode=='Fest' and any(x.b<0 for x in z['Danach'])
            cut=dict(Ort=contact(i),Tempo=z['Danach'],Reserve=z['Reserve'])
            break
        st=z
        a=st['records'][-1]
        assert a['S'].b<B//2 and a['kleinsteReserve'].a>B and min(x.a for x in a['O'])>0
        if i:
            for o,b in zip(a['Vorher'],st['records'][-2]['O'],strict=True):f.meet(o,b)
        if n is None:assert not a['J'] and i>=2
        ns.append(n)
        if point:
            obs=m.measure(obs,a,t if i<2 else None,[tag,mode,i,n])
            for k,l in [('P','tempo'),('T','rad'),('J','winkel')]:
                for x,y in zip(a[k],obs[-1][l],strict=True):w.nearest(x,y)
            if i<2:w.nearest(t,obs[-1]['feld'])
        if mode=='Regel' and i<len(s)-1:
            if point:n=w.reader.wahl(obs[0]['tempo'],[x['winkel']for x in obs],n)
            else:
                om=[x+(32+2*i)*FEHL for x in a['O']]
                js=[x+FEHL for x in a['J']]
                assert min(v.a for v in om)>0
                lo=hi=1
                while any(16*y.a>lo*x.b for x,y in zip(om,js,strict=True)):lo*=2
                while any(16*y.b>hi*x.a for x,y in zip(om,js,strict=True)):hi*=2
                if lo==hi:
                    d=lo
                    assert w.branch(a,i)[0]==d
                else:
                    choices=[2**h for h in range(lo.bit_length()-1,hi.bit_length())]
                    if i not in forced:raise Divide(i,choices)
                    d=forced[i]
                    assert d in choices
                    margins.append(dict(Ort=contact(i),Moeglich=choices,Faktor=d))
                n*=d
        if mode=='Rad' and i>=1:n=None
    if mode=='Fest':assert cut and len(ns)<=44
    else:assert len(ns)==end+3
    return st['records'],ns,obs,cut,margins

def branches(s,H,t,mode,forced=None):
    try:yield simulate(s,H,t,mode,False,forced)
    except Divide as split:
        i,choices=split.args
        for d in choices:yield from branches(s,H,t,mode,{**(forced or {}),i:d})

import gangleser as readout
import langquadratur as quad
assert readout.I is I and quad.__file__==str(D/'langquadratur.py')
ref=load(V/'daten/Vergleich.json')
signals=load(V/'daten/Signale.json')
def bare(a):
    q=[(2*v).sqrt()for v in a['Vfrei']]
    return sum((f.dt_half(q[k],q[k+1],a['Frequenz'][k//2]) for k in range(6)),ZERO)+a['Nachlauf']

def controls(row):
    # Radteil des Nachweises aus #566, unabhängig von Winkeln ab 10.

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
    assert c.a>0 and w.a>0
    return [v+delta for v in q],c,w,active

def ang_cert(tag,mode,seq,d,rows,ns):
    base=ref.get(tag,{}).get(mode+'-65536')
    result=[]
    for i,(a,n) in enumerate(zip(rows,ns,strict=True)):
        p=w.check(a,i,n,ns[i-1],eta)
        if not i:continue
        assert p['Positiv']
        for o,y,prev in zip(a['Vorher'],a['J'],rows[i-1]['J'],strict=True):
            f.meet(o*a['S'],n*y-ns[i-1]*prev)
        if i==1:
            rate=(d[1]+2*FEHL)/p['A']
            if base:assert rate.pack(24)==base['Gang']
            continue
        true=d[1]*a['S']/(rows[1]['S']*d[i])-1
        bound=rate*p['B']/(d[i]+2*FEHL)-1
        m.contains(bound,true)
        if base and i<=32:
            old=base['Kontakte'][i]
            assert old['Anzeige']==bound.pack(24) and old['Direkt']==true.pack(24) and old['N']==n
        result.append(dict(Ort=contact(i),N=n,Anzeige=bound,Direkt=true,Rest=a['O']))
    return result

def rad_cert(d,rows):
    res=[]
    j8=[x+FEHL for x in rows[0]['J']]
    j9=[x+FEHL for x in rows[1]['J']]
    pp=[x+FEHL for x in rows[0]['P']]
    W=sum((34*p*y for p,y in zip(pp,j8,strict=True)),ZERO)
    G=sum(((32*p-2*y)*y for p,y in zip(pp,j9,strict=True)),ZERO)
    m.contains(W,rows[0]['W'])
    assert G.a>0
    for i,a in enumerate(rows[1:],1):
        assert min(x.a for x in a['T'])>w.HALB
        s0=bare(a)
        q,C,M,t=controls(a)
        t0,W=readout.wiederaufbau(q,C,M,W)
        if i==1:
            W+=G
            p=w.check(a,1,128,128,eta)
            R=p['A']-t
            h=(d[1]+2*FEHL)/p['A']
            gain=(d[1]+2*FEHL)/(R+t0)
            start=s0
            assert R.a>0
        else:
            prev=rows[i-1]
            f.meet(a['Vfrei'][0],prev['Vfrei'][-1])
            f.meet(readout.lam*r.sq(a['T'][0]/eta)/2,r.sq(prev['T'][-1]/eta)/2+(G if i==2 else ZERO))
        m.contains(W,a['W'])
        m.contains(R,a['Nachlauf'])
        m.contains(t0+R,s0)
        if i==1:continue
        target=d[i]+2*FEHL
        data=dict(Ort=contact(i),Gemessen=h*(t+R)/target-1,Korrigiert=gain*(t0+R)/target-1,
                  Konstant=(d[1]+2*FEHL)/target-1,Frei=s0,Direkt=d[1]*s0/(start*d[i])-1,
                  Dauer=t0+R,Radenergie=W)
        m.contains(data['Korrigiert'],data['Direkt'])
        m.contains(data['Gemessen'],d[1]*a['S']/(rows[1]['S']*d[i])-1)
        m.contains(data['Konstant'],d[1]/d[i]-1)
        res.append(data)
    return res

def seal(data):
    return hashlib.sha256((json.dumps(enc(data,24),ensure_ascii=False,sort_keys=True,separators=(',',':'))+'\n').encode()).hexdigest()

def point_check(t,mode,sp,dp,hp,candidates):
    rows,ns,raw,cut,_=simulate(sp,hp,t,mode,True)
    matches=[opt for opt in candidates if opt['N']==ns]
    assert len(matches)==1
    sel=matches[0]
    if mode=='Rad':
        for a in rows[1:]:a['Frei']=bare(a)
    if mode=='Regel':assert ns==w.numtest.entscheidungen(raw)
    if mode=='Fest':assert cut['Ort']==sel['Sperre']['Ort']
    quad.pruefe(sp[:len(rows)],rows,hp,ns,eta)
    if t in signals and mode!='Rad':
        prev=signals[t][mode+'-65536']['Messung']
        for a,b in zip(raw[:33],prev,strict=True):
            assert all(a[k]==b[k] for k in a if k not in ['id','vorher'])
    # Kein Feldziel ab 10 bis nach der gesamten Ablesung.
    display=readout.lesen(raw,mode)
    previous=raw[1]['feld']
    targets=[];tests=[]
    for i,a in enumerate(rows):
        if not i:continue
        z=display[i]
        if mode!='Rad' or i==1:
            assert z['Positiv'] and z['N']==ns[i]
            for k in ('A','B'):m.contains(z[k],a['S'])
            m.contains(z['Aktiv'],a['Aktiv'])
        if mode=='Rad':
            m.contains(z['Frei'],a['Frei'])
            m.contains(z['W'],a['W'])
        if i==1:continue
        target=m.quant(sp[i][0]);w.nearest(sp[i][0],target)
        interval=readout.tick(target)-readout.tick(previous)
        targets.append(target);previous=target
        cert=sel['Folge'][i-2]
        out={}
        if mode=='Rad':
            for k in ['Gemessen','Korrigiert','Konstant']:
                out[k]=z[k]/interval-1
                m.contains(cert[k],out[k])
            m.contains(out['Korrigiert'],dp[1]*a['Frei']/(rows[1]['Frei']*dp[i])-1)
            m.contains(out['Gemessen'],dp[1]*a['S']/(rows[1]['S']*dp[i])-1)
        else:
            out['Anzeige']=z['Schaetzung']/interval-1
            m.contains(cert['Anzeige'],out['Anzeige'])
            m.contains(out['Anzeige'],dp[1]*a['S']/(rows[1]['S']*dp[i])-1)
        tests.append(out)
    return dict(Messung=raw,Leser_SHA256=seal(display),Ziele=targets,Fehler=tests)

def run(t):
    s,d,H=runfield(cases[t],Band,end)
    sp,dp,hp=runfield(cases[t],ZERO,end)
    result={};streams={}
    for mode in ('Fest','Regel','Rad'):
        choices=[]
        for rows,ns,_,cut,decisions in branches(s,H,t,mode):
            if mode=='Rad':
                assert all(x is None for x in ns[2:])
                series=rad_cert(d,rows)
            else:series=ang_cert(t,mode,s,d,rows,ns)
            choices.append(dict(N=ns,Sperre=cut,Folge=series,Zweige=decisions,
                Reserve=min((a['kleinsteReserve']for a in rows),key=lambda x:x.a)))
        result[mode]=choices
        streams[mode]=point_check(t,mode,sp,dp,hp,choices)
    for i in (0,1):
        for k in ('winkel','tempo','rad','feld'):
            assert streams['Regel']['Messung'][i][k]==streams['Rad']['Messung'][i][k]
    return t,result,streams

if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions müssen aktiv sein.')
    from concurrent.futures import ProcessPoolExecutor
    jobs=int(sys.argv[sys.argv.index('--jobs')+1]) if '--jobs' in sys.argv else 4
    allruns={};raw={}
    with ProcessPoolExecutor(jobs)as pool:
        for t,res,x in pool.map(run,cases):
            allruns[t]=res;raw[t]=x
    for key in ['Regel','Fest','Rad']:
        save(key,{t:v[key]for t,v in allruns.items()})
        save('Messung_'+key,{t:v[key]for t,v in raw.items()})
    print('PASS 63 Präparationen, Abgleich mit #566, Hüllen und Gegenrechnungen.')
