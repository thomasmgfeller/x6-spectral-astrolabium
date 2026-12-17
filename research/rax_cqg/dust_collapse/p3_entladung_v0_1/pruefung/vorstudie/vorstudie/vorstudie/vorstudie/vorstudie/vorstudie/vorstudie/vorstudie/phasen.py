# SPDX-License-Identifier: Apache-2.0
"""Nachprüfung aller sieben Paare mit besseren Maxima im Ausgangsraster."""
import sys,json,csv
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from kandidat import readings,tag,ROOT,Pool,WEIGHTS,BASIS,inputs,Versuch,raw
D=ROOT/'daten'
target=json.loads((D/'Vergleich.json').read_text())['2042_2054']['RUE']
assert len(target)==7 and tag in target
modes=['Null','G1','G2','G3','V1','V2','V3']
def test(job):
    key,W=job
    q=Versuch(key,W)
    out={}
    for label in ['Basis',*target]:
        pair=BASIS if label=='Basis'else tuple(map(int,label.split('_')))
        x,_,_=q.state(pair)
        w=[x[q.n+j]for j in WEIGHTS]
        for mode in modes:out[label,mode]=readings(q,x,pair,w,mode)[2]
    return W,key,out
def run(jobs):
    with Pool(jobs)as pool:
        data=pool.map(test,[(k,W)for W in (2042,2054)for k in sorted(inputs())],chunksize=1)
    candidate=json.loads((D/'Kandidat.json').read_text())
    with (D/'Raster.csv').open()as f:base={(r['Paar'],r['W']):r for r in csv.DictReader(f)}
    out={}
    for label in target:
        out[label]={}
        for mode in modes:
            out[label][mode]={}
            for W in ('2042','2054'):
                v=[a[label,mode]for w,k,a in data if str(w)==W]
                ref=[a['Basis',mode]for w,k,a in data if str(w)==W]
                assert len(v)==len(ref)==63
                m=dict(U=max(a[0]for a in v),E=max(a[1]for a in v),
                    U0=max(a[0]for a in ref),E0=max(a[1]for a in ref),
                    U_besser=sum(a[0]<b[0]for a,b in zip(v,ref)),
                    E_besser=sum(a[1]+2<b[1]for a,b in zip(v,ref)))
                if label==tag:assert all(candidate[W][mode][k]==a for k,a in m.items())
                if mode=='Null':
                    assert all(m[k]==int(base[label,W][k])for k in ('U','E','U_besser','E_besser'))
                out[label][mode][W]=m
    return raw(out)
if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions erforderlich')
    f=D/'Phasen.json'
    s=run(int(sys.argv[1]))
    if '--generate'in sys.argv:f.write_text(s)
    assert f.read_bytes()==s.encode()
    print('PASS 7 Federpaare und Basis, je 7 Rundungsgitter und 126 Referenzen')
