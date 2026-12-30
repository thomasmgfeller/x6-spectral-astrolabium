# SPDX-License-Identifier: Apache-2.0
"""N879 and N881. Exact rational slope bound and common active reference."""
from fractions import Fraction as Q
from hashlib import sha256
from math import comb
from pathlib import Path
import json

H = Q(1, 100)
DEG = 24
A = Q(137, 2)


def upward(x, digits=15):
    assert x >= 0
    u = -((-x * 10**digits) // 1)
    return str(Q(u, 10**digits))


def passive_check():
    # Apply N876's scale-dependent envelope only up to H/2.
    data = Path(__file__).with_name('stufe.json').read_bytes()
    assert sha256(data).hexdigest() == '1342f1e6173bd5a043afb7688374faa09b4d8c59f29873122016f945382f18d1'
    prior = json.loads(data)
    assert prior['unit'] == '1e-10' and prior['counts'] == {'0':232, '1':48, '2':16}
    rows = {}
    for k, row in prior['profiles'].items():
        lim = row['signals']['C']
        w, y = [Q(max(map(abs, lim[name])), 10**10) for name in ('W','Y')]
        # N876 establishes |e_W|<=w(t/H)^4 and ||(e_Y,e_r)||<=y(t/H)^6.
        d = y / 64
        p = H * (560*w/(5*32) + 4500*y/(7*128))
        assert d <= Q('2.45e-9') < Q('1e-7') and p <= Q('2.29e-6') < Q('1e-5')
        rows[k] = dict(clock=str(d), momentum=str(p))
    return rows


class Poly(list):
    def __add__(self, b):
        b = aspoly(b)
        return Poly((self[i] if i<len(self) else 0)+(b[i] if i<len(b) else 0)
                    for i in range(max(len(self),len(b))))
    __radd__ = __add__

    def __neg__(self):
        return Poly(-x for x in self)

    def __sub__(self,b): return self + (-b)
    def __rsub__(self,b): return -self + b

    def __mul__(self,b):
        b = aspoly(b)
        out = [Q(0)] * (len(self)+len(b)-1)
        for i,x in enumerate(self):
            if x:
                for j,y in enumerate(b):
                    if y:
                        out[i+j] += x*y
        return Poly(out)
    __rmul__ = __mul__

    def deriv(self): return Poly(i*x for i,x in enumerate(self) if i)

    def upper(self, end=Q(1)):
        # Convex hull of Bernstein coefficients on [0,end].
        n = len(self)-1
        terms = [x*end**j/comb(n,j) for j,x in enumerate(self)]
        return max(abs(sum(terms[j]*comb(i,j) for j in range(i+1)))
                   for i in range(n+1))


def aspoly(x):
    return x if isinstance(x,Poly) else Poly([Q(x)])


def rhs(p):
    w,u,s,r,y,pw,pu,ps,pr,py,c,om = p
    # Arguments are displacements in the null run where Z stays fixed.
    wu, wz, sw, su, yr, yw = (w-u+Q('.02'), w+Q('.05'),
                              s-w+Q('.03'), s-u+Q('.05'),
                              y-r+Q('.02'), y-w+Q('.05'))
    mw = A + 3*wu*wu-8*wz*wz
    ms = A + sw*sw-27*su*su
    my = A + 3*yr*yr-8*yw*yw
    a,b = pw-c,py-c
    out = [pw,pu,ps,pr,py,
           -mw*(3*wu-8*wz)+3*ms*sw-8*my*yw-a,
           mw*wu-27*ms*su,
           -ms*(sw-27*su)*Q(1,1000), my*yr,
           -my*(3*yr-8*yw)-160*a*om,
           (a+160*a*om)*Q(1,1000),160*a*b]
    return [H*v for v in out]


def series():
    p = [aspoly(0) for _ in range(11)] + [aspoly(10)]
    for i in range(DEG):
        for a,b in zip(p,rhs(p),strict=True):
            a.append(b[i]/(i+1))
    return p


def run():
    if not __debug__: raise SystemExit('Run without -O')
    old = passive_check()
    p = series()
    # Norm of physical variables, position scaled by 100, Y-row weight 1/10.
    scales = [100,100,100,100,10,1,1,1,1,Q(1,10),1,1]
    radii = list(map(Q,('.001','.007','.0001','.0003','.003','.10','2','1',
                         '1','.99','.01','1')))
    pnorm = [v.upper() for v in p[:-1]] + [(p[-1]-10).upper()]
    defects = []
    for a,b,f in zip(p,rhs(p),scales,strict=True):
        defect = a.deriv()-b
        assert not any(defect[:DEG])
        defects.append(f*sum(map(abs,defect)))

    # Absolute distances < .1, m<69, |F|<2. See Referenz.md.
    d = Q('.1')
    assert Q('.05') + Q('.007') + Q('.0001') < d
    assert 27*Q('.0571') + Q('.0311') < 2 and 11*d < 2
    assert A+28*d*d < 69
    assert 4*d*28 < 12
    D = 4500
    assert max(28*2*69+12*2,28*(2*69+12*d),11*2*69+12*2+11*(2*69+12*d)) < D
    rows = [1, H*(Q(D,10)+2), H*(Q(D,10)+160*(24+Q('.2')))/10,
            H*(2+160*(24+Q('.2')))/1000, H*160*(2+11*Q('.2'))]
    assert max(rows) < 7
    err = max(defects)*3**7
    assert all(n+err/f < r for n,r,f in zip(pnorm,radii,scales,strict=True))
    assert err < Q('1e-10')
    # A skew affects the argument of the polynomial, not the true observation time.
    shift = Q('3e-7')
    answer = {}
    for name,i in [('W',0),('Y',4)]:
        speed = p[i].deriv().upper(1+shift/H) / H
        assert speed < Q('.3')
        total = err/scales[i]+speed*shift+Q('1e-7')+Q('1e-8')
        assert total <= Q('2e-7')
        answer[name] = dict(coefficients=list(map(str,p[i])),
                            speed_max=upward(speed), total_error=upward(total))
    return dict(passive=old, variable='t/0.01', degree=DEG, reference=answer,
                defect_max=upward(max(defects),30), norm_error=upward(err,26),
                ranges=[upward(v) for v in pnorm])


if __name__ == '__main__':
    print(json.dumps(run(),indent=2,sort_keys=True))
