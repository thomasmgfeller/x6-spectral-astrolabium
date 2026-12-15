# SPDX-License-Identifier: Apache-2.0
import json
from fractions import Fraction as Q
from itertools import product
from basis import ROOT,SHA

def raster():
    grid=json.loads((ROOT/'Raster.json').read_text())
    assert grid['sha256']==SHA and Q(grid['tolerance_work'])==Q(1,100)
    return grid

def generate(qs,tausch,r):
    grid=raster()
    out=[]
    for i,(n,(a,b),t) in enumerate(product(grid['orders'],grid['w8w9_units_1e5'],grid['t9'])):
        row,x=tausch.state(r,qs[n],i,Q(t),Q(a,10**5),Q(b,10**5))
        out.append(row)
    assert len(out)==24
    return out

def cases(home,qs,extra,transfer):
    valid=[];rejected=[]
    for n,s in qs.items():
        valid.append((f'R{n}',s,s.x,Q(1,10**28)))
    for lab,rows in [('A',json.loads((home/'Stationaer.json').read_text())),('B',extra),('C',transfer)]:
        for v in rows:
            if lab=='C' and v['delta']=='0':
                assert v['state']==json.loads((home/'Stationaer.json').read_text())[v['initial']-1]['state']
                continue
            key=f"{lab}{1+v['case']:02d}"
            if v['negative']:
                rejected.append([key,v['negative']])
            else:
                valid.append((key,qs[v['N']],list(map(Q,v['state'])),Q(v['radius'])))
    assert sum(k.startswith('A')for k,*_ in valid)==47
    return valid,rejected
