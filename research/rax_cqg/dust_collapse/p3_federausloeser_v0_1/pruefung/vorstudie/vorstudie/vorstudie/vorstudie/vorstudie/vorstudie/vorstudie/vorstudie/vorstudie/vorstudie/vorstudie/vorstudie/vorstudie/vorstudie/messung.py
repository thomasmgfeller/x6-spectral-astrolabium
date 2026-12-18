# SPDX-License-Identifier: Apache-2.0
"""Zeitpakete erzeugen. Auswertung ohne Gewichte oder Materialangaben. Danach Validierung."""
from pathlib import Path
import sys,json,hashlib,subprocess,tempfile,shutil
from collections import Counter
from fractions import Fraction as Q
from math import floor,ceil
ROOT=Path(__file__).resolve().parent
BASE=ROOT/'vorstudie'
sys.path.insert(0,str(BASE))
from versuch import references,raw,fmt,kette,project
from eichung import lesen as L
B=10**48
MAIN=('A47','D34','F46')
PROFILES=('A17','A25','A28','A30','A35','A40','A43','A45','A46','A47','D25','D31','D33','D34','F24','F30','F40','F44','F45','F46','R47')
def refs():
    for k,n,X,kap,r,kr in references():
        yield k,n,X,kap,(Q('1e-62') if r==Q('1e-38')else r),(Q('1e-62')if kr else Q(0))
def make(x,r,tag):
    W=2054 if tag[0]=='R'else 2042
    d=int(tag[1:])
    def rounded(q,d,r):
        a=fmt(q,d)
        assert abs(q-Q(a))+r<Q(1,2*10**d),(tag,d,float(q))
        return a
    nodes=((1,2)if tag[0]=='F'else ())+L.TIMES
    y=dict(zeiten={str(i):rounded(Q(x[i]),d,r)for i in nodes},fehler='5e-'+str(d+1),W=W)
    if tag[0]=='D':y.update(differenz=rounded(Q(x[17])-Q(x[20]),48,2*r),differenzfehler='5e-49')
    if tag[0]=='F':y['feder']=2**56
    return y
def dataset():
    spring=json.loads((ROOT/'Federn.json').read_bytes())
    packets={};lookup={}
    for k,n,X,p,r,kr in refs():
        for tag in PROFILES:
            if tag.startswith('F'):
                assert spring[k]['n']==n
                x=spring[k]['X'];rr=Q(spring[k]['radius'])
            else:x=X[2 if tag[0]=='R' else 1];rr=r
            y=make(x,rr,tag)
            line=json.dumps(y,sort_keys=True,separators=(',',':'))
            h=hashlib.sha256(line.encode()).hexdigest()
            assert packets.setdefault(h,line)==line
            lookup[k,tag]=h
    assert len(lookup)==63*len(PROFILES)
    return packets,lookup
def isolate(packets,jobs):
    with tempfile.TemporaryDirectory() as d:
        for name in ('zeiten.py','intervall.py','stapel.py','struktur.json'):
            shutil.copyfile(ROOT/'leser'/name,Path(d)/name)
        keys=sorted(packets)
        payload=''.join(packets[k]+'\n' for k in keys)
        cmd=[sys.executable,'-I','-B','-S']
        result=subprocess.check_output(cmd+['stapel.py',str(jobs)],cwd=d,input=payload.encode())
        output=dict(zip(keys,map(json.loads,result.splitlines()),strict=True))
        for k in ('n','kappa','gewichte','kraefte','kennung','8','9','10','21','23','T'):
            y=json.loads(packets[keys[0]])
            (y['zeiten'] if k in ('8','9','10','21','23','T')else y)[k]='0'
            v=subprocess.run(cmd+['zeiten.py'],cwd=d,input=raw(y).encode(),capture_output=True)
            assert v.returncode and b'ValueError'in v.stderr
        return output
def after(y,res):
    # Wie #545. Bei der Federprobe sind 1 und 2 echte Zeitintervalle.
    t={0:L.box(0),1:L.box(1),2:L.box(2+Q(32,L.K))}
    t.update({int(i):L.box(u,Q(y['fehler']))for i,u in y['zeiten'].items()})
    w={j:L.box(Q(1,8))for j in range(4)}
    w.update({j:L.box(0)for j in L.Z});w[7]=L.box(L.S)
    w.update({int(i):L.Box(Q(a,B),Q(b,B))for i,(a,b)in res['gewichte'].items()})
    answers=[L.one(n,t,w,None)for n in (25,26)]
    a=[g for g,s in answers if g is not None]
    assert a
    return L.Box(min(k.a for k in a),max(k.b for k in a))
def cover(pair,v,r):
    a,b=pair
    assert a<=(Q(v)-r)*B<=(Q(v)+r)*B<=b
    return b-a
