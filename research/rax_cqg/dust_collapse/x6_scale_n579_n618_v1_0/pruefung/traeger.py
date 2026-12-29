# SPDX-License-Identifier: Apache-2.0
"""N599–608. Prepared carrier and conservative switch."""
import json, sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from kern import Q, iv, C, L, D
from uhren import Trial

def run():
    out = {}
    k = 10**6
    baseline = Trial(0)
    for j in (3,4):
        full = Trial(j)
        springs = []
        rows = []
        for net in (baseline,full):
            neg = [0]*200
            for b,col in enumerate(net.cols):
                for a,c in col:
                    if c<0:
                        neg[a] -= c
                        neg[b] -= c
            bound = 2*L*max(neg)
            assert bound<k
            F = net.R + [iv(0)]*(200-len(net.R))
            assert sum(F).zero() and max(t.mag() for t in F)<25000*D
            offsets = [t-f*Q(1,k) for t,f in zip(full.t,F,strict=True)]
            force = [(t-a)*k for t,a in zip(full.t,offsets)]
            assert all((v-f).zero() for v,f in zip(force,F))
            U = sum(f**2 for f in F)*Q(1,2*k)
            assert (U-sum((t-a)**2 for t,a in zip(full.t,offsets))*Q(k,2)).zero()
            rows.append(dict(negative_degree=max(neg),bound=str(bound),energy=U.dec(8),
                             rest=[a.dec(10) for a in offsets]))
            springs.append(U)
        V = -(full.S-baseline.S)*(L**2/4096)
        assert (V-sum((w*L)**2*Q(1,4)-L**2/256 for w in full.w[-2:])).zero()
        delta = V+springs[1]-springs[0]
        assert delta.b<0
        samples=[]
        for i in range(11):
            s=Q(i,10)
            h=s**3*(10-15*s+6*s*s)
            hp=30*s**2*(1-s)**2
            T=1-h*delta
            assert T.a>=D and (T+h*V+(1-h)*springs[0]+h*springs[1]-springs[0]-1).zero()
            samples.append([str(s),str(h),T.dec(8),(-hp*delta).dec(8)])
        out[j]=dict(states=rows,V=V.dec(8),delta=delta.dec(8),samples=samples)
    return out
if __name__=='__main__':
    print(json.dumps(run(),indent=2,sort_keys=True))
