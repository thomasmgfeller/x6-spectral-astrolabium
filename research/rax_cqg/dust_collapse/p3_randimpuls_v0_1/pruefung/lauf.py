# SPDX-License-Identifier: Apache-2.0
"""Offline-Ablauf. Schrittdaten kommen in zeitlicher Reihenfolge, dann folgt der Zielvergleich."""
import sys,json,shutil,tempfile,subprocess,hashlib
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from aufbau import *
from momente import linear
def lock():
    for row in (ROOT/'Methodenstand.sha256').read_text().splitlines():
        h,p=row.split('  ');assert hashlib.sha256((ROOT/p).read_bytes()).hexdigest()==h
    for row in (ROOT/'Methodenstand_vor_Kontrolle.sha256').read_text().splitlines():
        h,p=row.split('  ');f=(ROOT/p).read_bytes()
        if p=='kern/rand.py':
            f=f.replace(b"(U-base['H']*(u-sol[5]))",b"(U-base['H']*(sol[5]-u))")
        assert hashlib.sha256(f).hexdigest()==h
def send(child,r):
    child.stdin.write(json.dumps(r)+'\n');child.stdin.flush()
    return json.loads(child.stdout.readline())
def scenario(p,end,actions,child=None):
    base=start(p);prefix=[]
    if child:assert send(child,{'start':p})==dict(impuls=pack(base['R']),eingang=seal(p))
    for i in Z:
        command={'last':actions.get(i,'0')}
        if end is not None:command['endkraft']=end
        try:r=step(base,prefix,command)
        except ArithmeticError as exc:
            if child:raise
            return dict(offen=str(exc),ort=i)
        if child:assert send(child,command)==r
        assert r['vorher']==seal(prefix)
        prefix.append(r)
    return prefix
def dtime(row,ref):
    return unpack(row['x'][0])-unpack(ref['x'][0])
def late(p,force,child):
    ref=scenario(p,force,{},child)
    runs={'frei':ref}
    for j in plan['Orte']:
        for a in plan['Last']:
            key=str(j)+('+'if Q(a)>0 else '-')
            result=scenario(p,force,{j:a},child)
            assert raw(result[:j-8])==raw(ref[:j-8])
            for i in range(j-8,3):
                delta=dtime(result[i],ref[i])
                assert (delta*num(a)*(1 if force else -1)).a>0
            runs[key]=result
    return runs
def calculate(inputs):
    results={}
    with tempfile.TemporaryDirectory()as tmp,tempfile.TemporaryDirectory()as alt:
        for name in ['intervall.py','vertrag.json','rand.py','leser.py']:
            shutil.copyfile(ROOT/'kern'/name,Path(tmp)/name)
        for name in ['intervall.py','vertrag.json','rand.py','momente.py','seiten.json']:
            shutil.copyfile(ROOT/'kern'/name,Path(alt)/name)
        cmd=[sys.executable,'-I','-B','-S']
        with subprocess.Popen(cmd+['leser.py'],cwd=tmp,stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True)as process:
            try:
                for tag in sorted(inputs):
                    msg=inputs[tag];p=msg['start'];force=msg['endkraft']
                    run=dict(impuls=pack(start(p)['R']),eingang=seal(p))
                    for mode,end in [('Impuls',None),('Endkraft',force)]:
                        run[mode]=late(p,end,process)
                    run['rundung']={}
                    for digits,p0 in msg['rundung'].items():
                        run['rundung'][digits]={}
                        for mode,end in [('Impuls',None),('Endkraft',force)]:
                            rec=scenario(p0,end,{})
                            run['rundung'][digits][mode]=rec if isinstance(rec,dict)else dict(zeiten=[z['x'][0]for z in rec])
                    results[tag]=run
                # Zugriff auf die unabhängigen Frühmessungen erst nach den beiden Verfahren.
                for tag in sorted(inputs):
                    vals=inputs[tag]['kontrolle']
                    rec=json.loads(subprocess.check_output(cmd+['momente.py'],input=raw(vals),cwd=alt))
                    assert rec==linear(vals)
                    results[tag]['momente']=rec
            finally:process.stdin.close()
            assert process.wait()==0
    return results
def prepare(z,n,W):
    p,force=packet(n,z)
    return dict(start=p,endkraft=force,kontrolle=extra(n,W,z),
                rundung={str(d):packet(n,z,d)[0]for d in plan['Aufloesung']})
