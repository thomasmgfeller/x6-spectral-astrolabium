# SPDX-License-Identifier: Apache-2.0
"""Grenzfälle der Umschaltung, getrenntes Lesen und Dauergrenzen."""
import subprocess,tempfile,shutil,copy
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from winkeltest import *

def replay_edge(tag,b,data):
    seq,d,H=runfield(cases[tag],ZERO,30)
    z=f.initial()
    n=128
    signal=[];rates=[];ns=[]
    for i,(time,j,C) in enumerate(seq):
        eta=ONE/(32768 if i<b+2 else 65536)
        rates.append(eta)
        ns.append(n)
        z=advance(z,j,C,H,ONE/n,eta)
        row=z['records'][-1]
        signal=m.measure(signal,row,time if i<2 else None,[tag,b,n,i])
        for key,col in [('P','tempo'),('J','winkel'),('T','rad')]:
            for v,w in zip(row[key],signal[-1][col],strict=True):nearest(v,w)
        if i<2:nearest(time,signal[-1]['feld'])
        if i<32:n=reader.wahl(signal[0]['tempo'],[a['winkel']for a in signal],n)
    assert ns==data['N']==numtest.entscheidungen(signal)
    numtest.pruefe(seq,z['records'],H,ns,rates)
    values=reader.lesen(signal,32768,'Regel',b)
    last=signal[1]['feld']
    err=[]
    for i,v in enumerate(values):
        assert ns[i]==v['N']
        if i==0:continue
        assert v['Positiv']
        for f1,f2 in [('A','S'),('B','S'),('Aktiv','Aktiv'),('C','Feder')]:
            m.contains(v[f1],z['records'][i][f2])
        if i==1:continue
        cur=m.quant(seq[i][0])
        nearest(seq[i][0],cur)
        x=v['Schaetzung']/(reader.tick(cur)-reader.tick(last))-1
        last=cur
        m.contains(x,d[1]*z['records'][i]['S']/(z['records'][1]['S']*d[i])-1)
        limit=I(*(k*10**48 for k in data['Fehler'][i-2]))
        m.contains(limit,x)
        err.append(x)
    return dict(Fall=tag,Ab=b,Messung=signal,Lesung=values,Fehler=err)

def isolate(streams,edges):
    inputs=[];expected=[]
    for case in streams.values():
        for key,result in case.items():
            mode,e=key.split('-')
            inputs.append([result['Messung'],int(e),mode])
            expected.append(result['Lesung'])
    for item in edges:
        inputs.append([item['Messung'],32768,'Regel',item['Ab']])
        expected.append(enc(item['Lesung'],24))
    assert len(inputs)==208
    with tempfile.TemporaryDirectory() as name:
        d=Path(name)
        (d/'vorstudie').mkdir()
        for f1 in ('ablesen.py','vorstudie/lesung.py','vorstudie/intervall.py'):
            shutil.copyfile(D/f1,d/f1)
        text=''.join(json.dumps(row,separators=(',',':'))+'\n' for row in inputs)
        result=subprocess.run([sys.executable,'-I','-B','-S','ablesen.py'],text=True,
                             input=text,cwd=d,capture_output=True,check=True)
        assert [json.loads(line)for line in result.stdout.splitlines()]==expected
    print('PASS getrennte Ablesung, 208 Folgen, 6448 Schätzungen')

def broken(streams):
    a=streams['Z']['Regel-32768']['Messung']
    bad=0
    for i,key,val in [(2,'feld',10),(4,'Ziel',100),(1,'feld',a[0]['feld']),(3,'vorher',None),
                       (3,'winkel',[1,1]),(9,'rad',[]),(12,'tempo',[9,9]),(15,'n',17),
                       (28,'id',a[6]['id']),(30,'winkel',[100,200])]:
        x=copy.deepcopy(a)
        x[i][key]=val
        try:reader.lesen(x,32768,'Regel')
        except ValueError:bad+=1
    assert bad==10
    for i in (1,2,3,14,15,20,21,25,26,27,32):
        got=reader.lesen(a[:i],32768,'Regel')
        assert enc(got,24)==streams['Z']['Regel-32768']['Lesung'][:i]
    print('PASS zehn Negativtests und elf abgeschnittene Folgen')

def limits(c):
    counts={}
    for key in c['Z']:
        upper=0;largest=0
        for v in c.values():
            rows=v[key]['Kontakte']
            for a,b in zip(rows[-2]['Tempo'],rows[-1]['Tempo'],strict=True):
                dec=a[0]-b[1]
                assert dec>0
                # Ω_30 / (2J_30). Nach oben auf ein Millionstel gerundet.
                upper=max(upper,-(-b[1]*10**6//dec))
                largest=max(largest,-(-b[1]//dec))
        assert largest==(12 if key.startswith('Fest') else 9)
        counts[key]={'Quotient_1e6':upper,'Sperre_spaetestens_bei_fixem_K':30+largest}
    for v in c.values():
        for e in ['32768','65536']:
            for i,(a,b) in enumerate(zip(v['Regel-'+e]['Kontakte'][2:],v['Fest-'+e]['Kontakte'][2:],strict=True)):
                u,w=a['Direkt'],b['Direkt']
                assert max(u[0],w[0])<=min(u[1],w[1])
                if i<=13:assert a['Anzeige'][1]<b['Anzeige'][1]
                if i>=15:assert a['Anzeige'][1]>b['Anzeige'][1]
    return counts

if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions müssen aktiv sein.')
    signals=load(D/'daten/Signale.json')
    schedules=load(D/'daten/Eingriffe.json')
    borders=load(D/'daten/Zeitpunkt.json')
    edges=[]
    for g,summary in borders.items():
        b=summary['Spaetester']
        for entry in summary['Vergleich'][b-1:b+1]:
            tag=entry['MaxFall']
            n=entry['Ab']
            edges.append(replay_edge(tag,n,schedules[tag][n-1]))
    save('Grenzfaelle',edges)
    save('Schranken',limits(load(D/'daten/Vergleich.json')))
    isolate(signals,edges)
    broken(signals)
