# SPDX-License-Identifier: Apache-2.0
"""Post-decision QA. Align both programs by actual state and proposal."""
from pathlib import Path
from hashlib import sha256
import sys
import json
sys.path.insert(0,str(Path(__file__).resolve().parent))
import kontrolle as c
import testfeld as t


def compare():
    if not __debug__:
        raise SystemExit('Run without -O')
    rows = sorted(c.states(),key=lambda x:x[-1])
    assert sorted(t.states())==[s for m,a,b,s in rows]
    cols = []
    for k,g,d in c.proposals():
        edges = tuple(sorted(3*i+j for i,j in g))
        cols.append((sum(1<<e for e in edges), edges,k,g,d))
    cols.sort()
    assert [r[0] for r in cols]==list(range(512))
    digest = sha256()
    checked = 0
    for m,a,b,s in rows:
        ok = c.allowed(a,b)
        q = c.norm2(s)
        for mask,edges,k,g,d in cols:
            ref = t.reference(s,edges)
            end = t.advance(s,edges)
            assert ref==(g in ok) and end==tuple(i+j for i,j in zip(s,d))
            internal = sum(len(set(t.EDGES[e]) & set(t.EDGES[f]))
                           for e,f in t.combinations(edges,2))
            cross = internal+sum(s[i] for e in edges for i in t.EDGES[e])
            assert 2*(cross+k)==c.norm2(end)-q
            assert ref==(k>0 and max(end)<=37 and cross==2*k*m)
            digest.update(bytes([ref,max(end),cross//256,cross%256]))
            checked+=1
    return dict(cases=checked,digest=digest.hexdigest())


if __name__=='__main__':
    print(json.dumps(compare(),sort_keys=True,indent=2))
