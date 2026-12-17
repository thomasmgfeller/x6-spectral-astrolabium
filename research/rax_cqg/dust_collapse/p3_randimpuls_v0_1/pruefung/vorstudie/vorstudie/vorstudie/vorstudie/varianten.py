# SPDX-License-Identifier: Apache-2.0
"""Alle Kombinationen vollständig lösen, nur Zeitmessungen an die Inversion geben."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from modellversuch import *
from raster import BASIS,A,B,C,code,name,settings,plan
import csv,io,hashlib
from multiprocessing import Pool
from statistics import median
import tempfile,shutil,subprocess
from time import monotonic
UNIT=10**48
SELECT=[BASIS,A,B,C]
def generate(args):
    label,W=args
    q=Versuch(label,W)
    rows=[]
    for pair in settings(W):
        x,alpha,beta=q.state(pair)
        cap=norm(controls(x))+2*K*RAD
        assert cap<Q('1e-7'),(label,pair,float(cap))
        y=q.packet(x,pair)
        w=[x[q.n+j]for j in WEIGHTS]
        orig=[q.x[q.n+j] for j in WEIGHTS]
        dev=[abs(v-o)for v,o in zip(w,orig)]
        # Nach oben gerundete Abweichungen, Referenzradien eingeschlossen.
        bias=[ceil((v+RAD+q.r)*UNIT)for v in dev]
        rows.append((label,W,pair,y,w,bias,ceil(cap*UNIT),ceil(alpha*10**12),ceil(beta*10**60)))
    return rows
def blocked(data,jobs):
    # Frischer Prozess, keine Referenzen, keine Fallnamen. Die Materialauswertung bleibt gesperrt.
    with tempfile.TemporaryDirectory()as folder:
        for f in ('zeiten.py','stapel.py','struktur.json','intervall.py'):
            shutil.copyfile(ROOT/'leser'/f,Path(folder)/f)
        keys=sorted(data)
        msg=''.join(data[i]+'\n'for i in keys)
        proc=[sys.executable,'-I','-B','-S','stapel.py',str(jobs)]
        out=subprocess.check_output(proc,cwd=folder,input=msg.encode())
        return dict(zip(keys,map(json.loads,out.splitlines()),strict=True))
def pass_through(args):
    label,y,out=args
    n,X,k,r,kr,p=inputs()[label]
    estimate=after(y,out)
    assert estimate.a<=k-kr<=k+kr<=estimate.b
    t=[kette.rounded(Q(X[3][i]),r,19)for i in kette.mask()[1]]
    val=Q(X[3][n+9])-Q(X[3][n+8])
    sig=project(t,estimate.a,estimate.b,val,r)
    return ceil(estimate.width()*UNIT),sig
def score(w,output):
    assert output['kappa']is None and output['anzahl']==1
    assert len(output['zweige'])==4
    widths=[];dist=[]
    for j,v in zip(WEIGHTS,w):
        l,h=output['gewichte'][str(j)]
        assert l<=(v-RAD)*UNIT<=(v+RAD)*UNIT<=h
        widths.append(h-l)
        dist.append(ceil((abs(v-Q(l+h,2*UNIT))+RAD)*UNIT))
    return widths,dist
def csvstring(header,rows):
    stream=io.StringIO()
    wr=csv.writer(stream,lineterminator='\n')
    wr.writerow(header);wr.writerows(rows)
    return stream.getvalue()
def run(jobs):
    start=monotonic()
    def log(*v):print(int(monotonic()-start),*v,flush=True)
    tasks=[(k,W)for W in (2042,2054)for k in sorted(inputs())]
    with Pool(jobs)as pool:vals=[row for chunk in pool.map(generate,tasks,chunksize=2)for row in chunk]
    log('Gleichgewichte',len(vals))
    packets={};keys=[]
    for _,_,_,y,*_ in vals:
        line=json.dumps(y,sort_keys=True,separators=(',',':'))
        key=hashlib.sha256(line.encode()).hexdigest()
        assert packets.setdefault(key,line)==line
        keys.append(key)
    log('Zeitpakete',len(packets))
    out=blocked(packets,jobs)
    log('Zeitinversion')
    extra=[];examples={};ref=json.loads((V/'Einzelfaelle.json').read_bytes())
    table={};proofs=[];rawrows=[]
    for i,(label,W,pair,y,w,bias,cap,alpha,beta) in enumerate(vals):
        res=out[keys[i]]
        assert 'offen'not in res,(label,W,pair,res)
        widths,dist=score(w,res)
        n=inputs()[label][0]
        assert res['zweige']['25-+'if n==25 else '26++']['status']=='Kandidat'
        if W==2042 and pair==BASIS:
            old=ref[label]['proben']['F46']
            assert all(old[k]==r for k,r in res.items()),label
        if label=='V25-'and W==2042 and pair in SELECT:
            examples[name(pair)]=y;examples[name(pair)+'_Ausgabe']=res
        metrics=(max(bias),max(widths),max(dist),cap)
        table[W,pair,label]=(metrics,bias,widths,dist)
        rawrows.append([W,*pair,label,n,*metrics,WEIGHTS[bias.index(metrics[0])],WEIGHTS[widths.index(metrics[1])]])
        proofs.append((alpha,beta,max(i['defekt']for i in res['zweige'].values())))
        if pair in SELECT:extra.append((label,y,res))
    with Pool(jobs)as pool:chain=pool.map(pass_through,extra,chunksize=4)
    flow=iter(chain);tails={};comparison={}
    for label,W,pair,*_ in vals:
        if pair in SELECT:tails[W,pair,label]=next(flow)
    cases=list(sorted(inputs()))
    overview=[]
    for W in (2042,2054):
        for pair in settings(W):
            data=[table[W,pair,k]for k in cases]
            comp=[table[W,BASIS,k]for k in cases]
            mm=[max(a)for a in zip(*(r[0]for r in data))]
            # Strikte Vergleiche: Die Bewegungs- und Punktschätzerschranken sind
            # auf der Skala 10^-48 nach oben gerundet. 2 Einheiten Reserve.
            improve=[[x+e<y for x,e,y in zip(v[0],(2,0,2,2),a[0])]for a,v in zip(comp,data)]
            counts=[sum(a)for a in zip(*improve)]
            both=sum(1 for a in improve if all(a[:2]))
            if pair in SELECT:
                kappa=[tails[W,pair,k]for k in cases]
                per_item={}
                for j,event in enumerate(WEIGHTS):
                    per_item[str(event)]=dict(maxima=[max(d[i][j]for d in data)for i in (1,2,3)],
                        besser=[sum(v[i][j]+e<a[i][j]for v,a in zip(data,comp))for i,e in ((1,2),(2,0),(3,2))])
                comparison[str(W)+'_'+name(pair)]=dict(einzeln=per_item,kappa_max=max(v for v,s in kappa),
                    kappa_ziel=sum(v<=10**33 for v,s in kappa),vorzeichen=sum(s!='?'for v,s in kappa),
                    median=[median(d[0][i]for d in data)for i in range(3)])
            overview.append([W,*pair,plan().get(pair,'Kontrolle'),name(pair),*mm,*counts[:3],both])
    return {'daten/Faelle.csv':csvstring(['W','L1','L2','Fall','N','R','U','E','P','i_R','i_U'],rawrows),
      'daten/Raster.csv':csvstring(['W','L1','L2','Gruppe','Paar','R','U','E','P','R_besser','U_besser','E_besser','RU_besser'],overview),
      'daten/Kontrollen.json':raw(dict(skala='1e-48',messungen=len(vals),pakete=len(packets),
      alpha_1e12=max(a for a,b,d in proofs),beta_1e60=max(b for a,b,d in proofs),defekt_1e72=max(d for a,b,d in proofs),
      paare=comparison)),**{'beispiele/'+k+'.json':raw(v)for k,v in examples.items()}}
if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions erforderlich')
    for f,t in run(int(sys.argv[1])).items():
        path=ROOT/f
        if '--generate'in sys.argv:path.write_text(t)
        assert path.read_bytes()==t.encode(),f
    print('PASS alle Kraftgrenzen, Referenzintervalle, Kontrollrechnungen und Tabellen')
