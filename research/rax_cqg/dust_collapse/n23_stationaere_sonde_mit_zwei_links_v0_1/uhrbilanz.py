"""Dyadische Intervallüberdeckung der beiden frühen Dichtezeilen."""
from collections import Counter
from fractions import Fraction as F
from intervall import I, S, Empty, box, point

EPS = F(1,10**11)
WEIGHTS = (-8,16,-9,1)

def moments(values):
    h = sum(k*y for k,y in zip(WEIGHTS,values,strict=True))
    d = 19 + sum(k*y.sq() for k,y in zip(WEIGHTS,values,strict=True))
    return h,d

def early_cell(a, y, t):
    rad = -(19-8*(a-y[0]).sq()+16*(a-y[1]).sq()-9*(a-y[2]).sq())
    u = (a-(rad/point(1-EPS)).sqrt()).cut(I(y[2].l,a.h))
    h,d = moments((y[1],y[2],u,a))
    b = I(a.l,y[7].h)
    if h.l <= 0 <= h.h:
        res = d-2*h*b
        if res.h < 0 or res.l > 0:
            return 'D19',None
    else:
        b = b.cut(d/(2*h))
    H,_ = moments((y[2],u,a,b))
    coeff = H.l + 3*max(0,t.l-b.h)
    limits = (b.l,h.l,coeff)
    if b.l > -S and h.l > S//4 and coeff > S//4:
        return 'Vorzeichen',limits
    return None,None

def cover(y,t):
    stack = [I(y[0].l,y[7].h)]
    counts = Counter()
    minima = []
    width = 0
    while stack:
        a = stack.pop()
        try:
            reason,lo = early_cell(a,y,t)
        except Empty:
            reason,lo = 'D16_D19_oder_Ordnung',None
        if reason is None:
            if a.h-a.l < S//(1<<22):
                raise ArithmeticError('Unentschieden auf Teilintervall',a.l,a.h)
            stack.extend(a.halves())
        else:
            counts[reason] += 1
            width += a.h-a.l
            if lo is not None:
                minima.append(lo)
    assert width==y[7].h-y[0].l and minima
    return {'Blaetter':dict(sorted(counts.items())),
            'Untergrenzen_Y19_h_C21':[str(F(min(v),S)) for v in zip(*minima)]}

def boundary(y,w,t):
    # Both currents are affine in their argument. Check monotonicity using all collar boxes.
    def current(terms,z):
        return sum(k*w[j]*(y[j]-z) for j,k in terms)
    B=((7,16),(8,-8))
    F4=((7,1),(8,-9),(9,16),(10,-8))
    assert sum(k*w[j] for j,k in B).l>0
    assert sum(k*w[j] for j,k in F4).h<0
    bmin=current(B,I(t.h,t.h))
    fmin=current(F4,I(t.l,t.l))
    fymin=current(F4,point(-1))
    return 2*bmin+fmin+3*fymin

def prove(field,scale):
    y = [box(*r) for r in field['clock_box']]
    w = [box(*r) for r in field['weight_box']]
    t = y[3]+box('15/32','17/32')*(y[7]-y[3])
    out = cover(y,t)
    floor = boundary(y,w,t)
    m=F(1,256*scale)
    assert F(floor.l,S)>m
    kmax=w[7]*(y[7]-t)
    assert kmax.l>0
    out.update({'Boden_Kragenbeitrag':str(F(floor.l,S)),
                'garantierte_Schranke_Uhrbilanz':str(m),
                'Maximum_w7_DeltaY':str(F(kmax.h,S)),
                'obere_Grenze_eta':str(-F(floor.l,kmax.h))})
    return out
