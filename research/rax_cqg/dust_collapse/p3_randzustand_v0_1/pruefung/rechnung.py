# SPDX-License-Identifier: Apache-2.0
"""Rechnung, Ablesung und Kontrollen. Alle Ausgaben bleiben getrennt von #561."""
import sys, itertools
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from reichweite import *
sys.path.insert(0,str(ROOT))
import numerik, zweitweg, passiv, bilanzen
from decimal import Decimal,localcontext
assert hashlib.sha256((ROOT/'Kontrolle.json').read_bytes()).hexdigest()==(ROOT/'Kontrolle.sha256').read_text().split()[0]
def dec(z):return Decimal(z.a+z.b)/(2*B)
def controls(p,loads,seq,rows,audit,records,mode,n=1,mass=v.Inertia):
    # Kontrollrechnung auf den Mittelpunkten der Eingangsintervalle.
    H=read(p['H']);anchor=read(p['u'])-init(p,mode)/H if mode in MODES else None
    peak=Decimal(0)
    for idx,(L,row,s) in enumerate(zip(loads,rows,audit,strict=True)):
        if mode in MODES:
            r=anchor
            use=int(active(mode,idx==2))
        else:
            r=s.get('r',ZERO);use=n if s['Anker']is not None else 0
        cand=zweitweg.solve(p,num(L),r,use)
        with localcontext()as ctx:
            ctx.prec=75
            for x,y in zip(cand,[*map(read,row['x']),s['B']],strict=True):
                peak=max(peak,abs(x-dec(y)))
        assert row['davor']==h.a.seal(p)
        _,p=h.a.step(p,dict(id=str(idx+8) if idx<3 else 'X',L=L,x=row['x']))
        p['loads'][-1]=h.bit(num(L))
    assert peak<Decimal('1e-37'),peak
    return numerik.pruefe(seq,records,H,mass)
def reading(rows,rec):
    obs=[];report=[]
    for idx,(row,z)in enumerate(zip(rows,rec,strict=True)):
        obs=v.m.measure(obs,z,read(row['x'][0])if idx<2 else None,[row['davor'],idx])
        if idx==1:
            frozen=v.a.first(*obs)
            v.m.check(frozen,z)
        if idx<2:continue
        if idx==2:
            pred=v.a.predict(*obs,frozen);v.m.check(pred,z)
            estimate=pred['Prognose']
        else:
            # Paar B, nach allen früheren Rückwirkungen seit 8.
            tick=v.a.tick
            speed=2*tick(obs[0]['tempo'][1])/f.beta-2*total(tick(w['winkel'][1])for w in obs[1:-1])
            assert speed.a>0 and 'feld'not in obs[-1]
            span=(tick(obs[-1]['winkel'][1])-tick(obs[-2]['winkel'][1]))/(f.K*speed)
            v.m.contains(span,z['S'])
            v.m.contains(v.a.active(obs[-1]['rad']),z['Aktiv'])
            estimate=span*frozen['Gang']
        # Erst nach der Prognose auflösen.
        target=v.m.quant(read(row['x'][0]))
        prev=report[-1]['Ziel'] if report else obs[1]['feld']
        d=v.a.tick(target)-v.a.tick(prev)
        err=estimate/d-1
        d9=read(rows[1]['x'][0])-read(rows[0]['x'][0])
        direct=d9*z['S']/(rec[1]['S']*(read(row['x'][0])-read(rows[idx-1]['x'][0])))-1
        v.m.contains(err,direct)
        assert (err-direct).norm()<B//10000
        report.append(dict(Ziel=target,Fehler=err,Prognose=estimate))
    return dict(Anzeige=obs,Test=report)
def balance():
    b=bilanzen.check(); a=passiv.check()
    save('Zeilen.json',b);save('Rueckstellung.json',a)
    print('PASS 4 Präfixe mit unvereinbaren Zeitzeilen, 6 Kraftgrenzen und 96 stetige Teilbereiche')
