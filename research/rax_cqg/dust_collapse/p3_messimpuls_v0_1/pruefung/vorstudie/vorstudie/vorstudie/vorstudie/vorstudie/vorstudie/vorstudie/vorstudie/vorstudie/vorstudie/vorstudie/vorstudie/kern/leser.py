# SPDX-License-Identifier: Apache-2.0
import sys,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rand import *
if __name__=='__main__':
    assert __debug__
    base=None
    for line in sys.stdin:
        q=json.loads(line)
        if 'start'in q:
            assert set(q)=={'start'}
            base=start(q['start']);prefix=[]
            r=dict(impuls=pack(base['R']),eingang=seal(q['start']))
        else:
            r=step(base,prefix,q);prefix.append(r)
        print(json.dumps(r),flush=True)
