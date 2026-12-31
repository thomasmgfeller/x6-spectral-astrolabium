# SPDX-License-Identifier: Apache-2.0
"""Check the N963 evidence boundary and reproduce the N968 release."""
import json
import sys
from pathlib import Path
import argparse

root = Path(__file__).resolve().parent
sys.path.insert(0, str(root))
from beleg import replay, digest, results, verify_inputs

BASE = 'fa972b1e758ee0c087c4f0a38f3879e4852a7902'
PLAN = '49f75360db186878d2a26eb8f64676a20b8746da'
PROOF = '57003497a57b16134b115b23f1cb19f3cdac4b41'
GATE = '2c126fc5d9011e83fc6955929dc5eff26ad6fad1'
SEAL = 'dc5065bdbf7313f99c236efd5817cec4089c9311b7e62464ef601f7b01909eb8'
STATUS = 'DONE DONE DONE NEGATIVE STOP NOT_RUN NOT_RUN NOT_RUN NOT_RUN DONE'.split()


def check(block):
    files = {}
    for line in block.strip().splitlines():
        h, f = line.split('  ', 1)
        assert Path(f).name == f and f not in files
        assert not (root/f).is_symlink() and h == digest(root/f), f
        files[f] = h
    return files


def main():
    if not __debug__:
        raise SystemExit('Assertions required')
    parser = argparse.ArgumentParser()
    parser.add_argument('--kurz', action='store_true')
    args = parser.parse_args()
    files = check((root/'SHA256SUMS').read_text('utf8'))
    assert set(files) == {p.name for p in root.iterdir() if p.name not in ('__pycache__','SHA256SUMS')}
    gate = (root/'N963.md').read_text('utf8')
    assert files['N963.md'] == SEAL and PLAN in gate and PROOF in gate
    pre = check(gate.split('~~~')[1])
    assert set(files)-set(pre) == {'README.md','verify.py','N963.md','lauf.json','Entscheidung.md'}
    run = json.loads((root/'lauf.json').read_bytes())
    assert [run[k] for k in ('base','plan','proof','decision','n963_sha256')] == [BASE,PLAN,PROOF,GATE,SEAL]
    assert run['gate']=='N963 STOP' and run['P3']=='HOLD' and run['Lambda']==0 and run['variant']=='II'
    assert run['evidence']==pre and len(run['steps'])==10 and run['recursion'] is False
    report = (root/'Entscheidung.md').read_text('utf8')
    for n, status in enumerate(STATUS,959):
        assert run['steps'][f'N{n}']==status and f'| N{n} | {status} |' in report
    verify_inputs()
    replay(args.kurz)
    results()
    print('REPLAY OK | N963 STOP | 296 triples | 13320 assignments | N964–N967 NOT_RUN | P3 HOLD')


if __name__ == '__main__':
    main()
