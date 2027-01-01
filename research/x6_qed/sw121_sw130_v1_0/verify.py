"""Verify SW121–130. Python 3.12, standard library."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys

P = Path(__file__).resolve().parent
ROOT = P.parents[2]


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def test(name,cached=False):
    wanted = (P/(name+'.json')).read_bytes()
    if not cached:
        actual = subprocess.check_output([sys.executable,'-IBS',name+'.py'],cwd=P)
        assert actual.replace(b'\r\n',b'\n')==wanted,name
    return json.loads(wanted)


def main():
    if not __debug__:
        raise RuntimeError('Assertions required')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--quick',action='store_true',help='Use archived full series')
    quick = parser.parse_args().quick
    assert sorted((P/'SHA256SUMS').read_text().splitlines())==sorted(
        digest(f)+'  '+f.name for f in P.iterdir() if f.is_file() and f.name!='SHA256SUMS')
    for name,value in json.loads((P/'reference.json').read_bytes()).items():
        assert digest(ROOT/name)==value,name
    for i in (85,95,105,115):
        src = P.parent/f'sw{i-4}_sw{i+5}_v1_0'
        info = json.loads((src/'status.json').read_bytes())
        assert info['SW'+str(i)]=='STOP'
        assert all(info['SW'+str(j)]=='NOT_RUN' for j in range(i+1,i+5))
    assert info['SW120']=='HOLD' and info['synthetic_only'] and not info['qkd_release']
    status = json.loads((P/'status.json').read_bytes())
    assert status['SW125']=='PASS' and status['SW130']=='HOLD'
    assert status['downstream_only']=='EXCLUDED' and not status['physical_channel_proven']
    assert not status['qkd_release'] and status['lab']==status['hardware']=='NOT_RUN'
    assert len(json.loads((P/'reference.json').read_bytes())) == 200
    g = test('regression124')
    assert [g[x] for x in ('SW85','SW95','earlier','intact','protocols')] == [20,93,14,18,2100]
    k = test('kritik124')
    assert k['exact_rc_cases']==3200 and len(k['local'])==6
    assert all(row['hidden']==(465 if row['phase_ps'] else 0) for row in k['local'])
    a = test('paare124',quick)
    assert a['ids']==36000 and a['bits']==status['reconstruction_bits_worst_case']==14400300
    assert a['SW16'] and a['quiet_ns']==47
    assert a['bounds']['XY']==5856 and max(v for n,v in a['bounds'].items() if n!='XY')==4174
    assert len(a['variants'])==6
    assert {(x['address'],x['width_ps']) for x in a['variants']}=={
        (i,w) for i in (23,26) for w in ('20','2','0.000001')}
    for x in a['variants']:
        assert x['input_D']==1-x['stored']==int(x['address']==23)
        assert x['code']==x['stored']+1 and x['input_sha256']!=a['stored_sha256']
        assert x['equal_fields']==10 and x['equal_ids']==36000 and x['equal_SW16']
    m = test('maske127')
    assert m['inverted']==700 and m['distinct_words']==256
    c = test('gegenprobe129')
    assert [x['address'] for x in c]==[23,26]
    for result in c:
        r = result['policies']
        assert r['late_and_filtered']['veto_rules']==0
        assert r['plus_counter_and_marks']['veto_rules']==1
        assert r['plus_counter_and_marks']['reconstruction_rules']==0
        assert r['with_synchronous_pending']['reconstruction_rules']==1
    print('SW121–130 replay OK | T PASS | SW115 STOP | SW130 HOLD |',
          'archived series' if quick else 'full')


if __name__=='__main__':
    main()
