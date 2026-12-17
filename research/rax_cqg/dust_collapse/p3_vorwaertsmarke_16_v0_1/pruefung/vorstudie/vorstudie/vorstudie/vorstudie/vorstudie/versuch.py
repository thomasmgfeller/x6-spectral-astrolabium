# SPDX-License-Identifier: Apache-2.0
"""Herstellung der Anzeigen, abgetrennte Eichung und nachgelagerte Prüfung."""
import hashlib,json,sys,subprocess,tempfile,shutil
from pathlib import Path
from fractions import Fraction as Q
from math import ceil,floor
from collections import Counter
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'vorstudie'/'lokal'))
import kette
from path import ref,controls,K,Z
PLAN=json.loads((ROOT/'Plan.json').read_text())
TIMES=(3,4,5,6,7,11,12,13,14,15,16,17,18,19,20,22)
WEIGHTS=(4,11,12,13,14,16,18,19)
UNIT=10**37
def raw(o):return json.dumps(o,sort_keys=True,indent=2,ensure_ascii=False)+'\n'
def references():
    for name,(item,_,r)in ref().items():
        yield name,item['n'],item['X'],Q(item['params'][0]),r,r if item['group']in ('Time','Fix')else Q(0)
    for folder,i in [(ROOT/'vorstudie/gegenprobe/contrast.json',True),(ROOT/'zusatz.json',False)]:
        for name,item in json.loads(folder.read_text()).items():
            x=item['X'];X=[x[3]]+x[:3] if i else x
            yield name,item['n'],X,Q(item['p'][0]),Q(item['radius']),Q(0)
def group(k):return 'C4'if k.startswith('C')else 'H8' if k.startswith('H')else 'S51'
def fmt(y,d):
    i=round(y*10**d);z=str(abs(i)).zfill(d+1)
    return ('-' if i<0 else '')+z[:-d]+'.'+z[-d:]
def early(n,x,r,mode,d):
    def val(u,h,extra=Q(0)):
        z=fmt(u,d)
        assert abs(Q(z)-u)+h<Q(1,2*10**d)+extra,(n,d,z,u,h)
        return z
    err='5e-'+str(d+1)
    y=dict(zeiten={str(i):val(Q(x[i]),r) for i in TIMES},gewichte={str(i):val(Q(x[n+i]),r)for i in WEIGHTS},zeitfehler=err,gewichtsfehler=err)
    if mode=='B':
        # Nur die vier Zeitkoordinaten an den Stellern werden verwendet.
        full=[Q(0)]*23
        for j in Z:full[j]=Q(x[j])
        # B12 enthält Grenzfälle an der halben Zelle. Gleiche Reserve für alle Kräfte und Fälle.
        extra=Q("5e-32") if d==12 else Q(0)
        y.update(kraefte={str(i):val(t,2*K*r,extra)for i,t in zip(Z,controls(full))if i in (15,17,22)},kraftfehler=str(Q(err)+extra))
    return y
def digest_line(y):return hashlib.sha256(y.encode()).hexdigest()
def suites():
    data={};ids={}
    for k,n,X,_,r,_ in references():
        specs=[(1,z+str(d)) for z in ('A','B')for d in PLAN[z]]+[(2,tag) for tag in PLAN['separate_control']]
        for ix,tag in specs:
            y=early(n,X[ix],r,tag[0],int(tag[1:]))
            line=json.dumps(y,sort_keys=True,separators=(',',':'))
            h=digest_line(line)
            assert data.setdefault(h,line)==line
            ids[k,tag if ix==1 else 'R'+tag]=h
    return data,ids
def isolated(data,jobs):
    with tempfile.TemporaryDirectory()as tmp:
        for f in ['lesen.py','stapel.py','struktur.json']:
            shutil.copyfile(ROOT/'eichung'/f,Path(tmp)/f)
        keys=sorted(data)
        content=''.join(data[h]+'\n' for h in keys)
        cmd=[sys.executable,'-I','-B','-S','stapel.py',str(jobs)]
        r=subprocess.run(cmd,cwd=tmp,input=content.encode(),stdout=subprocess.PIPE,check=True)
        out=dict(zip(keys,[json.loads(v)for v in r.stdout.splitlines()],strict=True))
        # Unzulässige Kanäle werden zurückgewiesen, selbst wenn die übrigen Daten stimmen.
        for field,channel in [('zeiten','8'),('zeiten','9'),('zeiten','10'),('gewichte','8'),('zeiten','21'),('zeiten','23'),('','kappa'),('','n')]:
            y=json.loads(data[keys[0]])
            if field:y[field][channel]="0"
            else:y[channel]="0"
            fail=subprocess.run([sys.executable,'-I','-B','-S','lesen.py'],cwd=tmp,input=raw(y).encode(),capture_output=True)
            assert fail.returncode and b'ValueError:'in fail.stderr
    return out
