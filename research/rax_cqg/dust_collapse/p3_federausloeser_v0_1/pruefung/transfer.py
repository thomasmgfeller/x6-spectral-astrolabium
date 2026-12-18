# SPDX-License-Identifier: Apache-2.0
"""Stresstest mit festgehaltener Zusatzträgheit auf neuen Lastfolgen."""
import sys,itertools
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from messung import *
cfg=load(ROOT/'Transferplan.json')
assert hashlib.sha256((ROOT/'Transferplan.json').read_bytes()).hexdigest()==(ROOT/'Transferplan.sha256').read_text().split()[0]
val=num(cfg['Traegheit'])
assert val.a==val.b==num(load(ROOT/'Zusatz.json')['Pruefwert']).a
def run():
    src=load(h.a.OLD/'daten/Eingaben.json')
    tables=load(h.V/'daten/Koeffizienten.json')
    data={};records=[]
    for factor in cfg['Faktoren']:
        row={}
        for tag in h.TAGS:
            m={k:src[tag][k]for k in ('start','endkraft')}
            H=read(m['start']['H'])
            for mode in h.MODES:
                outcomes={};log={}
                cache={'':(h.a.init(int(tag[:2]),m),[],initial(),[],None,[])}
                for size in range(1,4):
                    for letters in itertools.product('-+',repeat=size):
                        key=''.join(letters);u=key[:-1];n=size+7
                        if u not in cache:
                            log[key]=log[u]
                            continue
                        state,path,z,obs,frozen,times=cache[u]
                        last=str(Q(factor*(1 if key[-1]=='+'else -1),10**6))
                        cmd=dict(id=str(n),L=last)
                        stage='Feld'
                        try:
                            if mode in ('Quelle','Bilanz'):
                                rec=h.a.evaluate(m,mode,path,last)
                                cmd['x']=rec['x'];path=path+[rec]
                            elif mode=='Eingang':
                                cmd['last']=m['endkraft']if n==10 else [0,0]
                            else:
                                p=tables[tag][mode[:-1]][n-8]
                                if mode[-1]=='1':p=dict(p,paar=[[[0,0],[0,0]]for _ in p['paar']])
                                cmd['poly']=p
                            event,s=h.a.step(state,cmd)
                            j,C=arrivals(event,H,n,num(last))
                            stage='Mechanik'
                            out=advance(z,j,C,H,val)
                            r=out['records'][-1]
                            stage='Leser'
                            t=read(event['x'][0])
                            shown=measure(obs,r,t if n<10 else None,[tag,mode,key,factor])
                            if n==9:
                                frozen=a.first(*shown);check(frozen,r)
                            if n==10:
                                pred,target,res=finish(shown,frozen,r,t)
                                direct=(times[1]-times[0])*r['S']/(z['records'][-1]['S']*(t-times[1]))-1
                                contains(res['Fehler'],direct)
                                error=res['Fehler']
                                if error.norm()<=B//50:status='innen'
                                elif error.a>B//50 or error.b< -B//50:status='aussen'
                                else:status='offen'
                                outcomes[key]=dict(Status=status,Fehler=error,Direkt=direct,Prognose=pred['Prognose'],Ziel=res['d'])
                            cache[key]=(s,path,out,shown,frozen,times+[t])
                            records.append(dict(Faktor=factor,Reihe=tag+'/'+mode,Last=key,Anzeige=shown[-1],Ziel=target if n==10 else None))
                        except (ArithmeticError,AssertionError,ValueError)as e:
                            log[key]=dict(Status='gesperrt',Ort=n,Teil=stage,Grund=type(e).__name__)
                for k,v in log.items():
                    if len(k)==3:outcomes[k]=v
                assert len(outcomes)==8
                for k,v in outcomes.items():row[tag+'/'+mode+'/'+k]=v
        assert len(row)==448
        data[str(factor)]=row
        print('Faktor',factor,flush=True)
        for method in h.MODES:
            subset=[v for k,v in row.items()if k.split('/')[1]==method]
            good=[t['Fehler']for t in subset if 'Fehler'in t]
            print(method,len(good),hull(good) if good else '-',*[sum(t['Status']==s for t in subset)for s in ('innen','aussen','offen','gesperrt')])
    store('Transfer.json',data)
    compare('Transfermessungen.jsonl',b''.join(h.a.raw(r)+b'\n' for r in records))
    print('Transfer',len(records),'Präfixe',flush=True)
if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions erforderlich')
    run()
