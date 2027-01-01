"""SW191–200, Python 3.12. Run after extracting the complete offline archive."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import sys

P=Path(__file__).resolve().parent
ROOT=P.parents[2]
sys.path.insert(0,str(P))
from pruefung194 import replay, check
from fractions import Fraction as Q


def check_status(num):
    path=P.parent/f'sw{num-4}_sw{num+5}_v1_0/status.json'
    state=json.loads(path.read_bytes())
    assert state[f'SW{num}']=='STOP'
    assert all(state[f'SW{i}']=='NOT_RUN' for i in range(num+1,num+5))


def main():
    if not __debug__:
        raise RuntimeError('Assertions required')
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--quick',action='store_true',
                    help='Use archived old regressions and full-series results')
    options=ap.parse_args()
    assert sorted((P/'SHA256SUMS').read_text().splitlines())==sorted(
        sha256(f.read_bytes()).hexdigest()+'  '+f.name
        for f in P.iterdir() if f.is_file() and f.name!='SHA256SUMS')
    refs=json.loads((P/'reference.json').read_bytes())
    assert len(refs)==356
    for name,h in refs.items():
        assert sha256((ROOT/name).read_bytes()).hexdigest()==h,name
    for i in (75,85,95,105,115,135,145,155,165,175,185):
        check_status(i)
    assert json.loads((P.parent/'sw121_sw130_v1_0/status.json').read_bytes())['SW125']=='PASS'
    replay(options.quick)
    state=json.loads((P/'status.json').read_bytes())
    for folder,step in [('sw171_sw180_v1_0',180),('sw181_sw190_v1_0',190)]:
        prior=json.loads((P.parent/folder/'status.json').read_bytes())
        assert prior[f'SW{step}']=='HOLD'
    assert state['SW195']=='PASS' and state['architecture_F']=='EXCLUDED'
    assert state['theorem_T']=='PROVED_IN_CLASS' and state['prior_SW185']=='STOP'
    assert state['SW200']==state['G200_technical']=='HOLD' and state['synthetic_only']
    assert state['SW200_report']=='COMPLETE'
    assert state['hardware']==state['lab']==state['fpga']=='NOT_RUN'
    assert not state['photon_release'] and not state['qkd_release']
    cases=check(P,'filter194',False)['series'][0]['cases']
    assert len(cases)==state['extended_variants_per_device']==16
    for k in 'ABC':
        assert sum(c['results'][k]['ids']>0 for c in cases)==state['extended_false_releases'][k]==4
    primary=check(P,'grenzen198')
    control=check(P,'kritik199')
    assert primary['corners']==256 and primary['window_grid']==2501
    assert primary['max_slope']==control['max_slope']
    assert Q(primary['error'])==Q(str(state['G200_conditional_error']))==Q(53,200)
    assert Q(control['error_from_current']) < Q(primary['error'])
    assert control['envelope']['cases']==9801
    assert control['allowed_ranges']==primary['codes']==[[0,23],[77,100]]
    assert [row['false_local_acceptance'] for row in control['ramps']]==[False,False]+[True]*4
    print('SW191–200 OK | T PASS in F | G200 conditional | SW200 HOLD | 356 references')


if __name__=='__main__':
    main()
