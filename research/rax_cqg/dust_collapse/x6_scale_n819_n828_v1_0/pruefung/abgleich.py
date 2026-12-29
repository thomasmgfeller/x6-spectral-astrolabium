# SPDX-License-Identifier: Apache-2.0
from fractions import Fraction as Q


def compare(a,b,c):
    assert a['configs']==b['total']==43416
    assert a['profiles']*72==c['pattern_maps']
    assert a['configs']*72==c['with_multiplicity']
    assert a['multi_input_masks']==217
    assert a['multi_output_masks']==b['shared_masks']==0
    assert a['admitted_masks']==b['good_masks']==33
    assert a['load_ok']['joint']==b['accepted']==2232
    assert {k:x['count'] for k,x in a['types'].items()}==b['counts']
    assert len(a['types'])==31
    assert {k for k,t in a['types'].items() if 'joint' in t}==set(b['candidates'])=={'020','102','103'}
    assert len(set(k[1:] for k in b['candidates']))==len(b['candidates'])
    for key,sols in b['candidates'].items():
        for name,other in [('held','held'),('joint','free')]:
            x=a['types'][key][name]
            y=sols[other]
            assert x['direct']['load_ok']==y['load_ok']==(key!='020')
            for value in ('h','tZ','wZ'):
                assert abs(Q(x[value])-Q(y[value]))<=Q(51,10**10)
            assert abs(abs(Q(x['direct']['peak']))-Q(y['peak']))<=Q(55,10**8)


if __name__=='__main__':
    import json
    from pathlib import Path
    compare(*(json.loads(Path(__file__).with_name(name+'.json').read_bytes())
              for name in ('leser','kontrolle','transport')))
    print('PASS')
