# SPDX-License-Identifier: Apache-2.0
"""Exploratory corollaries inside the unchanged, independently perturbed box."""
from pathlib import Path
import sys,json
sys.path.insert(0,str(Path(__file__).resolve().parent))
from paar import *


def run():
    ref=pair('shared')[0]
    rev=drive(profiles[0],0,'reverse')
    null=ev(rev[-1][7],I(dt))-ev(ref[-1][6],I(dt))
    n=N//2
    y=drive(profiles[1],None,'nominal')[n][7][0]-pair('nominal')[0][n][6][0]
    assert 0<y.a<y.b<null.a
    # Counter-directed initial receiver velocities in addition to the w,c pair.
    init=starts+[zero]*9+[I(10),zero]
    init[12],init[16],init[15]=I(eta),I(-eta),I(-eta)
    test=increment(solve(profiles[1],None,init)[0])
    init[12],init[16],init[15]=I(-eta),I(eta),I(eta)
    # Both mechanical comparison arms start identically, so the central mass stays at rest.
    comp=increment(solve(profiles[1],0,init)[0])
    w,y1=[test[n][i][0]-comp[n][i][0] for i in (4,7)]
    assert w.b<0<y1.a and (w+y1).b<0
    return dict(null_end=limits(null,15),yes_begin=limits(y,15),growth=fmt([w,y1,w+y1]))


if __name__=='__main__':
    if not __debug__: raise SystemExit('Assertions required')
    print(json.dumps(run(),sort_keys=True,indent=2))
