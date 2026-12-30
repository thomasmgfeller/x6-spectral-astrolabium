# SPDX-License-Identifier: Apache-2.0
from fractions import Fraction as F
from pathlib import Path
import json


def check(d):
    m,c,p,r=[d[n] for n in ('motor','kontrolle','paar','probe')]
    assert m['counts']==c['cases']=={'0':232,'1':48,'2':16}
    assert len(m['matrices'])==c['matrices']==55
    assert m['transported']==c['transported']==332640
    assert m['excluded']==c['inapplicable']==4324
    assert m['matrices']==d['dritte']['matrices']
    unit=F(r['unit'])
    lo,hi=[v*unit for v in r['witness'][1]]
    assert hi<-F('2e-7')
    for a,b in p['one_side']:
        assert lo<=F(a)<=F(b)<=hi
    assert r['graph_peak'][1]*unit<22325
    assert r['mechanics']['drive_peak'][1]*unit<566
    assert F(d['folge']['growth'][2][1])<0
    assert F(d['folge']['null_end'][0])>F(d['folge']['yes_begin'][1])
    assert F('2e-7')+2*F('1e-8')>F('2e-7')
    n=0
    for i,g in enumerate(p['box']['groups']):
        assert F(g['gap'][0][1])<-F('1.08e-6') and F(g['gap'][1][0])>F('1.7e-8')
        for key in ['C','-50','50','100']:
            check=r['signals']['C'+str(i) if key=='C' else key]
            for j,v in enumerate(check['abs_min']):
                cut=F('2e-5') if j>1 else F('2e-7')+r['read_error_max'][j]*unit
                assert v*unit>cut
                a,b=map(F,g[key][j])
                assert a*b>0 and min(abs(a),abs(b))>cut
                assert max(abs(a),abs(b))>=v*unit
                x,y=map(F,p['nominal']['groups'][i][key][j])
                aa,bb=[F(c['bound_unit'])*v for v in c['profiles'][str(i)]['modes'][key]['signals'][j]]
                assert max(a,x,aa)<=min(b,y,bb)
                n+=1
    assert n==48
    return n


if __name__=='__main__':
    if not __debug__: raise SystemExit('Assertions required')
    root=Path(__file__).parent
    print(check({p.stem:json.loads(p.read_bytes()) for p in root.glob('*.json')}),'checks OK')