def project(times,lo,hi,true,rad):
    vals,diags=kette.lesen(times,kette.I(lo,hi))
    b=vals[9]-vals[8]
    assert b.a<=true-2*rad<true+2*rad<=b.b
    s=b.result()[-1]
    assert s=='?'or (s=='+')==(true>0)
    return s
def run(jobs):
    data,ids=suites()
    print(len(ids),'Pakete,',len(data),'verschiedene Meldungen',flush=True)
    estimates=isolated(data,jobs)
    results={};stats={};truth={}
    for k,n,X,kappa,r,kr in references():
        groupid=group(k)
        x=list(map(Q,X[3]));D=x[n+9]-x[n+8]
        t=[kette.rounded(x[i],r,PLAN['target_clock_digits'])for i in kette.mask()[1]]
        assert abs(D)>2*r
        truth[k]=(kappa,kr)
        outcome={};baseline=project(t,Q(50),Q(160),D,r)
        for name,tag in ids:
            if name!=k:continue
            key=ids[k,tag];entry,checks=estimates[key]
            assert entry is not None and checks[str(n)]=='Kandidat' and checks[str(51-n)]=='Ordnung',(k,tag,checks)
            lo,hi=map(lambda i:Q(i,UNIT),entry)
            assert lo<=kappa-kr<=kappa+kr<=hi,(k,tag,float(lo),float(kappa),float(hi))
            width=entry[1]-entry[0]
            answer=project(t,lo,hi,D,r)
            row=stats.setdefault(tag,{}).setdefault(groupid,dict(count=0,decided=0,narrow=0,max_width=0,min_width=110*UNIT))
            row['count']+=1;row['decided']+=int(answer!='?')
            row['narrow']+=int(width<=10**22)
            row['max_width']=max(row['max_width'],width)
            row['min_width']=min(row['min_width'],width)
            outcome[tag]=dict(kappa=entry,sign=answer)
        for tag in PLAN['separate_control']:
            (a,b),(c,d)=[outcome[key]['kappa'] for key in (tag,'R'+tag)]
            assert max(a,c)<=min(b,d)
        results[k]=dict(group=groupid,n=n,truth='+' if D>0 else '-',without_kappa=baseline,readings=outcome)
    assert len(results)==63
    pairs={}
    for n in (25,26):
        name='V'+str(n)
        a,b=name+'-',name+'+'
        ka,ra=truth[a];kb,rb=truth[b]
        delta=abs(ka-kb)
        assert delta-ra-rb>Q('2.18e-14')
        same=[tag for tag in results[a]['readings'] if ids[a,tag]==ids[b,tag]]
        assert 'A17'in same
        pairs[name]=dict(equal=same,delta=[floor((delta-ra-rb)*UNIT),ceil((delta+ra+rb)*UNIT)],
            common_A17=json.loads(data[ids[a,'A17']]))
    for tag,s in stats.items():
        print(tag, [v['decided']for g,v in sorted(s.items())],sum(v['narrow']for v in s.values()),'width',max(v['max_width']for v in s.values())/UNIT,flush=True)
    print('baseline',Counter((r['group'],r['without_kappa'])for r in results.values()))
    samples={}
    for tag in ('A17','B26','A30'):
        h=ids['V25-',tag]
        samples[tag]=dict(packet=json.loads(data[h]),result=dict(kappa_1e_minus37=estimates[h][0],tests=estimates[h][1]))
    return dict(unit='1e-37',packets=len(ids),distinct=len(data),summary=stats,collisions=pairs,cases=results),samples
if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions erforderlich.')
    output,samples=run(int(sys.argv[1]))
    docs={'Ergebnisse.json':output}
    for tag,z in samples.items():
        docs['beispiele/'+tag+'.json']=z['packet'];docs['beispiele/'+tag+'_Ausgabe.json']=z['result']
    for name,v in docs.items():
        f=ROOT/name
        if '--generate'in sys.argv:f.write_text(raw(v))
        assert f.read_bytes()==raw(v).encode(),name
    print('PASS 63 Fälle · zwei Eichverfahren · 8 Ausschlusskontrollen · 19-stellige Zielzeiten')
