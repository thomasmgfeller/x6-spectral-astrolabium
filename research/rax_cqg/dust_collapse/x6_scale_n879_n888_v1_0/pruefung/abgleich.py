# SPDX-License-Identifier: Apache-2.0
"""N883. Compare independently enclosed signals without floating point."""
from fractions import Fraction as F
from collections import Counter
import json
from pathlib import Path


def check(a,b,r,n):
    assert a['transported']==b['transported']==332640
    assert a['counts']==b['cases']=={'0':232,'1':48,'2':16}
    assert a['excluded']==b['inapplicable']==4324
    assert len(a['matrices'])==b['matrices']==55
    assert all(len(row)==84 for row in a['matrices'].values())
    assert Counter(''.join(sorted(set(row)-{'-'})) for row in a['matrices'].values())==b['matrix_types']
    step=F(b['bound_unit'])
    checks=0
    for i,profiles in enumerate(a['profiles']):
        q=b['profiles'][str(i)]
        assert q['peak']*step<22325 and q['heat']*step<1
        assert 0<q['rotor'][0]*step<=q['rotor'][1]*step<12
        assert F(profiles['C']['end'][17][0])>10
        assert profiles.keys()==q['modes'].keys()=={'C','0','-50','50','100'}
        for k,v in profiles.items():
            m=q['modes'][k]
            if k=='0':
                assert all(F(x)==0 for pair in v['signal'] for x in pair)
                for idx,name,offset in [(4,'W','.55'),(7,'Y','.60')]:
                    ref=r['reference'][name]
                    assert F(ref['total_error'])<F('2e-7')
                    val=sum(map(F,ref['coefficients']))+F(offset)
                    lo,hi=map(F,v['end'][idx])
                    assert lo-F(r['norm_error'])<=val<=hi+F(r['norm_error'])
                continue
            assert min(m['gain_lower'])*step>1
            s=(1 if i else -1) if k=='C' else (1 if int(k)>0 else -1)
            for j,pair in enumerate([m['Z']]+m['signals']):
                lo,hi=map(F,v['signal'][j])
                l,h=[x*step for x in pair]
                assert max(lo,l)<=min(hi,h)
                target=F(['.0005','4e-7','4e-7','2e-5','2e-5'][j])
                assert min(x*s*(-1)**j for x in (lo,l,hi,h))>target
                checks+=1
            assert all(F(x)*s>0 for pair in v['signal'][5:] for x in pair)
        t=n['passive_profiles'][str(i)]
        assert F(t['J']['remaining'])>F('5.60e-6')
        for x,y,limit in [('Y','clock','2.45e-9'),('pY','momentum','2.29e-6')]:
            assert max(F(t['control'][x]),F(r['passive'][str(i)][y]))<=F(limit)
    assert checks==60
    return checks


if __name__=='__main__':
    if not __debug__: raise SystemExit('Run without -O')
    print(check(*(json.loads(Path(__file__).with_name(p+'.json').read_bytes())
                  for p in ('motor','kontrolle','referenz','nulltest'))),'overlaps')
