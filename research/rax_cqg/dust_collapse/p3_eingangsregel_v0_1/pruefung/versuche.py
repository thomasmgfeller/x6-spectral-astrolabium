# SPDX-License-Identifier: Apache-2.0
"""Reine Eingangsregel, mechanische Auslösung, getrennte Prognose und Auflösung."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from schnitt import *
import messung as m, auslesen as a, quadratur as quad
import eng as c
Inertia=num(plan['I'])
Band=I(-B//10**6,B//10**6)
def commit(state,loads,end):
    seq=[];rows=[]
    H=read(state['H'])
    for n,L in enumerate(loads,8):
        cmd=dict(id=str(n),L=L,last=h.bit(end)if n==10 else [0,0])
        if isinstance(L,I):
            # Die reine Zelle liest nur L, nie die Lastliste. Intervall für Siegel kodieren.
            row,state=c.step(state,cmd)
            state['loads'][-1]=h.bit(L)
        else:
            row,state=h.a.step(state,cmd)
        j,C=f.arrivals(row,H,n,num(L))
        seq.append((read(row['x'][0]),j,C));rows.append(row)
    return seq,rows
def run(seq,H,inertia=Inertia):
    z=f.initial()
    for t,j,C in seq:z=f.advance(z,j,C,H,inertia)
    return z['records']
def data():
    local,proof=preparations()
    extra=f.load(ROOT/'daten/Stationaer.json')
    assert sorted(extra)==plan['Vergleich']
    return {**local,**{key:station(o)for key,o in extra.items()}},proof
def cal():
    # Dieselben ersten zwei Anzeigen wie #560 mit Zusatzträgheit.
    r=[json.loads(s)for s in (V/'daten/Messungen.jsonl').read_text().splitlines()]
    v=[o['Anzeige'] for o in r if o['Reihe']=='26_2042/Eingang'and o['Modell']=='angepasst'and o['Last']in ('0','00')]
    return a.first(*v)['Gang']

def put(name,z,digits=24):
    raw=(json.dumps(enc(z,digits),sort_keys=True,ensure_ascii=False,indent=2)+'\n').encode()
    dest=ROOT/'daten'/name
    if '--generate'in sys.argv:dest.write_bytes(raw)
    else:assert dest.read_bytes()==raw,name

def independent(rows,H,r):
    contacts=[quad.base.increment(row,H,i) for i,row in enumerate(rows,8)]
    peak=0.0
    for n in (128,256):
        pts=quad.simulate(contacts,H.mid()/B,Inertia.mid()/B,n)
        for a0,z in zip(r,pts,strict=True):
            source=[a0['q'],*a0['Y'],*a0['O'],a0['S'],a0['C']+a0['D'],a0['M'],a0['Nachlauf']]
            peak=max(peak,max(abs(t.mid()/B-p)for t,p in zip(source,quad.entries(z),strict=True)))
    assert peak<1e-9
    return peak

def summary(seq,r,rate):
    t,u,v=[a0[0]for a0 in seq]
    d,e=u-t,v-u
    assert d.a>0 and e.a>0
    x,y=r[1],r[2]
    J=d/x['S']
    return dict(d9=d,d10=e,Gang=J,relativ=J*y['S']/e-1,fest=rate*y['S']/e-1,
                Zeiten=[t,u,v],S=[s['S']for s in r],T=[s['Aktiv']for s in r],
                R=[s['Nachlauf']for s in r],C=[s['Feder']for s in r],
                Reserve=f.h.minimum(*(s['kleinsteReserve']for s in r)))
def masked(rows,r,key,rate):
    obs=[]
    for i,(row,z)in enumerate(zip(rows,r,strict=True)):
        obs=m.measure(obs,z,read(row['x'][0])if i<2 else None,[key[:i+1],row['davor']])
        if i==1:
            frozen=a.first(*obs)
            m.check(frozen,z)
    pred=a.predict(*obs,frozen)
    m.check(pred,r[2])
    const=pred['B']*rate
    assert 'feld'not in obs[2]
    target=m.quant(read(rows[2]['x'][0]))
    v=a.compare_target(obs[1],pred,target)
    for bad in [dict(obs[2],feld=target),dict(obs[2],vorher='0'*64),dict(obs[2],rad=obs[2]['rad'][:-1])]:
        try:a.predict(obs[0],obs[1],bad,frozen)
        except ValueError:continue
        raise AssertionError('Ungültige Ablesung')
    assert enc(a.run(obs+[target+10**6])['Test'],72)==enc(pred,72)
    return dict(Anzeige=obs,Prognose=pred['Prognose'],PrognoseFest=const,Ziel=target,
                relativ=v['Fehler'],fest=const/v['d']-1)
def check():
    tests,proof=data()
    rate=cal()
    provenance()
    put('Schnitt.json',proof,72)
    src=f.load(h.a.OLD/'daten/Eingaben.json')
    for name,(p,e) in tests.items():
        if name not in plan['Vergleich']:continue
        for k,z in src.items():
            if k[:2]==name[:2]:
                prev,old=station(z)
                assert all(prev[q]==p[q]for q in ('k','H','u'))and h.bit(old)==h.bit(e)
                assert any(read(x[1]).meet(read(y[1]))is None for x,y in zip(p['active'],prev['active'],strict=True))
    for i in ('A','C'):
        assert any(read(t).meet(read(p))is None for (_,t,_),(_,p,_) in zip(tests[i][0]['active'],tests['26_2048'][0]['active'],strict=True))
    letters={'0':'0','+':'1/1000000','-':'-1/1000000'}
    keys=['000']+[''.join(y) for y in product('+-',repeat=3)]
    result={};protocol={};prefix={};peak=0
    for name,(p,e)in tests.items():
        H=read(p['H'])
        seq,rows=commit(p,(Band,)*3,e)
        full=run(seq,H)
        box=summary(seq,full,rate)
        assert box['Reserve'].a>20*B
        protocol[name]={}
        prefix[name]={'***':h.a.seal(enc([rows[:2],full[:2]],72))}
        points={}
        for key in keys:
            loads=tuple(letters[k]for k in key)
            one,events=commit(p,loads,e)
            r=run(one,H)
            if key=='000':peak=max(peak,independent(events,H,r))
            v=summary(one,r,rate)
            for k0,z in v.items():
                if isinstance(z,list):
                    for t,x in zip(box[k0],z,strict=True):m.contains(t,x)
                else:m.contains(box[k0],z)
            checkrow=masked(events,r,key,rate)
            for k0 in ('relativ','fest'):
                m.contains(checkrow[k0],v[k0])
                assert (checkrow[k0]-v[k0]).norm()<B//10**5
            points[key]=dict(**v,Zeiger=checkrow['relativ'],ZeigerFest=checkrow['fest'])
            protocol[name][key]=checkrow
            for length in (1,2):
                mark=h.a.seal(enc([events[:length],r[:length],checkrow['Anzeige'][:length]],72))
                assert prefix[name].setdefault(key[:length],mark)==mark
        result[name]=dict(U=read(p['u']),B=e,k=read(p['k']),H=H,Wuerfel=box,Punkte=points)
        print(name,'Verlauf',100*box['relativ'],'fest',100*box['fest'],'%')
    for x,y in [('A','B'),('C','D')]:
        assert tests[x][0]==tests[y][0]and prefix[x]==prefix[y]
        assert result[x]['Wuerfel']['d10'].a>result[y]['Wuerfel']['d10'].b
    assert prefix['A']!=prefix['C']
    put('Verlaeufe.json',dict(Altgang=rate,Faelle=result))
    put('Anzeigen.json',protocol)
    put('Praefixvergleich.json',prefix)
    print('PASS 6 Lastwürfel, 54 Punktfolgen, 162 Ablehnungen und 54 verdeckte Schlussanzeigen')
    print('PASS 18 Kontakte, Simpson und RK4 auf zwei Gittern, maximale absolute Differenz',peak)
if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions erforderlich')
    check()
