# SPDX-License-Identifier: Apache-2.0
"""Compare every local shift and independent interval histogram, not just totals."""
from pathlib import Path
import sys
import json
from hashlib import sha256
sys.path.insert(0,str(Path(__file__).resolve().parent))
import antwort as a
import kontrolle as b


def run():
    assert a.DEL==b.delta
    assert sorted(a.matrices())==b.matrices()
    ref = {(h,x,y):b.contact(x*b.delta,y*b.delta,h)[:2]
           for h in (0,1) for x in (0,1) for y in (0,1)}
    rows = {}
    digest = sha256()
    count = 0
    for m in b.matrices():
        edges = [p for p,n in zip(b.cells,m) for _ in range(n)]
        overlap,hist = b.geometry(edges)
        d = overlap[64]
        for mask in a.probes:
            base = rows.get(mask)
            if base is None:
                base = rows[mask] = a.Base(mask)
            for h in (0,1):
                o,hits = a.build(base,a.cells(m),h)
                if not mask and h:
                    assert a.geometry(o,edges,d)==tuple(hist[k] for k in range(max(hist)+1))
                for z,(i,j) in zip(a.X,edges,strict=True):
                    x,y = (mask>>i)&1,(mask>>j)&1
                    assert x+y==hits[z-198]
                    t,w = ref[h,x,y]
                    for actual,expected in ((o.t[z],t),(o.w[z],w)):
                        assert actual.a <= expected*a.D <= actual.b
                    digest.update(bytes([*m,mask,h,z,x,y]))
                    count+=1
    return dict(local_pairs=count,sha256=digest.hexdigest())


if __name__=='__main__':
    print(json.dumps(run(),sort_keys=True,indent=2))
