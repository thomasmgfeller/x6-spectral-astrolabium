# SPDX-License-Identifier: Apache-2.0
"""Zusätzliche Kontrollen nach Auswahl am vollständigen Raster."""
from pathlib import Path
import sys,json,csv
sys.path.insert(0,str(Path(__file__).resolve().parent))
from ergaenzung import z,uncertain,control
from varianten import Versuch,inputs,Q,UNIT,WEIGHTS,RAD,BASIS,score,pass_through,ceil,raw,ROOT,fmt,Pool
tag=json.loads((ROOT/'daten/Vergleich.json').read_text())['2042_2054']['beste']['R_RUE']
pair=tuple(map(int,tag.split('_')))
assert pair==(2**57,11437713339353641)
def readings(q,x,p,w,mode):
    y=q.packet(x,p,46,int(mode[-2:])if mode.startswith('Diff')else 0)
    if mode[0]in 'GV':
        for j in y['zeiten']:
            phase=Q((int(mode[1])*(1 if mode[0]=='G'else int(j)))%4,4*10**46)
            u=x[int(j)]
            v=Q(fmt(u-phase,46))+phase
            assert abs(u-v)+RAD<Q(5,10**47)
            y['zeiten'][j]=fmt(v,48)
            assert v==Q(y['zeiten'][j])
    res=uncertain(y,int(mode[-2:]))if mode.startswith('Tol')else z.read(y)
    widths,dist=score(w,res)
    point=(max(widths),max(dist))
    return y,res,point
def one(job):
    key,W=job
    q=Versuch(key,W)
    points={};example={};bias=[]
    for p in (BASIS,pair):
        x,alpha,beta=q.state(p)
        if key in ('a390b141f8aa25','8e39626ea0a6f8','V25-','C26+')and p==pair:control(q,x,p,alpha,beta)
        w=[x[q.n+j]for j in WEIGHTS]
        bias.append([ceil((abs(t-q.x[q.n+i])+RAD+q.r)*UNIT)for t,i in zip(w,WEIGHTS)])
        modes=['Null','G1','G2','G3','V1','V2','V3']
        if p==pair:modes+=['Diff47','Diff48','Tol30','Tol28','Tol26','Tol25']
        for mode in modes:
            y,res,point=readings(q,x,p,w,mode)
            if mode=='Null'and p==pair and W==2042 and key=='V25-':
                example={'Kandidat':y,'Kandidat_Ausgabe':res}
            if p==pair and mode[0]not in 'GV':
                kw,s=pass_through((key,y,res))
                point+=kw,int(s!='?')
            points[mode,p==pair]=point
    return key,W,points,bias,example
def run(jobs):
    with Pool(jobs)as pool:
        allrows=pool.map(one,[(k,W)for k in sorted(inputs())for W in (2042,2054)],chunksize=1)
    with (ROOT/'daten/Faelle.csv').open()as f:
        previous={(a['Fall'],int(a['W']),p):[int(a[i])for i in 'RUE']for a in csv.DictReader(f)
                  if (p:=(int(a['L1']),int(a['L2'])))in (BASIS,pair)}
    output={};data={'L':pair}
    for k,W,points,bias,ex in allrows:
        for i,p in enumerate((BASIS,pair)):
            assert [max(bias[i]),*points['Null',bool(i)][:2]]==previous[k,W,p]
        output.update({'beispiele/'+n+'.json':raw(v)for n,v in ex.items()})
    for w in (2042,2054):
        rows=[(d,b)for _,W,d,b,e in allrows if w==W]
        c={'R_besser':{str(i):sum(b[1][j]+2<b[0][j]for d,b in rows)for j,i in enumerate(WEIGHTS)}}
        for mode,cand in rows[0][0]:
            if not cand:continue
            v=[d[mode,True]for d,b in rows]
            m=dict(U=max(a[0]for a in v),E=max(a[1]for a in v))
            if (mode,False)in rows[0][0]:
                ref=[d[mode,False]for d,b in rows]
                m.update(U0=max(a[0]for a in ref),E0=max(a[1]for a in ref),
                         U_besser=sum(a[0]<b[0]for a,b in zip(v,ref)),
                         E_besser=sum(a[1]+2<b[1]for a,b in zip(v,ref)))
            if len(v[0])==4:m.update(Kappa=max(a[2]for a in v),Ziel=sum(a[2]<=10**33 for a in v),Zeichen=sum(a[3]for a in v))
            c[mode]=m
        data[str(w)]=c
    output['daten/Kandidat.json']=raw(data)
    return output
if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions erforderlich')
    for f,s in run(int(sys.argv[1])).items():
        path=ROOT/f
        if '--generate'in sys.argv:path.write_text(s)
        assert path.read_bytes()==s.encode(),f
    print('PASS Kandidat, 8 rationale Gegenrechnungen, Phasen, Differenzuhr, Federunsicherheit, Eichung und Transfer')
