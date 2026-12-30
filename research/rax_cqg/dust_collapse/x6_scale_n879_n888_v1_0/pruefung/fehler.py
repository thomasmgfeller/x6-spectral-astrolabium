# SPDX-License-Identifier: Apache-2.0
"""Independent initial intervals per free coordinate. Shared bounds need no equality."""
import sys,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import motor as m
from motor import k,Q,I,zero,limits,ev,add

profiles=[(1,1,2,2,0,0),(1,2,3,0,0),(3,3,0,0)]
eps,eta=Q('1e-6'),Q('1e-5')


def increment(tubes):
    acc=[zero]*8
    for row in tubes:
        for j in range(8):
            row[j][0]=acc[j]
            acc[j]=ev(row[j],I(m.dt))
    return tubes


def run():
    ref=increment(m.solve(profiles[0],0)[0])
    test=m.starts+[zero]*9+[I(10),zero]
    test[12],test[16]=I(eta),I(-eta)
    rows=increment(m.solve(profiles[0],0,test)[0])
    a=m.N//2
    witness=rows[a][7][0]-ref[a][7][0]
    assert witness.b<-Q('2e-7')*k.D
    # Unselected X are individual oscillators on the unchanged stems.
    H=Q("0.01")
    R=Q("0.000002")
    assert (eps+eta*H)*k.D+8*(m.M+16*R*R).mag()*R*H**2 < R*k.D
    assert Q('1.373e-7')+Q('1e-8')<Q('2e-7')
    results=[]
    for i,p in enumerate(profiles):
        out={}
        for drive in m.cases:
            init=[x+k.band(0,eps) for x in m.starts]+[k.band(0,eta)]*9+[k.band(10,eta),k.I(0,I(eps).b)]
            if drive is not None:
                init[1]=m.starts[1]
                init[9]=zero
            rows,tube,end=m.solve(p,drive,init)
            # Stay within the independently certified position boxes.
            for x,u,r in zip(tube,m.starts,['.025','.015','.0001','.007','.002','.0001','.00025','.012']):
                assert (x-u).mag()<Q(r)*k.D
            sig=m.compare(increment(rows),ref)
            if drive!=0:
                sign=(1 if i else -1) if drive is None else (1 if drive>0 else -1)
                for j,(x,cut) in enumerate(zip(sig,['.0005','1.198e-6','1.482e-6','.001','.00181','1.06e-7','.000759'])):
                    assert (x*(sign if j not in [1,3] else -sign)).a>Q(cut)*k.D
            out['C'  if drive is None else str(drive)]=[limits(x,13) for x in sig]
        results.append(out)
    return dict(null_Y_at_start=limits(witness,15),profiles=results)


if __name__=='__main__':
    if not __debug__: raise SystemExit('Run without -O')
    print(json.dumps(run(),indent=2,sort_keys=True))
