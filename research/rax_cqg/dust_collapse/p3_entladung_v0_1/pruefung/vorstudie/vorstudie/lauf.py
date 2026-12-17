# SPDX-License-Identifier: Apache-2.0
"""Getrennte Schrittprozesse. Erst am Ende wird die Reaktion mit #552 verglichen."""
import sys,tempfile,subprocess,shutil,itertools,hashlib,json
from pathlib import Path
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))
from aufbau import *
D=ROOT/'daten'
def read(p):return json.loads(p.read_bytes())
def save(name,data,new):
    s=(json.dumps(data,default=str,sort_keys=True,ensure_ascii=False,indent=2)+'\n').encode()
    if new:(D/name).write_bytes(s)
    assert (D/name).read_bytes()==s,name
def checkfile(name):
    for line in (ROOT/name).read_text().splitlines():
        h,p=line.split('  ');assert hashlib.sha256((ROOT/p).read_bytes()).hexdigest()==h
def maxnorm(v):return max(x.norm()for x in v)
def delta(end,start,field='t'):
    return {a:un(item)-un(start[field][a])for a,item in end[field].items()}
def proc(child,*m):
    child.stdin.write(raw(m)+b'\n');child.stdin.flush()
    return json.loads(child.stdout.readline())
def inputlist():
    plan=read(ROOT/'Plan.json')
    assert plan['Feder_in_H']==[2,4]and plan['Orte']==[8,9,10]
    d=dict(zip('-0+',plan['Lasten'],strict=True))
    assert [Q(v) for v in d.values()]==[Q('-1e-6'),0,Q('1e-6')]
    return d,plan['Verfahren']
def run_one(child,n,m,mode,table):
    start=init(n,m)
    loads,_=inputlist()
    snapshot=seal(start)
    initial={'t':{},'u':{}}
    data={'':(start,initial,[],None)}
    seen={}
    for seq in itertools.product(loads,repeat=3):
        history=[]
        for i in range(3):
            key=''.join(seq[:i+1])
            old,carr,states,_=data[key[:-1]]
            cmd={'id':str(i+8),'L':loads[seq[i]]}
            if mode in ['Quelle','Bilanz']:
                if key in data:
                    states=data[key][2]
                else:
                    rec=evaluate(m,mode,states,cmd['L'])
                    states=states+[rec]
                cmd['x']=states[-1]['x']
            elif mode=='Eingang':
                cmd['last']=m['endkraft']if i==2 else [0,0]
            else:
                p=table[i]
                if mode[-1]=='1':p=dict(p,paar=[[[0,0],[0,0]]for _ in p['paar']])
                cmd['poly']=p
            token=seal([old,carr])
            out=proc(child,old,cmd,carr)
            assert seal([old,carr])==token
            rr,nxt,stock=out
            assert rr['davor']==seal(old)
            if key not in data:
                assert raw(out)==raw(transition(old,cmd,carr))
                if mode in ['Quelle','Bilanz']:
                    for v,x in zip(states[-1]['reaktion'],[rr['T'],rr['V']]):
                        assert un(v).meet(un(x))
                assert len(rr['F'])==[11,8,7][i]
                total=sum((un(x)for x in stock['t'].values()),ZERO)
                assert (total+sum((num(loads[v])for v in key),ZERO)).zero()
                assert total.width()<B//10**20
                data[key]=nxt,stock,states,rr
                seen[key]=seal(out)
            else:
                assert seal(out)==seen[key]
            history.append(seal(out))
        assert history==[seen[''.join(seq[:i])]for i in (1,2,3)]
    assert seal(start)==snapshot and len(seen)==39
    return data,seen
