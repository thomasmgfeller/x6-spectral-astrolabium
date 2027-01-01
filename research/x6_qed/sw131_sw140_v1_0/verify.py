"""Verify SW131–140. Python 3.12, standard library."""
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
    prev = json.loads((P.parent/'sw121_sw130_v1_0/status.json').read_bytes())
    assert prev['SW125']=='PASS' and prev['SW130']=='HOLD'
    t = test('zeit132')
    assert t['grid']['full']==dict(samples=2880060,first_index=47999,marks=92,
                                  over_50ps=0,peak_as=49949750)
    assert t['grid']['old_SW75']['over_50ps']==142000
    assert t['minimum_as']['VLF_after_recovery']==106099000
    k = test('kritik134')
    assert k['exact_splices']==800
    c = test('kontrollen134')
    assert c['frames']==2355 and c['regression']['intact']==18
    assert c['analog']['vetoes']['short']['VLF']==0
    assert c['analog']['vetoes']['wide']['VLF']==648
    assert test('grenztest134')['comparisons']==12
    groups=test('serien134',quick)
    assert [(g['run'],g['all5'],g['decision']) for g in groups]==[
        (6901,True,True),(6901,False,True),(6902,False,False),(6903,False,True)]
    for g in groups:
        assert g['ids']==36000 and set(g['read'].values())=={'allow'}
        x=g['bounds']
        assert g['decision']==(x['XY']>max([4000]+[v for name,v in x.items() if name!='XY']))
    cases=groups[0]['cases']
    assert len(cases)==10
    assert {(v['i'],v['width'],v['offset']) for v in cases}=={
        (i,w,d) for i in (23,26) for w,d in [('20','0'),('2','0'),('0.000001','0'),
                                              ('0.5','-0.5'),('0.5','0')]}
    for a in cases:
        assert a['old_equal'] and a['P']==int(a['i']==26)
        assert (a['P']!=a['D'])==(a['offset']=='0')
        for channel in ('V','L','F','VLF'):
            accept=a['width'] not in ('20','2') or (a['width']=='2' and channel=='F')
            assert (a['actions'][channel]=='allow')==a['visible_equal'][channel]==accept
        assert a['identical_outcomes_if_allowed']==(None if a['width']=='20' else 36000)
    status=json.loads((P/'status.json').read_bytes())
    assert status['SW135']=='STOP' and status['SW140']=='HOLD'
    assert status['candidates']==dict.fromkeys(('V','L','F','VLF'),'STOP')
    assert all(status['SW'+str(i)]=='NOT_RUN' for i in range(136,140))
    assert status['synthetic_only'] and not status['qkd_release']
    assert status['hardware']==status['lab']=='NOT_RUN'
    print('SW131–140 OK | V L F VLF STOP | SW140 HOLD |',
          'archived series' if quick else 'full')


if __name__=='__main__':
    main()