def challenge(z,n,W):
    # Manipulation späterer und seitlicher Daten. Kein Eingabefeld darf sich ändern.
    msg=prepare(z,n,W)
    k=json.loads(raw(z))
    for i in range(len(k['x'])):
        if i not in P and i-n not in P:k['x'][i]='GESPERRT'
    assert prepare(k,n,W)==msg
    p=msg['start']
    for i in (8,9,10,21):
        try:start(dict(p,zeit={**p['zeit'],str(i):[0,0]}))
        except AssertionError:continue
        raise AssertionError('Zusatzfeld')
    for item in [dict(p,endkraft=msg['endkraft']),dict(p,n=n),dict(p,W=W)]:
        try:start(item)
        except AssertionError:continue
        raise AssertionError('Zusatzfeld')
    return msg
def effect(seq,ref):
    return [pack(dtime(r,s))if r!=s else [0,0] for r,s in zip(seq,ref)]
def comparison(inputs,out,src):
    # Erst hier werden die Referenzzeiten für den Vergleich abgefragt.
    data={}
    for tag,r in out.items():
        n,W=map(int,tag.split('_'));old=src[tag]
        def truth(i):return unpack(boxq(Q(old['x'][i]),RAD))
        times=[truth(i) for i in Z];weights=[truth(n+i)for i in Z]
        U=[truth(2*n+i)for i in range(3)]
        assert unpack(r['momente']['impuls']).meet(unpack(r['impuls']))
        end=unpack(inputs[tag]['endkraft'])
        for i in range(3):
            assert times[i].meet(unpack(r['momente']['zeiten'][i]))
            assert weights[i].meet(unpack(r['momente']['gewichte'][i]))
        assert unpack(r['momente']['gewichte'][-1]).meet(truth(2*n-1))
        summary=dict(impuls=r['impuls'],soll=list(map(pack,times)),momente=r['momente']['zeiten'])
        for mode in plan['Rand']:
            runs=r[mode];ref=runs['frei']
            for j,s in enumerate(ref):
                assert times[j].meet(unpack(s['x'][0])) and weights[j].meet(unpack(s['w']))
                assert U[j].meet(unpack(s['x'][2]))
            assert (unpack(ref[-1]['reaktion'][1])+end).zero()
            zeroerr=[(unpack(s['x'][0])-v).norm() for s,v in zip(ref,times)]
            summary[mode]=dict(grenzen=zeroerr,antworten={})
            for setting,rec in runs.items():
                if setting=='frei':continue
                delta=effect(rec,ref)
                # Je nach erstem Eingriff verletzt mindestens eine frühere Gleichung
                # des alten Systems die zuvor vorliegende Stationarität.
                j=int(setting[:-1])
                i={8:16,9:12,10:18}[j]
                def jump(seq):
                    return -8*unpack(seq[j-8]['w'])*(unpack(seq[j-8]['x'][0])-truth(i))
                diff=jump(rec)-jump(ref)
                assert not diff.zero()
                newend=-unpack(rec[-1]['reaktion'][1])-end
                if mode=='Impuls':assert not newend.zero()
                else:assert newend.zero()
                summary[mode]['antworten'][setting]=dict(delta=delta,frueher=i,rest=pack(diff),delta_endkraft=pack(newend))
        for d,k in r['rundung'].items():
            for mode,t in k.items():
                if 'zeiten'in t:
                    assert all(a.meet(unpack(v))for a,v in zip(times,t['zeiten'],strict=True))
        summary['rundung']=r['rundung']
        data[tag]=summary
    return data
def main():
    if not __debug__:raise SystemExit('Assertions erforderlich')
    lock()
    def save(name,x):
        f=ROOT/'daten'/name
        if '--generate' in sys.argv:f.write_bytes(raw(x))
        assert f.read_bytes()==raw(x),name
    src=sources()
    messages={tag:challenge(z,*map(int,tag.split('_')))for tag,z in src.items()}
    save('Eingaben.json',messages)
    print('PASS 4 Archivfälle und 4 zusätzliche Gleichgewichte · 8 Zielmaskierungen und 56 abgewiesene Zusatzfelder',flush=True)
    out=calculate(messages)
    save('Vorhersagen.json',out)
    save('Siegel.json',dict(eingaben=seal(messages),vorhersagen=seal(out)))
    print('PASS 112 zeitlich gestaffelte Versuche · 336 Schritte · 96 Einzelstörungen · 8 unabhängige lineare Kontrollen',flush=True)
    data=comparison(messages,out,src)
    save('Vergleich.json',data)
    save('Zusatz.json',{t:z for t,z in src.items()if int(t.split('_')[1])in plan['Zusatz']})
    print('PASS 24 Referenzzeiten in je 3 Verfahren · Gewichte und Randfelder geprüft · 96 Verletzungen früherer Stationarität nachgewiesen')
    print('PASS 5 Datendateien bytegleich · P3 HOLD')
if __name__=='__main__':main()
