# SPDX-License-Identifier: Apache-2.0
"""Demonstration of cancellation at event 16; IEEE binary64 diagnostic only."""
from fractions import Fraction as Q
import json
import math
from pathlib import Path
import sys

if (sys.float_info.radix,sys.float_info.mant_dig,sys.float_info.max_exp)!=(2,53,1024):
    raise SystemExit("The optional demonstration expects binary64 floats.")
root=Path(__file__).resolve().parent
anchors=json.loads((root/'p3/Anker.json').read_text())
# Events 0, 1, 2, 15. Model and coefficient identities checked in audit.py.
t=[Q(0),Q(1),2+Q(1,65536),3+Q(1,65536)]
c=[-8,16,-9,1-Q(1,10**11)]
A=float(sum(c))
B=float(sum(x*y for x,y in zip(t,c)))
C=float(19+sum(x*x*y for x,y in zip(t,c)))
d=math.sqrt(B*B-A*C)
for record in anchors:
    i=record['variables'].index(16)
    center=Q(record['center72'][i],10**72)
    radius=Q(1,10**28)
    for name,approx in [('direct',(B-d)/A),('rationalized',C/(B+d))]:
        distance=abs(Q(approx)-center)
        lower=max(Q(0),distance-radius)
        upper=distance+radius
        print(f"N{record['N']} {name}: t={approx!r} |error| ~ {float(distance):.8g}")
        # Deliberately wide intervals; not an assertion about other hardware.
        if name=='direct' and not (Q('1e-6')<lower<=upper<Q('1e-5')):
            raise SystemExit("Unexpected cancellation error on this platform.")
        if name=='rationalized' and not (upper<Q('1e-15')):
            raise SystemExit("Unexpected rationalized error on this platform.")