def run(jobs):
    packets,lookup=dataset()
    print('Eingaben',len(lookup),'verschieden',len(packets),flush=True)
    out=isolate(packets,jobs)
    spring=json.loads((ROOT/'Federn.json').read_bytes())
    summary={};details={};samples={};why={};delta=[];change=[]
    for k,n,X,kap,r,kr in refs():
        entry={}
        tm=[kette.rounded(Q(X[3][i]),r,19)for i in kette.mask()[1]]
        truth=Q(X[3][n+9])-Q(X[3][n+8])
        assert abs(truth)>2*r
        ds=abs(Q(X[1][17])-Q(X[1][20]))
        delta.extend([floor((ds-2*r)*B),ceil((ds+2*r)*B)])
        df=max(abs(Q(spring[k]['X'][n+i])-Q(X[1][n+i]))for i in L.WEIGHTS)
        ch=r+Q(spring[k]['radius']);change.extend([floor((df-ch)*B),ceil((df+ch)*B)])
        for tag in PROFILES:
            row=summary.setdefault(tag,dict(ok=0,ein_zweig=0,breite={str(i):0 for i in L.WEIGHTS},
                  kappa_max=0,kappa_ziel=0,entschieden=0,gemeinsam_max=0,gemeinsam_ziel=0))
            h=lookup[k,tag];y=json.loads(packets[h]);res=out[h]
            if 'offen'in res:
                why.setdefault(tag,Counter())[res['offen']]+=1
                assert tag not in MAIN+('R47',)
                continue
            if tag[0]=='F':
                x=spring[k]['X'];rr=Q(spring[k]['radius']);assert res['kappa'] is None
            else:x=X[2 if tag[0]=='R' else 1];rr=r
            assert set(res['gewichte'])=={str(i)for i in L.WEIGHTS}
            valid=[n0 for n0,s in res['zweige'].items()if s['status']=='Kandidat']
            assert len(res['zweige'])==4 and any(int(a[:2])==n for a in valid)
            row['ok']+=1;row['ein_zweig']+=int(res['anzahl']==1)
            for i,pair in res['gewichte'].items():
                width=cover(pair,x[n+int(i)],rr)
                row['breite'][i]=max(row['breite'][i],width)
            cover(res['x'],x[n+10],rr)
            if res['kappa'] is not None:
                kw=cover(res['kappa'],kap,kr)
                row['gemeinsam_max']=max(row['gemeinsam_max'],kw)
                row['gemeinsam_ziel']+=int(kw<=10**33)
            ki=after(y,res)
            assert ki.a<=kap-kr<=kap+kr<=ki.b
            kw=ceil(ki.width()*B)
            row['kappa_max']=max(row['kappa_max'],kw);row['kappa_ziel']+=int(kw<=10**33)
            sign=project(tm,ki.a,ki.b,truth,r)
            row['entschieden']+=int(sign!='?')
            if tag in MAIN+('R47',):
                assert len(valid)==res['anzahl']==1
                assert valid[0]==('25-+'if n==25 else '26++')
                entry[tag]=dict(**res,nachrechnung=ki.pack(48),zeichen=sign)
                if k=='V25-'and tag in MAIN:
                    samples[tag]=y;samples[tag+'_Ausgabe']=res
        assert max(entry[u]['nachrechnung'][0]for u in entry)<=min(entry[u]['nachrechnung'][1]for u in entry)
        details[k]=dict(n=n,vorzeichen='+'if truth>0 else '-',proben=entry)
    for tag,row in summary.items():
        print(tag,row['ok'],row['ein_zweig'],max(row['breite'].values())/B,row['kappa_max']/B,row['kappa_ziel'],row['entschieden'],row['gemeinsam_ziel'],why.get(tag,''),flush=True)
    pairs={}
    for n in (25,26):
        key='V'+str(n)
        a,b=key+'-',key+'+'
        assert lookup[a,'A17']==lookup[b,'A17']
        left,right=[next(q for q in refs()if q[0]==name)for name in (a,b)]
        diffs={}
        for i in L.WEIGHTS:
            gap=abs(Q(left[2][1][n+i])-Q(right[2][1][n+i]))-left[4]-right[4]
            diffs[str(i)]=floor(gap*B)
        pairs[key]=dict(min_abstand=diffs,eingabe=json.loads(packets[lookup[a,'A17']]))
    return dict(skala='1e-48',auswertungen=len(lookup),verschieden=len(packets),profile=summary,
                offen=why,paare=pairs,delta17_20=[min(delta),max(delta)],max_aenderung_je_fall=[min(change),max(change)]),details,samples
if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions erforderlich')
    report,details,samples=run(int(sys.argv[1]))
    for name,v in {'Ergebnisse':report,'Einzelfaelle':details,**{'beispiele/'+k:w for k,w in samples.items()}}.items():
        f=ROOT/(name+'.json')
        if '--generate'in sys.argv:f.write_text(raw(v))
        assert f.read_bytes()==raw(v).encode(),name
    print('PASS alle ermittelten Intervalle und Vorzeichen · 11 negative Eingabetests')
