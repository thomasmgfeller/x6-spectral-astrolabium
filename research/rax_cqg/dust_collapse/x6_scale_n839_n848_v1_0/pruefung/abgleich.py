# SPDX-License-Identifier: Apache-2.0
from itertools import combinations
from fractions import Fraction
from pathlib import Path
import json
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import auswahl


def check(d,b,a):
    assert len(d['matrices'])==b['matrices']==a['tables']==55
    assert d['transported']==b['transported']==a['transported']==332640
    assert d['not_applicable']==b['inapplicable']==a['counts']['-1']==4324
    assert d['cases']==b['cases']=={s:a['counts'][s] for s in '012'}
    assert d['both']==b['matrix_types']['01']==22
    for m in auswahl.tables():
        key=''.join(str(m.count((i,j))) for i in range(3) for j in range(3))
        row=''.join({-1:'-',0:'0',1:'1',2:'2'}[auswahl.test(t,(2,2))]
                    for t in combinations(m,3))
        assert row==d['matrices'][key]
    for s in '012':
        p=d['profiles'][s]
        for name,x in b['profiles'][s].items():
            if name in ('b','c','m0','h'):
                assert abs(Fraction(x)-Fraction(p[name]))<Fraction(6,10**9)
            else:
                assert p[name]==x
    assert [d['profiles'][s]['admissible'] for s in '012']==[True,True,False]
    for name,i,j in [('tZ','0','1'),('wZ','1','0')]:
        assert d['profiles'][i]['enclosure_1e52'][name][1]<d['profiles'][j]['enclosure_1e52'][name][0]


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Run without -O')
    check(*(json.loads(Path(__file__).with_name(n+'.json').read_text())
            for n in ('dreier','kontrolle','auswahl')))
    print('N842 OK')
