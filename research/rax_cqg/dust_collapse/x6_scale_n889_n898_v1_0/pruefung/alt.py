# SPDX-License-Identifier: Apache-2.0
"""N889. Replay only the two historical witnesses against their pinned records."""
from hashlib import sha256
from pathlib import Path
from fractions import Fraction as F
import sys
import json
root = Path(__file__).resolve().parent
sys.path.insert(0,str(root))
import motor as m
import dritte as d
from fehler import profiles,increment
from motor import I,k,limits,zero


def archive(name, digest):
    data=(root/name).read_bytes()
    assert sha256(data).hexdigest()==digest
    return json.loads(data)


def run():
    if not __debug__:
        raise SystemExit('Run without -O')
    old_y=archive('fehler.json','75e225b20db6ed1d771935511f7eaf55c2b6687b48e8e7a84a781ca583ea3f7a')['null_Y_at_start']
    old_l=archive('dritte.json','0c9a7aa17fcb4c422b9e27cef202cbbec96ecc622f37b6ff6d020fc5a7398833')['reference']['null_gap']
    eta=F('1e-5')
    xi=F('3e-7')
    stop=F('0.010')
    report=stop-xi
    tol=F('2e-7')
    uncertainty=F('1.373e-7')+F('1e-8')
    state=m.starts+[zero]*9+[I(10),zero]
    state[12],state[16]=I(eta),I(-eta)
    force=-160*2*eta*10
    assert m.N*m.dt==d.N*d.dt==stop
    assert m.N%2==0 and 2*xi<d.dt
    out=[]
    for ns in profiles:
        cold=increment(m.solve(ns,0)[0])
        warm=increment(m.solve(ns,0,state)[0])
        y=warm[m.N//2][7][0]-cold[m.N//2][7][0]
        assert limits(y,15)==old_y
        assert y.b+(uncertainty+tol)*k.D<0
        assert m.series(state,ns,0,1)[1][3].dec(6)=='-0.032000'
        last=d.solve(ns,0)[0][-1][10]
        vals=[d.ev(last,I(d.dt-2*xi))-d.starts[10],
              d.ev(last,I(d.dt))-d.starts[10]]
        diff=vals[1]-vals[0]
        assert limits(diff,16)==old_l
        assert diff.a>2*tol*k.D
        out.append(dict(Y_offset=limits(y,15),
                        Y_best_upper=limits(y+uncertainty,15)[1],
                        L_changes=[limits(v,16) for v in vals],
                        L_difference=limits(diff,16),
                        L_minimax_lower=limits(diff*F(1,2),17)[0]))
    assert out[0]==out[1]==out[2]
    return dict(Y_initial_extra=str(force),Y_time=str(stop/2),L_report=str(report),
                L_times=[str(report-xi),str(report+xi)],neutral=str(tol),profiles=out)


if __name__=='__main__':
    print(json.dumps(run(),sort_keys=True,indent=2))
