"""Recheck all strict grid cases using delivered intervals and J frontend."""
import json
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import waechter103 as w
from waechter103 import e,h,g,D


def check(i):
    lines = e.old.lines(1,[],[5])
    raw = e.acquire(1,lines)
    q = raw[6]
    d = w.nominal(lines)
    r = h.seal(1,h.observe(lines))
    base = {j:w.observe(d,1,j) for j in range(-16,17)}
    hidden = {j:0 for j in base}
    tested = 0
    for width in range(2,81):
        for left in range(1,width):
            mid = D(i*1000+750-left)+D(width)/2
            changed = w.insert(d,0,mid,width)
            p = (w.sample(changed[0],1),*q[1:])
            assert p[0][i]!=q[0][i]
            banks = g.capture(p,q,(0,i))
            assert banks==(q,q)
            edges = list(w.qualify(changed[0],140000))
            for j,baseline in base.items():
                if j in (-left,width-left):
                    continue
                tested+=1
                levels = w.sample(changed[0],1,j)
                if len(edges)!=baseline['counts'][0] or levels!=baseline['level'][0]:
                    continue
                packet = w.observe(changed,1,j)
                assert packet==baseline
                # All other inputs are shared. Exercise each distinct hidden
                # terminal input once, reusing the result for exact duplicates.
                if not hidden[j]:
                    assert w.read(1,1,raw[:6]+raw[7:],banks,h.zero(1),r,packet)==['loss']
                hidden[j]+=1
    return dict(tested=tested,hidden=sum(hidden.values()),phases=hidden)


if __name__=='__main__':
    print(json.dumps({i:check(i) for i in (23,26)},sort_keys=True,indent=2))
