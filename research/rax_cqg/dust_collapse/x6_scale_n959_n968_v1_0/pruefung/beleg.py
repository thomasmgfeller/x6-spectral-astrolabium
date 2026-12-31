# SPDX-License-Identifier: Apache-2.0
"""Verify historical inputs and compare the four independent N959–962 outputs."""
from fractions import Fraction as F
from pathlib import Path
import json
import subprocess
import sys

root = Path(__file__).resolve().parent
sys.path.insert(0, str(root))
from replay import digest, replay


def verify_inputs():
    pins = root/'N958.sha256'
    assert digest(pins) == 'c6a07318ffae868c1a931a54f2dcf6df6b2c6346603f061eee909fdcbe3e58b1'
    count = 0
    for line in pins.read_text('utf8').splitlines():
        sha, name = line.split('  ')
        if name in ('lauf.json','verify.py'):
            continue
        if name.endswith(('.py','.json','.sha256')) or name in ('Pruefplan.md','Altplan.md','LICENSE','NOTICE'):
            path = root/('Plan953.md' if name=='Pruefplan.md' else name)
            assert digest(path)==sha, name
            count += 1
    assert count == 82
    print(count,'pinned inputs OK',flush=True)


def results():
    outputs = []
    for f in ['kraft','budget','paare','kontrolle']:
        raw = subprocess.check_output([sys.executable,'-IBS',f+'.py'],cwd=root)
        assert raw == (root/(f+'.json')).read_bytes(), f
        outputs.append(json.loads(raw))
        print(f,'OK',flush=True)
    model, budget, pairs, audit = outputs
    assert model['C']['assignments']==pairs['assignments']==budget['assignments']==13320
    assert F(audit['q2_min'])==F(json.loads((root/'probe949.json').read_bytes())
                                  ['direct_003120210_64_R_plus_eps_v_zero']['q_t2_min'])
    assert F(audit['required']['J_min']) < F(model['edge']['total_absolute_impulse_min'])
    assert F(model['common']['end_abs_u_v']) < F(audit['end_upper']['abs_u_v']) < F('1e-5')
    gap = budget['displaced_B']
    assert gap['example']==pairs['examples']==audit['work']['sample']
    assert gap['pair_count']==pairs['pairs_per_preparation']==audit['work']['pairs_per_r']==14848
    assert F(gap['W_no_minus_W_yes_min']) > F('1.940224e-13') > F(pairs['displaced_W_no_minus_yes_strict_lower'])
    assert F(audit['work']['abs_W_difference_lower'])>0
    assert not gap['exact_independence'] and not audit['work']['exact_independence']


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Assertions required')
    verify_inputs()
    replay('--kurz' in sys.argv)
    results()
