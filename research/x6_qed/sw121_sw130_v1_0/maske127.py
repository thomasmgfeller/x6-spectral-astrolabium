"""SW127. One-ID control, including all five lanes and pre/postamble."""
from decimal import Decimal
import json
from itertools import product
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from paare124 import cell, e, w, h
from vergleich114 import EPOCH, trial


def masks():
    lines = e.old.lines(1, [(35,0)], [5])
    raw = e.acquire(1, lines)
    p = raw[6]
    r = h.seal(1,h.observe(lines))
    normal = w.nominal(lines)
    j = w.observe(normal,1)
    packet = cell.collect(EPOCH,p)
    base = trial(raw,p,p,r,j)
    assert isinstance(base,list) and len(base)==1
    size = len(p[0])
    assert size==140 and len(p)==5
    def check(indices):
        ranges = normal
        edits = []
        for lane,i in indices:
            ranges = w.insert(ranges,lane,1000*i+750,Decimal(20))
            edits.append((lane,i,'invert',0))
        d = tuple(w.sample(row,1) for row in ranges)
        assert {(l,i) for l,i in product(range(5),range(size))
                if d[l][i]!=p[l][i]} == set(indices)
        obs = w.observe(ranges,1)
        assert obs==j and packet==cell.collect(EPOCH,d,edits)
        assert trial(raw,d,p,r,obs,edits)==base
        return d
    # Both ends, a rising and a falling region and two data ports.
    pos=[(0,0),(0,23),(0,25),(0,26),(0,28),(1,55),(2,5),(4,size-1)]
    words = {check([x for x,f in zip(pos,bits) if f]) for bits in product((0,1),repeat=len(pos))}
    assert len(words)==256
    all_positions=list(product(range(5),range(size)))
    inv = check(all_positions)
    collisions=[]
    for l in range(5):
        for i in range(size):
            assert inv[l][i]!=p[l][i]
    for k in (1,2,4,8):
        # Count even masks that a single parity check misses.
        count = 2**k
        parity = [x for x in range(count) if x.bit_count()%2==0]
        collisions.append(dict(width=k, words=count, undetected_nonzero_even=len(parity)-1))
    return dict(mask_positions=pos, distinct_words=len(words), inverted=len(all_positions),
                released=base, parity=collisions)


if __name__=='__main__':
    print(json.dumps(masks(), sort_keys=True, indent=2))
