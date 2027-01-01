"""SW171–180, Python 3.12. Run after extracting the complete offline archive."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import sys

P=Path(__file__).resolve().parent
ROOT=P.parents[2]
sys.path.insert(0,str(P))
from pruefung174 import replay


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
    assert len(refs)==315
    for name,h in refs.items():
        assert sha256((ROOT/name).read_bytes()).hexdigest()==h,name
    for i in (75,85,95,105,115,135,145,155,165):
        check_status(i)
    assert json.loads((P.parent/'sw121_sw130_v1_0/status.json').read_bytes())['SW125']=='PASS'
    replay(options.quick)
    state=json.loads((P/'status.json').read_bytes())
    assert state["SW180"]=='HOLD' and state['synthetic_only'] and not state['qkd_release']
    assert state['hardware']==state['lab']=='NOT_RUN'
    assert state['SW175']=='STOP' and state['theorem_T']=='PROVED_IN_CLASS'
    assert state['false_releases']==10 and state['vetoes']==6
    assert state['fpga']=='NOT_RUN' and not state['photon_release']
    check_status(175)
    print('SW171–180 OK | R STOP | SW180 HOLD | 315 references')


if __name__=='__main__':
    main()
