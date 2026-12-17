# SPDX-License-Identifier: Apache-2.0
"""Beide Lasten werden gleich behandelt. Nur ganzzahlige Vergleiche oder Brüche."""
import csv,json,sys
from pathlib import Path
from fractions import Fraction as Q
from collections import defaultdict
H=Path(__file__).resolve().parent/'daten'
def load(f):
    with (H/(f+'.csv')).open()as src:return list(csv.DictReader(src))
def run():
    loads=('2042','2054')
    profiles=load('Raster')
    by={(r['W'],r['Paar']):r for r in profiles}
    keys=sorted(set(p for w,p in by))
    assert len(profiles)==len(by)==208 and len(keys)==104
    bypair={(r['W'],r['L1'],r['L2']):r['Paar']for r in profiles}
    d=defaultdict(dict)
    for r in load('Faelle'):
        w=r['W'];p=bypair[w,r['L1'],r['L2']]
        assert r['Fall'] not in d[w,p]
        d[w,p][r['Fall']]=[int(r[t])for t in 'RUEP']
    margin=[2,0,2,2]
    def improved(x,y):return [a+m<b for a,m,b in zip(x,margin,y)]
    good={};allpoints={}
    for w,p in by:
        v=d[w,p];base=d[w,'Basis'];r=by[w,p]
        assert len(v)==63 and set(v)==set(base)
        assert [max(t)for t in zip(*v.values())]==[int(r[j])for j in 'RUEP']
        z=[improved(v[k],base[k])for k in base]
        assert [sum(t)for t in zip(*z)][:3]==[int(r[j+'_besser'])for j in 'RUE']
        assert sum(all(a[:2])for a in z)==int(r['RU_besser'])
        allpoints[w,p]=sum(all(a[:3])for a in z)
        good[w,p]=improved([int(r[j])for j in 'RUEP'],[int(by[w,'Basis'][j])for j in 'RUEP'])
    summary={}
    for scope in [(loads[0],),(loads[1],),loads]:
        def worst(p,i):return max(int(by[w,p][i])for w in scope)
        def eligible(k):return [p for p in keys if all(all(good[w,p][:k])for w in scope)]
        best={}
        for i in 'RUE':
            for criterion,v in [('alle',keys),('RU',eligible(2)),('RUE',eligible(3))]:
                best[i+'_'+criterion]=min(v,key=lambda p:worst(p,i))if v else None
        summary['_'.join(scope)]=dict(RU=eligible(2),RUE=eligible(3),beste=best,
           RU_durchgehend=sum(all(int(by[w,p]['RU_besser'])==63 for w in scope)for p in keys),
           RUE_meiste=max(sum(allpoints[w,p]for w in scope)for p in keys),
           E_meiste=max(sum(int(by[w,p]['E_besser'])for w in scope)for p in keys))
    for w in loads:
        q=[r for r in load('Empfindlichkeit')if r['W']==w]
        uv=[(-int(r['c1']),int(r['c2']))for r in q]
        assert len(uv)==63 and min(min(y)for y in uv)>0
        err,r=max((Q(u*b-a*v,v+b),Q(u+a,v+b))for u,v in uv for a,b in uv)
        assert max(abs(u-r*v)for u,v in uv)==err
        summary[w].update(linear=str(r),linear_rest=str(err),r_min=min(int(z['r_unten_1e9'])for z in q),r_max=max(int(z['r_oben_1e9'])for z in q))
    return json.dumps(summary,sort_keys=True,indent=2)+'\n'
if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions erforderlich')
    path=H/'Vergleich.json'
    s=run()
    if '--generate'in sys.argv:path.write_text(s)
    assert path.read_bytes()==s.encode()
    print('PASS fallweise Vergleiche, Maxima beider Lasten und lineare Ausgleichsrechnung')
