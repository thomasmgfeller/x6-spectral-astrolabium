"""Reproduce Z201. Run with python3 -IBS verify.py, optionally --quick."""
import argparse
import hashlib
import json
from pathlib import Path
import sys

P=Path(__file__).resolve().parent
ROOT=P.parents[2]
sys.path.insert(0,str(P))
from pruefung204 import check,replay


def main():
    if not __debug__:
        raise RuntimeError("Assertions required")
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--quick',action='store_true',help='Use archived complete series and prior regressions')
    args=parser.parse_args()
    def digest(f):
        return hashlib.sha256(f.read_bytes()).hexdigest()
    assert sorted((P/'SHA256SUMS').read_text().splitlines())==sorted(
        digest(f)+'  '+f.name for f in P.iterdir() if f.is_file() and f.name!='SHA256SUMS')
    refs=json.loads((P/'reference.json').read_bytes())
    old=P.parent/'sw191_sw200_v1_0'
    prior=json.loads((old/'reference.json').read_bytes())
    assert len(prior)==356 and prior.items()<=refs.items()
    for path,h in refs.items():
        assert digest(ROOT/path)==h,path
    replay(args.quick)
    s=json.loads((P/'status.json').read_bytes())
    assert s['SW205']==s['SW185']=='STOP' and s['SW195']=='PASS_IN_F'
    assert s['SW210']==s['SW200']=='HOLD' and s['SW210_report']=='COMPLETE'
    assert s['hardware']==s['lab']==s['fpga']=='NOT_RUN'
    assert s['synthetic_only'] and not s['photon_release'] and not s['qkd_release']
    assert check('messung203',False)['worst_bound']==s['G200_conditional_error']==.265
    assert len(check('grenzen207')['late_early_fs_grid'])==20
    audit=check('regression208')
    assert audit['cases']==check('serien204',False)[0]['cases']
    assert s['intact_series']==len(audit['controls'])==4
    assert s['variants']==len(audit['cases'])==16
    assert s['false_releases']==sum(c['wrong_bit_released'] for c in audit['cases'])==4
    assert 20<audit['closing']['delay_fs']<30 and not s['aperture_counterexample_wrong_bit']
    print('SW201–210 OK | Z201 STOP | G200 conditional | preparation HOLD')


if __name__=='__main__':
    main()
