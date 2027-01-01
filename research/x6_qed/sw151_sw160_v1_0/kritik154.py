"""Independent SW154 checks in ps, fF and ohms. Standard library only."""
from decimal import Decimal as D, getcontext
from fractions import Fraction as Q
import json


getcontext().prec = 72
ln2 = D(2).ln()
tau = 1/ln2
cap = 40/ln2
tail = Q(1, 2**1380)


def s(value):
    return format(value, '.12f')


def loads():
    result = {}
    for name, r, c, w in [('Rs', '.15', '0', '0'), ('Cs', '0', '.75', '0'),
                           ('W', '0', '0', '.175'), ('RCW', '.15', '.75', '.175')]:
        series, extra = D(r), D(c)+D(w)
        driver = 25-series
        old = cap-30-extra
        assert 20 <= driver <= 30 and 0 <= old <= 100
        assert abs((old+30+extra)*(series+driver)*ln2/1000-1) < D('1e-68')
        increase = 1-driver*(old+30)*ln2/1000
        assert 0 < increase < D('.05')
        result[name] = dict(driver_ohm=s(driver), old_fF=s(old),
                            added_fF=s(extra), added_delay_ps=s(increase))
    return result


def primitive(x, d):
    r = min(1, abs(x)/d)
    return Q(3,4)*d*(r-r**3+Q(3,5)*r**5-Q(1,7)*r**7)*(1 if x >= 0 else -1)


def mean(center, d, a):
    return (primitive(center+a/2, d)-primitive(center-a/2, d))/a


def smooth(d):
    area = primitive(d,d)-primitive(-d,d)
    assert area == Q(24,35)*d
    # Integrate by the closed seven-point Newton-Cotes rule (degree seven).
    values = [Q(3,4)*(1-Q(k,3)**2)**3 for k in range(-3,4)]
    assert d*sum(y*n for y,n in zip(values,[41,216,27,272,27,216,41]))/420 == area
    assert values[3] > Q(1,2) and values[3]+tail < 1
    assert area/8+Q('.02')+tail < Q('.25')
    assert area/32+Q('.01')+tail < Q(1,16)
    assert 2*d < 2
    rows = []
    for aperture in [Q('.4'), Q('.5'), Q('.6')]:
        maximum = mean(Q(0),d,aperture)
        assert maximum == area/aperture
        assert maximum+tail < Q('.20')
        for shift in [-4,0,4]:
            assert shift-8 < -d and d+aperture < shift+8
        for bit in [0,1]:
            excursion = maximum+tail
            vmin,vmax = (0,excursion) if not bit else (1-excursion,1)
            flags = []
            for lower,upper in [(vmin,vmax),(1-vmax,1-vmin)]:
                if upper < Q('.20'):
                    flags.append(0)
                else:
                    assert lower > Q('.25') and 16 > Q('.20')
                    flags.append(1)
            assert flags[bit] == 0 and flags[1-bit] == 1
            rows.append([str(aperture),bit,str(maximum),flags])
    inv_d = D(d.denominator)/d.numerator
    slope = D(72)/25/D(5).sqrt()*inv_d
    return dict(d_ps=str(d), area_ps=str(area), gate_rows=rows,
                current_upper_A_per_V=s(cap*slope/1000+D('.75')/25))


def w_control():
    a = Q('.4')
    d = Q('.14')
    theta = Q('.2395')
    inner, outer = Q('.06'), Q('.095')
    low, high = mean(outer,d,a), mean(inner,d,a)
    assert low+tail < theta < high
    assert a+2*d < 1
    assert 2*outer < Q('.20') < 4*inner
    assert mean(Q(0),Q(1,8),a) > Q('.20') and a-2*Q(1,8) > Q('.1')
    return dict(inside_mean=str(high),outside_mean=str(low),theta=str(theta),
                single_duration_upper_ps=str(2*outer),pair_duration_lower_ps=str(4*inner))


def driver():
    # Short across the driver resistor only, series resistance still 0.15 ohm.
    q = D('.15')*cap*ln2*2/1000
    assert abs(q-D('.012')) < D('1e-66')
    upper = 5*q+tau/256+D('1e-50')
    assert upper < D('.066')
    assert upper/D('.4') < D('.20')
    assert upper/8+D('.02') < D('.25') and upper/32+D('.01') < D(1)/16
    # Splice algebra in X=2^s. Test exact rationals surrounding the
    # exponential factors. Never compute K+tiny in floating point.
    count = 0
    for rho in [Q(0),Q(1,2**1400)]:
        for k in [2**1400,2**1440]:
            for f in [Q(1),Q(2)]:
                y0 = Q(3,4)+rho*f/4
                assert Q(1,2) < y0 < 1
                for g in [Q(1),Q(2)]:
                    c = y0*g/256
                    z = k+c-rho
                    assert rho < c < Q(1,128)
                    assert k < z < 2*(k-rho)
                    assert c/z == 1-(k-rho)/z
                    count += 1
    return dict(q_ps=s(q),integral_upper_ps=s(upper),splice_checks=count)


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    print(json.dumps(dict(mounted=loads(),driver=driver(),W_control=w_control(),
                          smooth=[smooth(Q(1,10**i)) for i in [1,2,6,25]]),
                     indent=2,sort_keys=True))
