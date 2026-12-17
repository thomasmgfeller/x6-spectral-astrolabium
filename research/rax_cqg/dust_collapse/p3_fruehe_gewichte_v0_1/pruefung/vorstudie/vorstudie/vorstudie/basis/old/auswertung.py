# SPDX-License-Identifier: Apache-2.0
from modell import *
from erzeugen import raw
def compare(out,display=False):
 r=json.loads((out/'Referenz.json').read_text())
 v=json.loads((out/'Prognose.json').read_text())
 results={}
 for d in ('13','12','10'):
    results[d]={}
    for i,row in v[d].items():
        t=r[i];n=t['n'];k,m=map(D,t['params'][:2])
        y=row['rows'][0];j=row['selected'];a,b=map(D,y['params'][:2])
        err=D(y['D'])-D(t['D'])
        good=D(t['D'])*D(y['D'])>0
        if display and d=='13':print(n,t['group'],float(k),float(m),'D %+.5g'%(D(t['D'])),'err %+.2g'%err,'fit %.2g %.2g'%(D(y['err']),D(row['rows'][1]['err'])),j,good)
        for group in (t['group'],'Alle'):
            U=results[d].setdefault(group,dict(cases=0,abstain=0,N=0,sign=0,both=0,k='0',m='0',D='0',check='0',other='1',err_k_selected='0'))
            U['cases']+=1;U['abstain']+=j is None;U['N']+=j==n
            U['sign']+=j is not None and good;U['both']+=j==n and good
            for z,h in zip(['k','m','D','check'],[a-k,b-m,err,D(y['err'])]):U[z]=str(max(D(U[z]),abs(h)))
            U['other']=str(min(D(U['other']),D(row['rows'][1]['err'])))
            if j is not None:U['err_k_selected']=str(max(D(U['err_k_selected']),abs(a-k)))
    if display:print(d,{l:{i:(f'{float(w):.4g}' if isinstance(w,str)else w)for i,w in u.items()} for l,u in results[d].items()})
 (out/'Vergleich.json').write_text(raw(results))
 return results
if __name__=='__main__':compare(HERE/'daten',True)
