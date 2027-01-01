"""H211, SW213. Units fF, ps, V, fC/V and mA/V. No measurements."""
from decimal import Decimal as D, localcontext
from itertools import product
import json


def study():
    # SW184 in hundredths of fF, excluding new hold and tap.
    old = [(0, 10000), (1000, 2000), (500, 1000), (200, 300),
           (200, 300), (200, 300), (10, 25), (20, 60), (5, 15)]
    rows = []
    ln2 = D(2).ln()
    nominal = 40 / ln2
    for x in product(*old, (90, 110), (8, 12), (20, 30)):
        h, probe, r = x[-3:]
        base = sum(x[:-3])
        full = base + h + probe
        trim = full - min(x[0], h + probe)
        rows.append((base, full, trim, trim*r, (h + probe)*r))
        assert D(base - x[0] + h + probe)/100 < nominal < D(base - x[0] + h + probe)/100 + 100

    def span(n, scale=100):
        vals = [D(a[n])/scale for a in rows]
        return [min(vals), max(vals)]

    assert span(0, 1) == [2135, 14000]
    assert span(1, 1) == [2233, 14122]
    assert span(2, 1) == [2233, 14000]
    load = dict(corners=len(rows), baseline_fF=span(0), full_fF=span(1),
                trimmed_fF=span(2), full_over_140=sum(a[1]>14000 for a in rows),
                trimmed_tau_ps=span(3, 100000),
                extra_half_time_ps=[j*ln2 for j in span(4, 100000)])

    # Pre- and post-P times counted independently. No common clock error assumed.
    budgets = {}
    for name, c in [('SW209', D('21.35')), ('H211_min', min(span(2))),
                    ('matched', nominal), ('trim_max', D(140))]:
        m = D('0.25')
        q = m*c
        for sign in (-1, 1):
            a = D('.5') - sign*m
            assert abs(a + sign*q/c - D('.5')) < D('1e-40')
        budgets[name] = dict(C_fF=c, threshold_fC_per_V=q,
                             time_at_53_fs=q*1000/53,
                             current_limit_mA_per_V={str(t): q*1000/t for t in
                                                     (500, 550, 570, 620, 1000, 1100, 1140, 1240)})
    assert budgets['SW209']['threshold_fC_per_V'] == D('5.3375')

    # Local shunt, active only from -420 fs to P. Ideal initial rail.
    tau = nominal*10/1000
    displacement = 1 - (-D('.420')/tau).exp()
    dwell = D('.420') - tau*(D(4)/3).ln()
    assert D('.5') < displacement < D('.75') and dwell > D('.06')
    assert abs(tau*ln2-D('.400')) < D('1e-40')

    # SW184 narrow in the isolated interval. No drive current to cancel.
    d, amp = D('.000001'), D('.52')
    peak = nominal*6*amp*(1-D(1)/5)**2/(d*D(5).sqrt())
    pulses = {}
    for bit, s in [(0, 1), (1, -1)]:
        q1 = s*nominal*amp
        assert (bit + q1/nominal > D('.5')) != bool(bit)
        pulses[str(bit)] = dict(v_P=bit+s*amp, q_to_P=q1, q_after_P=-q1,
                                absolute_charge=2*abs(q1), peak_in_mA_per_V=s*peak,
                                peak_return_mA_per_V=-s*peak)
    return dict(load=load, budgets=budgets,
                shunt_10_ohm=dict(tau_ps=tau, v_P=[displacement, 1-displacement],
                                  middle_before_P_ps=dwell, veto=True),
                narrow_ideal=pulses)


if __name__ == '__main__':
    with localcontext() as ctx:
        ctx.prec = 50
        print(json.dumps(study(), indent=2, sort_keys=True, default=lambda x: str(+x) if not x else format(x, '.14g')))
