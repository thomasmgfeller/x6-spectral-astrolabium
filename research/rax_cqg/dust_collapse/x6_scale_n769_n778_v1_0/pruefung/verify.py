# SPDX-License-Identifier: Apache-2.0
"""Validate and replay both enumerations, offline and without dependencies."""
import json
import re
import subprocess
import sys
from hashlib import sha256
from pathlib import Path

root = Path(__file__).resolve().parent


def main():
    if not __debug__:
        raise SystemExit('Run without -O')
    hashes = {}
    for line in (root/'SHA256SUMS').read_text('utf8').splitlines():
        value, name = line.split('  ',1)
        p = root/name
        assert p.name == name and name not in hashes and not p.is_symlink() and p.is_file(), name
        assert sha256(p.read_bytes()).hexdigest() == value, name
        hashes[name] = value
    assert set(hashes) == {p.name for p in root.iterdir() if p.name not in ('SHA256SUMS','__pycache__')}
    assert hashes['Pruefplan.md']=='22a5596e7177bb296ddf0af16c176384dad0c82be80c47e2b2f2fec41260aca6'
    assert hashes['N773.md']=='9a91267d07e675d6f8a0b9db75c6cca8f5e79974bad9554ba4d5105e6d5621c6'
    m = json.loads((root/'lauf.json').read_bytes())
    assert m['files']=={k:v for k,v in hashes.items() if k not in ('lauf.json','Entscheidung.md')}
    assert hashes['lauf.json'] in (root/'Entscheidung.md').read_text('utf8')
    assert m['revision']=='260ea71d9a1c132382de91fbb5b644ddb3e90991'
    assert m['gate']=='N773 STOP' and m['dependent']=={f'N{i}':'NOT_RUN' for i in range(774,778)}
    assert m['P3']=='HOLD' and m['physical_loop']=='NOT_RUN'
    assert re.findall(r'^## N(\d+)\b',(root/'Herleitung.md').read_text('utf8'),re.M)==list(map(str,range(769,779)))
    def replay(stem):
        output = subprocess.check_output([sys.executable,'-IBS',stem+'.py'],cwd=root)
        assert json.loads(output)==json.loads((root/(stem+'.json')).read_bytes())
        return json.loads(output)
    p, c = replay('pfade'), replay('kontrolle')
    for key in ('example','proposal_one','four_immediate_single_successes','lost_by_swap'):
        assert p[key]==c[key]
    for group,total in [('all',362880),('accepted',2592)]:
        for label in ('pointwise','simultaneous','with_side_swap'):
            for kind in ('words','ordered_blocks','unordered_blocks'):
                sizes = p[group][label][kind]
                assert sum(sizes.values())==c[group][label][kind]
                assert sum(int(size)*n for size,n in sizes.items())==total
    assert p['lost_by_swap']==[0,0,2592,0,0,2592,0,0]
    assert p['first_rejection']['0']==2592 and sum(p['first_rejection'].values())==362880
    assert p['adjacent']=={'216':12} and p['plus_block_moves']=={'1296':2}
    assert p['double_pairs']==[[1,2,3,3],[1,2,2,3]]
    assert p['proposal_one']=='256/19683'
    print('PASS N769–N778 | N773 STOP | N774–777 NOT_RUN | P3 HOLD')


if __name__=='__main__':
    main()
