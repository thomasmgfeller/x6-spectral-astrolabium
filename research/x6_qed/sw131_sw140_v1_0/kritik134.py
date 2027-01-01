"""SW134: independent loaded-node and finite-aperture check. No reader imports."""
from decimal import Decimal as D, getcontext
from fractions import Fraction as Q
import json

getcontext().prec = 80
LN2 = D(2).ln()
TAU = 1/LN2


def crossing_check(left, right, rho):
    """X=2**time. Exact switching and next-edge restoration in rational X."""
    k = Q(2)**1400
    a, b = rho+left/2, (left+right)/2
    h = k-rho+right/2
    normal = 2*(k-rho)
    assert 2*rho < a < left < b < right < k < h < normal
    # Excursion measured from the intended plateau. Check every splice.
    assert rho/a == 1-left/(2*a)
    assert 1-left/(2*b) == right/(2*b)
    assert right/(2*h) == 1-(k-rho)/h
    assert 2*(h-b+a-rho) == normal
    assert 2*(k-b+a-rho) < normal
    assert b/a <= 1+right/left
    assert left < 1 < right
    assert (1-left/2 if b >= 1 else right/2) > Q(1, 2)


def two(t):
    return (t*LN2).exp()


def fmt(x):
    return format(x,'.12f')


def local(center, width):
    """Settled plateau. Independently integrate the piecewise voltage."""
    p, q = center-width/2, center+width/2
    a = p-1
    b = ((two(q)+two(p))/2).ln()/LN2
    assert a < p < b < q
    assert abs(1-two(p-b)/2-two(q-b)/2) < D('1E-70')

    def voltage(t):
        if t <= a:
            return D(0)
        return 1-two(p-t)/2 if t < b else two(q-t)/2

    def mean(lo, hi):
        # Integral of (bias + c*exp(-t/tau)) between successive driver edges.
        grid = [lo] + [t for t in (a,b) if lo < t < hi] + [hi]
        area = D(0)
        for l, r in zip(grid,grid[1:]):
            bias = int(a <= l < b)
            area += bias*(r-l) + TAU*(voltage(l)-voltage(r))
        assert 0 <= area <= b-a+D('1E-65')
        return area/(hi-lo)

    assert (voltage(0)>D('.5')) == (p<0<q)
    v = [mean(D(k-8), D(k)) for k in range(-8,17)]
    charge = mean(D(-16),D(16))
    assert q < 16 and width < 40
    flag = (p < 0 < q and -p >= 3)
    result = dict(center_ps=str(center),width_D_ps=str(width),
                  driver_ps=fmt(b-a),opposite_at_P=voltage(0)>D('.5'),
                  V_peak_deviation=fmt(max(v)),L_deviation=fmt(charge),
                  V_veto=max(v)>=D('.25'), L_veto=charge>=D('.0625'),
                  F_veto=flag)
    for correct in (0,1):
        samples = [abs(correct-x) for x in v]
        valid = all(x>D('.75') if correct else x<D('.25') for x in samples)
        raw = abs(correct-charge)*8
        assert raw%1 != D('.5')
        assert result['V_veto'] == (not valid)
        assert result['L_veto'] == (int(raw+D('.5'))!=8*correct)
    if width <= 1:
        assert max(v)+D('.02') < D('.25')
        assert charge+D('.01') < D('.0625')
        assert not flag
    return result


def evaluate():
    base_fF = 40*TAU-30
    extra = D('7.5')*25/1000*LN2
    assert 0 < base_fF < 100 and extra < D('.20')
    assert 3**5 < 2**8
    assert Q(8,5)/8+Q(2,100)+Q(1,1000) < Q(1,4)
    assert Q(8,5)/32+Q(1,100)+Q(1,1000) < Q(1,16)
    count = 0
    for i in range(1,21):
        for j in range(1,21):
            left, right = 1-Q(i,64), 1+Q(j,64)
            assert right/left < 2
            for rho in [Q(0),Q(2)**(-1400)]:
                crossing_check(left,right,rho)
                count += 1
    rows = [local(D(0),D(w)) for w in ('20','2','1','0.5','0.000001')]
    rows.append(local(D('-0.5'),D('0.5')))
    assert all(rows[0][s+'_veto'] for s in 'VLF')
    return dict(tau_ps=fmt(TAU),old_load_fF=fmt(base_fF),
                extra_delay_ps=fmt(extra),exact_splices=count,
                nominal_apertures=rows)


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError("Assertions required")
    print(json.dumps(evaluate(), indent=2, sort_keys=True))
