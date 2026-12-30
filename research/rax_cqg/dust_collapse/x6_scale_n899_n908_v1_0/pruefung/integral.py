# SPDX-License-Identifier: Apache-2.0
"""N899–902. Integral bounds independent of the Taylor calculation."""
import json
import sys
from math import isqrt
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from kontrolle import Q, I, local, propagate, mag, band, lower, H, h
from probe import (rad, D, CC, eta, eps, pair, N, terminal, proof_box,
                   nominal_check, deviations, classes)

def up(x):
    return pair(I(x))[1]

def down(x):
    return pair(I(x))[0]

def ceil(x):
    return -Q((-x)*10**25//1, 10**25)

def root(x):
    k = isqrt((x*10**30)//1)
    assert Q(k*k,10**30) <= x < Q((k+1)**2,10**30)
    return I(Q(k,10**15), Q(k+1,10**15))

def refine(dz):
    """Absolute Volterra majorants at constant signal input or mobile comparison."""
    _, m, geom = terminal(band(0,dz), [band(0,x) for x in rad])
    W,Z,S,U,Y,R,fw,fs,fy = map(mag,geom)
    mw,ms,my = map(mag,m)
    state = [Q(0)]*5 + [eta]*7
    dt = H/N
    track = []
    for n in range(N):
        t = (n+1)*dt
        a = CC + Q('.0001') + Q('2.2')*t
        b = CC + Q('.001') + Q('24.01')*t
        rotor = 10 + eta + 160*t*a*b
        def step(box):
            w,u,s,y,r = [x+eps for x in box[:5]]
            p,_,_,q,_,c,o = box[5:]
            dw, de, ds, du, dy, dr = w+u, w+dz, s+w, s+u, y+r, y+w
            mw1,ms1,my1 = 6*W*dw+16*Z*de, 2*S*ds+54*U*du, 6*Y*dy+16*R*dr
            torque = 160*((p+c)*b + a*(q+c))
            load = 160*(rotor*(p+c) + a*o)
            acc = [
                mw1*fw + mw*(3*dw+8*de) + 3*(ms1*S+ms*ds) + 8*(my1*R+my*dr) + p+c,
                mw1*W + mw*dw + 27*(ms1*U+ms*du),
                (ms1*fs + ms*(ds+27*du))/1000,
                my1*fy + my*(3*dy+8*dr) + load,
                my1*Y + my*dy,
                (load+p+c)/1000, torque]
            rate = [state[5+i]+dt*f/2 for i,f in enumerate(acc[:5])] + acc
            return [ceil(x+dt*v) for x,v in zip(state,rate)]
        # Strict self-enclosure on [0,dt], followed by monotone refinements.
        box = [x + Q(r) for x,r in zip(state, ['1e-6']*5+['5e-5']*3+
                                        ['.001','1e-5','5e-6','.001'])]
        for _ in range(5):
            out = step(box)
            assert all(x<=y for x,y in zip(out,box))
            if _ == 0:
                assert all(x<y for x,y in zip(out,box))
            box = out
        state = box
        track.append((box[5],box[8]))
    return track

def run():
    if not __debug__:
        raise SystemExit('Run without -O')
    nominal_check()
    body = proof_box()
    B,peak = classes()
    B.update({str(b):I(2*b) for b in [-50,50,100]})
    assert N==64 and h==H/2
    zero = local(I(0))
    s = deviations(False)[1]
    r = deviations(True)[1]
    # Both trajectories at beta=0 are covered by r, since 0 lies in [-D,D].
    assert mag(zero[0]) < Q('2.2') and mag(zero[3]) < Q('24.01')
    assert max(mag(x[2]) for x in r) < Q('.0001')
    assert max(mag(x[3]) for x in r) < Q('.001')
    assert mag(zero[5])*H**2 < CC
    signal, ref = refine(0), refine(D)
    forces = terminal(band(0,D), [band(0,x) for x in rad])[0]
    a = Q('.0001')+Q('2.2')*H+CC
    b = Q('.001')+Q('24.01')*H+CC
    accel = [mag(forces[0])+a, mag(forces[3])+160*(10+eta+160*H*a*b)*a]
    err = [v*Q('3e-7')+2*eta+3*Q('1e-8') for v in accel]
    window = range(N//2,N)
    null = [max(signal[i][j]+ref[i][j] for i in window) for j in range(2)]
    read_null = [null[j]+err[j] for j in range(2)]
    norm, bounds = {}, {}
    for tag,force in B.items():
        assert mag(force)<210
        values = propagate(force)['normalized'][2:]
        norm[tag] = [I(Q(l,10**10),Q(u,10**10)) for l,u in values]
        bounds[tag] = []
        for j,k in enumerate([3,4]):
            signs = (1 if force.l>0 else -1)*(2*j-1)
            chunks = []
            for i in window:
                scale = I((i*H/N)**k,((i+1)*H/N)**k)
                chunks.append(norm[tag][j]*scale + s[i][2+j] + band(0,ref[i][j]))
            raw = I(min(v.l for v in chunks),max(v.u for v in chunks))
            read = raw + band(0,err[j])
            assert (signs*read).l>0
            bounds[tag].append(dict(raw=pair(raw),read=pair(read)))
    # Two independent preparations and two independent readouts at the same signal time.
    gap = []
    for j,k in enumerate([3,4]):
        diff = (norm['100'][j]-norm['50'][j])*(2*j-1)
        g = min(diff.l*(i*H/N)**k - 2*(mag(s[i][2+j])+ref[i][j]+err[j])
                for i in window)
        assert g>0
        gap.append(down(g))
    read_min = [Q(min(min(map(abs,v[j]['read'])) for v in bounds.values()),10**13)
                for j in range(2)]
    g2 = [1-H+Q('1.001')*H**2/3,1+Q('1.001')*(1600*H)**2/3]
    witness = deviations(True,True)[0]
    assert witness[1].u<-Q('2e-7')
    checks = {}
    for rule,cuts in [('common',[14*eta*root(x) for x in g2]),
                      ('prior',[I('.000500'),I('.001320')])]:
        rows = []
        for j,cut in enumerate(cuts):
            tol = cut*band(1,'.005')
            margin = [tol.l-read_null[j], read_min[j]-tol.u]
            assert min(margin)>eps, (rule,j,margin)
            assert mag(witness[2+j])+err[j]<tol.l and err[j]<tol.l
            rows.append(dict(cut=pair(cut),tol=pair(tol),reserve=list(map(down,margin))))
        checks[rule] = rows
    return dict(unit='1e-13',order=['W','Y'],N=N,graph_peak=up(peak),mechanics=body,
                acceleration_plus=list(map(up,accel)),error=list(map(up,err)),
                null=list(map(up,null)),null_read=list(map(up,read_null)),
                nonzero_read_min=list(map(down,read_min)),signals=bounds,
                positive_gap=gap,witness_p=list(map(pair,witness[2:])),rules=checks)

if __name__=='__main__':
    print(json.dumps(run(),sort_keys=True,indent=2))
