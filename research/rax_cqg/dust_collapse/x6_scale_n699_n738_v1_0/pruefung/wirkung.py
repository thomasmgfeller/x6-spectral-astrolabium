# SPDX-License-Identifier: Apache-2.0
"""N719–728. Independent interval calculation and full 201-site check."""
from fractions import Fraction as Q
from itertools import permutations
from pathlib import Path
import importlib.util
import json

if not __debug__:
    raise SystemExit("Ohne -O ausführen.")
here = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("kern", here/"kern.py")
k = importlib.util.module_from_spec(spec)
spec.loader.exec_module(k)
A, L, q, r = k.A, k.L, k.q, k.r
z, c = Q(1062,137), 1024/L**2
assert L*z == 4096 and A*z == 531
T = (r-9*q+32*k.ell-16*k.v)*Q(1,8)
D = T-r
M0 = A+2*k.B(T)
eps = Q(1,1000)
P = tuple(permutations(range(3)))
idx = P[0]
rev = P[-1]

def bounds(x, nd=12):
    """Decimal endpoints rounded outwards, including negative intervals."""
    x = k.iv(x)
    def fmt(n):
        return ('-' if n < 0 else '') + str(abs(n)//10**nd) + '.' + str(abs(n)%10**nd).zfill(nd)
    unit = 10**(52-nd)
    return [fmt(x.a//unit),fmt(-((-x.b)//unit))]

def col(a,b,h):
    # h=0: fixed time. h=1: free stationary contact time at fixed parents.
    eta = h*(2-h)
    t = T+(a+b)*Q(h,16)
    m = M0-2*D*(a+b)+a*a+b*b-eta*(a+b)*(a+b)*Q(1,16)
    assert (m-A-k.B(t,q,r+a)-k.B(t,q,r+b)).zero()
    assert m.inside(0,L) and (t-r-eps).a > 0
    return t,m,16-c*m**2

def mixed(h):
    a = b = k.band(0,eps)
    eta = h*(2-h)
    _,m,_ = col(a,b,h)
    ma = -2*D+2*a-eta*(a+b)*Q(1,8)
    mb = -2*D+2*b-eta*(a+b)*Q(1,8)
    return -c*(2*ma*mb-eta*m*Q(1,4))

hessian_tt = -16*z*M0*(1/L)
assert hessian_tt.b < 0
assert mixed(1).inside('0.016','0.019') and mixed(0).inside('-0.024','-0.021')
eta_critical = 32*D**2
assert M0.inside(43,44)
# Bracket the central zero without dividing any intervals.
def sign_centre(h):
    return -c*(8*D**2-h*(2-h)*M0*Q(1,4))
assert sign_centre(Q('0.33')).b < 0 < sign_centre(Q('0.35')).a
assert (mixed(Q('0.30'))).b < 0 < mixed(Q('0.40')).a
delta_t = Q('0.0001')
w0 = M0*(1/L)
def original(t,w):
    return 1024*(w-Q(1,8))**2-w*(19+z*2*k.B(t))*Q(1,2)
s0 = original(T,w0)
assert (s0-16+c*M0**2).zero()
for u in (delta_t,-delta_t):
    ds = original(T+u,w0)-s0
    assert ds.b < 0 and (ds-hessian_tt*u*u*Q(1,2)).zero()
    dw = original(T,w0+u)-s0
    assert dw.a > 0 and (dw-1024*u*u).zero()

class Direct(k.Order):
    """Only shift r while rebuilding both complete independent stems."""
    def __init__(self,ds):
        super().__init__()
        self.ds = iter(ds)
    def add(self,name,time,*args,**kw):
        if name == 'r':
            time = time+next(self.ds)
        return super().add(name,time,*args,**kw)

def key(p):
    return ''.join("ABC"[i] for i in p)

def run(e,h,both=True):
    left = (-e,0,e)
    right = left if both else (0,0,0)
    grid = [[col(a,b,h) for b in right] for a in left]
    totals = {}
    full = {}
    nzero = {}
    for p in P:
        o = Direct(left+right)
        o.stem(6)
        o.stem(6)
        assert len(o.t)==198 and next(o.ds,None) is None
        prior = o.S
        before = o.R[:]
        total = k.iv(0)
        fixed = 0
        for i,j in enumerate(p):
            t,m,term = grid[i][j]
            u,v = o.pins[0][1+i],o.pins[1][1+j]
            new = o.add('X',t,[u,v],late=True,bridge=True)
            assert (o.w[new]*L-m).zero()
            assert (o.R[u]-before[u]-m*(t-r-left[i])).zero()
            assert (o.R[v]-before[v]-m*(t-r-right[j])).zero()
            assert (o.R[u]-before[u]).a > 0 and (o.R[v]-before[v]).a > 0
            assert (o.R[new]-m*(1-h)*(left[i]+right[j])).zero()
            if o.R[new].zero():
                assert (1-h)*(left[i]+right[j]) == 0
                fixed += 1
            total += term
        o.check()
        assert len(o.t)==201 and o.peak()[1].mag()<25000*k.D
        assert (o.S-prior-total).zero()
        totals[p],full[p],nzero[p] = total,o.S,fixed
    # Independently relabel the rows and columns, including the data.
    for s in P:
        for t in P:
            for p in P:
                mapped = [t.index(p[s[i]]) for i in idx]
                transformed = sum(grid[s[i]][t[j]][2] for i,j in enumerate(mapped))
                assert (totals[p]-transformed).zero()
    if both and e:
        low,high = (rev,idx) if h==1 else (idx,rev)
        for p in P:
            if p!=low:
                assert (full[p]-full[low]).a > 0
            if p!=high:
                assert (full[p]-full[high]).b < 0
        gap = totals[idx]-totals[rev]
        assert (gap-4*e*e*mixed(h)).zero()
        assert nzero[low] == (3 if h==1 else 1)
    else:
        for p in P:
            assert (full[p]-full[idx]).zero()
        low=high=None
    return dict(delta_r=str(e), h=h, both_sides=both,
                all_action_ABC=bounds(full[idx],14),
                added_action_ABC=bounds(totals[idx],14),
                added_difference_from_CBA={key(p):bounds(totals[p]-totals[rev],17) for p in P},
                stationary_X={key(p):nzero[p] for p in P},
                minimum=key(low) if low else "all",maximum=key(high) if high else "all")

def main():
    trials = [run(0,1),run(eps,1,False)]
    trials += [run(e,h) for e in (eps,eps/10) for h in (0,1)]
    result = dict(intervals="outward decimal endpoints",
                  time=bounds(T), mass=bounds(M0), weight=bounds(w0), action=bounds(s0),
                  reaction_gain_r=bounds(M0*D), Hessian_tt=bounds(hessian_tt),
                  Hessian_ww=2048,Hessian_tw=0,
                  mixed_at_h={str(h):bounds(mixed(h)) for h in (0,Q('0.30'),Q('0.40'),1)},
                  central_eta_numerator=bounds(eta_critical),
                  full_orders=6*len(trials), relabelled_action_checks=36*6*len(trials),
                  sites_per_order=201,all_peaks_below=25000,
                  trials=trials, autonomous_selection="NOT_DERIVED")
    (here/"wirkung.json").write_text(json.dumps(result,sort_keys=True,indent=2)+'\n',encoding='utf8')
    print("PASS N719–N728 | 36 vollständige Ordnungen | 1296 Umbenennungen")

if __name__ == '__main__':
    main()