def versions(section):
    cfg=setup()
    if section=='Start':return [(tag,p,m,1,0,False) for tag,p in cfg.items()for m in MODES]
    if section=='Anker':return [(tag,p,'U'+str(a),n,a,True) for tag,p in cfg.items()for a in (7,8,9)for n in (1,2,4)]
    if section=='Quelle':return [(tag,p,'U'+str(a),n,a,False) for tag,p in cfg.items()for a in (7,8,9)for n in (1,2,4)]
    if section=='Transfer':return [(tag,p,'U8',n,8,True)for tag,p in extra().items()for n in (1,2,4)]
    raise ValueError(section)
def test(section):
    out={};checks={};peak=0;points=0
    keys=['000']+[''.join(x)for x in itertools.product('+-',repeat=3)]
    for tag,p,mode,n,a,feed in versions(section):
        label=tag+'_'+mode+'_'+str(n)
        H=read(p['H']);dataset={};readouts={}
        for key in ['***']+keys:
            loads=tuple({'*':Band,'0':ZERO,'+':num('1e-6'),'-':num('-1e-6')}[y]for y in key)
            if a:seq,rows,info=memory(p,loads,n,a,feed)
            else:seq,rows,info=field(p,loads,mode)
            rec=v.run(seq,H)
            z=v.summary(seq,rec,ONE)
            for k in ['fest']:z.pop(k)
            z['Kraft']=[s['B']for s in info]
            assert z['Reserve'].a>10*B
            if key=='***':
                dataset=dict(Bereich=z,Kontakt=info,Punkte={})
                if a or mode in ('frei','mit','null'):
                    seq0,rows0,_=field(p,loads[:2],'frei')
                    assert enc(seq[:2],72)==enc(seq0,72)and rows[:2]==rows0
                continue
            if key=='000':
                peak=max(peak,controls(p,loads,seq,rows,info,rec,mode,n))
                dataset['Mitte']=z
            for col in ('relativ','Gang','d9','d10'):
                v.m.contains(dataset['Bereich'][col],z[col])
            point=reading(rows,rec)
            v.m.contains(point['Test'][0]['Fehler'],z['relativ'])
            dataset['Punkte'][key]=point['Test'][0]['Fehler']
            readouts[key]=point
            points+=1
        out[label]=dataset;checks[label]=readouts
    save(section+'.json',out)
    save(section+'_Anzeigen.json',checks)
    print('PASS',section,len(out),'Lastwürfel,',points,'Einzelfolgen, Newton < 1e-37, Simpson/RK4 < 1e-8')
def chain():
    records={};proof={};angles={};c=0
    for tag,p in {**setup(),**extra()}.items():
        H=read(p['H'])
        for n,device in [(1,'I'),(2,'I'),(4,'I'),(4,'0'),(0,'I'),(0,'0')]:
            label=tag+'_'+str(n)+'_'+device
            mass=v.Inertia if device=='I' else ZERO
            for loads in [(Band,)*4,(ZERO,)*4]:
                seq,rows,info,r,e=extend(p,loads,n,mass)
                if loads[0].norm():
                    records[label]=dict(**e,Feld=info,S=[z['S']for z in r],T=[z['Aktiv']for z in r],
                                    R=[z['Nachlauf']for z in r],Reserve=h.minimum(*(z['kleinsteReserve']for z in r)))
                    if n==4 and device=='I':
                        bound=universal(seq,H)
                        assert bound['Fehlergrenze'].a>num('.02592').b
                        proof[tag]=bound
                    continue
                for k in ('Fehler10','FehlerX'):v.m.contains(records[label][k],e[k])
                controls(p,loads,seq,rows,info,r,'U8',n,mass)
                angles[label]=reading(rows,r)
                c+=1
    save('Nachfolger.json',records)
    save('Nachfolger_Anzeigen.json',angles)
    save('Traegheit.json',proof)
    print('PASS',c,'Viererfolgen mit Messung und stetigem Lastbereich, 15 Trägheitsschranken')
if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions erforderlich')
    for name in sys.argv[1:]:
        if name.startswith('-'):continue
        if name=='Beweis':balance()
        elif name=='X':chain()
        else:test(name)
