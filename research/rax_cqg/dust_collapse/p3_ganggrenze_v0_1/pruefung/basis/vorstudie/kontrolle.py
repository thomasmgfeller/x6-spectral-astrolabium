# SPDX-License-Identifier: Apache-2.0
"""Liest gespeicherte Messungen in einem eigenen Prozess ohne Feldprogramm."""
import sys,subprocess,tempfile,shutil,json,hashlib
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from reihen import *
import anker
from lesung import tick,read,forecast

def fail(fn):
    try:fn()
    except ValueError:return
    raise AssertionError('Beschädigte Eingabe akzeptiert')

def unpack(x):return I(x[0]*10**48,x[1]*10**48)

def layout(tag):
    # Prüfe die beiden für die Abschätzung benötigten Kontaktanteile.
    p=cases[tag]
    H=old.read(p['H'])
    p,_,row,_=old.cell(p,ZERO,Band,False,'8')
    assert sorted((k,i) for k,v,i in p['active'] if i<2)==[('7',1),('8',0)]
    t={k:old.read(v) for k,v,i in p['active']}
    _,_,r,_=old.cell(p,ZERO,Band,False,'9')
    assert r['parent']=='8' and old.h.a.gM.b<B
    t9,v,u=map(old.read,r['x'])
    w=old.S*(1+v)
    assert t9.a>t['8'].b and t['8'].a>t['7'].b and w.a>0
    a=2*H*old.read(r['s']['8'])
    b=old.read(r['F']['7'])
    f.meet(a,-(1+old.h.a.gM)*w*(t9-t['8']))
    f.meet(b,9*w*(t9-t['7']))
    assert 81*sq(a).b<=4*sq(b).a
    j,C=f.arrivals(r,H,9,Band)
    assert (4*H*C).b<(4*old.energy(j)).a
    return H

def call(tmp,name,seq):
    data=''.join(json.dumps(d,separators=(',',':'))+'\n' for d in seq)
    result=subprocess.run([sys.executable,'-B','-I','-S',name+'.py'],cwd=tmp,
                          input=data,text=True,capture_output=True,check=True)
    return [json.loads(s)for s in result.stdout.splitlines()]

def run():
    assert hashlib.sha256((ROOT/'Anker.json').read_bytes()).hexdigest()==(ROOT/'Anker.sha256').read_text().split()[0]
    y=load(ROOT/'daten/Signale.json');r=load(ROOT/'daten/Reihen.json');a=load(ROOT/'daten/Anschluss.json')
    requests=[];want=[];stops=[];extras=[];anchors=[];bounds={}
    assert set(y)==set(r)==set(a)==set(cases)
    for tag,tests in y.items():
        H=layout(tag)
        assert H.pack(24)==a[tag]['H']
        for key,t in tests.items():
            e=int(key)
            inputs=t['Messung'][:];answer=t['Lesung'][:];targets=t['Ziele'][:]
            assert len(inputs)==20==len(answer)+1==len(targets)+2
            if e in (32768,65536):
                rest=a[tag]['Signale'][key]
                inputs+=rest['Messung'];answer+=rest['Lesung'];targets+=rest['Ziele']
                trial=a[tag]['Verlauf'][key]
                assert len(inputs)==(22 if tag=='116_17/4' else 21)
                assert trial['Sperre']==contact(len(inputs))
                for pos,rec in enumerate(trial['Zeiger'],19):
                    z=forecast(inputs[0]['tempo'],[u['winkel'] for u in inputs[1:pos+1]])
                    assert rec['Abgelesen']==enc(z,24)
                    assert all(x.b<0 for x in z)==(pos==len(inputs)-1)
                stops.append(trial['Sperre'])
            if e==131072:
                seq=r[tag]['Versuch'][key]['Kontakte']
                anchors.append([u['rad']for u in inputs[1:]])
                U=anker.anker(unpack(seq[0]['C']),unpack(seq[0]['Mitte']))
                assert H.b<=U<1860*B
                floor=[anker.minimum(U,unpack(c['Mitte'])) for c in seq]
                assert min(floor)>3299*10**63
                bounds[tag]={'Hmax':U,'Cmin':floor}
            requests.append([inputs,128,e])
            want.append((answer,targets))
        if groups[tag]=='Basis':
            for n in [32,64,128,256]:
                extras.append([archive(tag)[2][str(n)+'_32768']['Messung'],n,32768])
    assert len(stops)==78 and stops.count('X19')==76 and stops.count('X20')==2
    # Unveränderte Kopien der beiden Rechenmodule, keine Modell- oder Ergebnisdateien.
    with tempfile.TemporaryDirectory() as tmp:
        for name in ('lesung.py','intervall.py'):shutil.copyfile(ROOT/name,Path(tmp)/name)
        results=call(tmp,'lesung',requests+extras)
        assert len(results)==216
        shutil.copyfile(ROOT/'anker.py',Path(tmp)/'anker.py')
        mem=call(tmp,'anker',anchors)
    for tag,seq in zip(y,mem,strict=True):
        for (um,fm),lo in zip(seq,bounds[tag]['Cmin'],strict=True):
            assert um<=bounds[tag]['Hmax'] and fm>=lo
        bounds[tag].update(Hmax_0=seq[0][0],Cmin_0=[q[1] for q in seq])
    for rows,(ans,goals),args in zip(results[:156],want,requests,strict=True):
        assert rows==[{k:v for k,v in t.items() if k!='Fehler'}for t in ans]
        prev=args[0][1]['feld']
        for out,x,target in zip(rows[1:],ans[1:],goals,strict=True):
            err=unpack(out['Schaetzung'])/(tick(target)-tick(prev))-1
            ref=unpack(x['Fehler'])
            assert abs(err.a-ref.a)<4*10**48 and abs(err.b-ref.b)<4*10**48
            prev=target
    assert sum(len(rows) for rows in results[156:])==765
    assert all(t['Positiv'] for rows in results[156:] for t in rows)
    assert len(extras)==60
    # Negativtests bei ansonsten gültigem Präfix.
    a0,b0,c0=requests[0][0][:3];K=ONE/128;eta=ONE/requests[0][2]
    g=read([a0],b0,K,eta,None)['Gang']
    for bad in [dict(c0,feld=10),dict(c0,vorher=a0['id']),dict(c0,tempo=[2,2]),dict(c0,winkel=b0['winkel']),
                dict(c0,rad=c0['rad'][:-1]),dict(c0,rad=[-1]+c0['rad'][1:]),
                dict(c0,rad=[c0['rad'][0]+10000]+c0['rad'][1:])]:
        fail(lambda:read([a0,b0],bad,K,eta,g))
    fail(lambda:read([a0],b0,K,eta,g))
    fail(lambda:read([a0,b0],c0,K,eta,None))
    fail(lambda:anker.anker(I(-1,1),ONE))
    write('Anker',bounds)
    print('PASS Leser ohne Feldprogramm, 60 archivierte Folgen und 156 vollständige Testfolgen,',
          sum(len(t)-1 for t in results[:156]),'Zeitvergleiche, 10 Negativtests')
    print('PASS 39 Radanker an 9, 741 Kontaktgrenzen, 76 Sperren an X19 und 2 an X20')
if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions erforderlich')
    run()
