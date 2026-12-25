# SPDX-License-Identifier: Apache-2.0
"""Input only, integer ticks. Print sealed predictions."""
import json
from pathlib import Path
rows = json.loads(Path(__file__).with_name('inputs.json').read_bytes())
assert len(rows) == len({r[0] for r in rows}) == 13
out = []
for label, a, b, c in rows:
    assert all(type(x) is int for x in [a,b,c])
    for k in (4,6,8):
        out.append([label, k, c, a + k//2*(c-a),
                    a+k*(b-a)+k*(k-1)//2*(a-2*b+c)])
print(json.dumps(out,indent=1))