def summary(hist):
    # Ausgänge auf dem vollständigen Raster, kein Sollwertzugriff.
    rows={}
    for mode,d in hist.items():
        base=mode.rstrip('12')
        time=force=peak=tail=0
        for key,(state,c,_,r) in d.items():
            if not key:continue
            peak=max(peak,maxnorm(map(un,r['s'].values())))
            if len(key)==3:tail=max(tail,un(r['T']).norm())
            if mode not in ('Quelle','Bilanz','Eingang'):
                q=hist[base][key]
                time=max(time,(un(q[3]['x'][0])-un(r['x'][0])).norm())
                force=max(force,maxnorm(delta(c,q[1]).values()))
        rows[mode]=dict(fehler_t=time,fehler_p=force,auslenkung=peak,rest_t10=tail)
    return rows
def challenge(hist,m):
    result={}
    for mode,d in hist.items():
        base=d['000'][1]
        rows={}
        for a in range(3):
            for sign in ('-','+'):
                key='0'*a+sign+'0'*(2-a)
                tstep=d[key[:a+1]][3]
                change=delta(d[key][1],base)
                mat=delta(d[key][1],base,'u')
                force16=change['16']
                hold={k:pack(x)for k,x in change.items()if k in tstep['F']}
                dt=un(tstep['x'][0])-un(d['0'*(a+1)][3]['x'][0])
                assert (dt*num(sign+'1e-6')*(-1 if mode.startswith('Bilanz')else 1)).a>0
                if a==0:
                    ds=un(tstep['s']['16'])-un(d['0'][3]['s']['16'])
                    assert not ds.zero()and (2*un(m['start']['H'])*ds).meet(force16)
                    assert not (sum(change.values(),ZERO)-force16+num(sign+'1e-6')).zero()
                else:assert force16.zero()
                rows[str(a+8)+sign]=dict(zeit=hold,material=pack(mat[str(a+7)])if a else None,
                        dt=pack(dt),d16=pack(force16),dB=pack(-mat['10']),
                        rest=maxnorm(change[str(k)]for k in range(a+8,11)))
        result[mode]=rows
    return result
def experiment():
    src=read(OLD/'daten/Eingaben.json')
    assert len(src)==8
    loads,modes=inputlist()
    barrier={};detail={};report={};pred={};coeff={}
    with tempfile.TemporaryDirectory()as tmp:
        for name in ['intervall.py','schritt.py','aufnahme.py']:
            shutil.copyfile(ROOT/'zelle'/name,Path(tmp)/name)
        with subprocess.Popen([sys.executable,'-IBS','aufnahme.py'],cwd=tmp,stdin=subprocess.PIPE,stdout=subprocess.PIPE)as child:
            try:
                for tag,s in sorted(src.items()):
                    n=int(tag[:2]);m=dict(start=s['start'],endkraft=s['endkraft'])
                    t=coeff[tag]={mode:study(m,mode)for mode in ['Quelle','Bilanz']}
                    hist={};barrier[tag]={}
                    for mode in modes:
                        hist[mode],barrier[tag][mode]=run_one(child,n,m,mode,t.get(mode[:-1]))
                    report[tag]=summary(hist)
                    pred[tag]=challenge(hist,m)
                    if tag=='25_2042':
                        for mode,d in hist.items():
                            detail[mode]={key:dict(messung=r,speicher=h)for key,(_,h,_,r)in d.items()if key}
            finally:child.stdin.close()
            assert child.wait()==0
    return dict(Koeffizienten=coeff,Praefixe=barrier,Leitfall=detail,Pruefwerte=report,Einzellasten=pred)
if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions erforderlich')
    new='--generate'in sys.argv
    checkfile('Methodenstand.sha256')
    out=experiment()
    for k,v in out.items():save(k+'.json',v,new)
    print('PASS 8 Präparationen × 7 Verfahren × 27 Lastfolgen · 4536 Einzelschritte · 2184 verschiedene Präfixe nach Verfahren und Fall',flush=True)
    if '--nur-kern'in sys.argv:sys.exit(0)
    checkfile('Vorvergleich.sha256')
    from kontrolle import compare
    save('Vergleich.json',compare(out),new)
