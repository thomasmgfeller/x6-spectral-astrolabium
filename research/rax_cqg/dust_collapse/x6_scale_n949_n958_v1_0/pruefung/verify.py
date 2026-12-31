# SPDX-License-Identifier: Apache-2.0
"""Check the N953 evidence boundary and reproduce the N958 release."""
import json
import sys
from pathlib import Path
import argparse

root = Path(__file__).resolve().parent
sys.path.insert(0, str(root))
from replay import replay, digest

BASE = 'c70519efd4a735f77da42567a29e84cba1d8cbdf'
PLAN = '6ba1d3a34dfa6b12eb5fac8d045a91700e394c8b'
PROOF = 'e3563cc693242db1b66bc9022412649491ebb5e4'
GATE = 'c0fdf1398d6052521e3f6f9cbbc450e695a2ad48'
SEAL = '8f89529dce9ce12187c886cfcc2817868d99d252fb8e84c963f13b5e59acda5a'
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
    gate = (root/'N953.md').read_text('utf8')
    assert files['N953.md'] == SEAL and PLAN in gate and PROOF in gate
    pre = check(gate.split(chr(96)*3)[1])
    assert set(files)-set(pre) == {'README.md','verify.py','N953.md','lauf.json','Entscheidung.md'}
    run = json.loads((root/'lauf.json').read_bytes())
    assert [run[k] for k in ('base','plan','proof','decision','n953_sha256')] == [BASE,PLAN,PROOF,GATE,SEAL]
    assert run['gate']=='N953 STOP' and run['P3']=='HOLD' and run['Lambda']==0 and run['variant']=='II'
    assert run['evidence']==pre and len(run['steps'])==10 and run['recursion'] is False
    report = (root/'Entscheidung.md').read_text('utf8')
    for n, status in enumerate(STATUS,949):
        assert run['steps'][f'N{n}']==status and f'| N{n} | {status} |' in report
    replay(args.kurz)
    print('REPLAY OK | N953 STOP | 296 triples | 13320 assignments | N954–N957 NOT_RUN | P3 HOLD')


if __name__ == '__main__':
    main()
