# SPDX-License-Identifier: Apache-2.0
"""N905. Passive transfer to four free indicators. Bounds, no stiff time steps."""
from pathlib import Path
import importlib.util
import sys
import json
from fractions import Fraction as Q
from math import factorial

base = Path(__file__).resolve().parent
sys.path.insert(0, str(base))


def run():
    # Re-evaluate the graph and the whole mechanical safety box with a
    # separate copy of the module. The original N903 parameters stay intact.
    spec = importlib.util.spec_from_file_location('probe905', base / 'probe.py')
    b = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(b)
    assert b.eta == Q('1e-5') and b.eps == Q('1e-6')
    m, gamma, tau = Q('1e-10'), Q(3), Q('1e-9')
    V, F = Q(4), Q(566)
    cap = 2*gamma*V
    eta = b.eta
    # Any prefix of a pulse contributes at most cap*tau to the receiver
    # velocity, and at most t*cap*tau to its position, also after release.
    b.eta = eta + cap*tau
    b.E = b.eps + b.H*b.eta
    b.a0 = b.CC + b.eta
    b.a = b.a0 + b.PW*b.H
    b.b = b.a0 + b.PY*b.H
    assert b.eta + max(b.PW,b.PY)*b.H < V
    body = b.proof_box()
    classes, graph_peak = b.classes()
    assert len(classes)==3 and graph_peak < 22325
    assert Q(body['drive_peak'][1],10**13) < F
    assert F+cap < 25000
    # r = p-v obeys r' = F(t)-lambda*r. Lower bound exp(lambda*tau)
    # by a finite positive sum, no floating point elementary functions.
    rate = gamma*(1+1/m)
    inv = 1/sum((rate*tau)**j/factorial(j) for j in range(51))
    assert inv < Q('1e-13')
    slip = (V+eta)*inv + F/rate
    deviation = (2*F+cap)*tau
    additional = 2*(slip+deviation)
    assert slip < Q('2e-8') and additional < Q('2.4e-6')
    heat = gamma/rate*((V+eta)**2/2 + 2*V*F*tau)
    assert heat < Q('8.01e-10')
    # With an absolute probe momentum error eta every true probe momentum
    # may instead be reported as zero. Velocity resolution eta would require
    # the smaller absolute probe momentum error m*eta.
    assert m*V < eta and m*eta == Q('1e-15')
    results = {}
    t = json.loads((base/'impuls.json').read_bytes())
    u = json.loads((base/'integral.json').read_bytes())
    for j, loc in enumerate('WY'):
        old = [min(Q(q['common']) for q in t[loc]['box'].values()),
               min(u['rules']['common'][j]['reserve'])*Q(u['unit'])]
        safe = min(old)-additional
        assert safe > Q('2e-5')
        results[loc] = dict(reserve_lower=safe*10**15//1,
                            amplitude_lower=min(min(Q(v[j]) for v in t['amplitude_after_errors']),
                                                u['positive_gap'][j]*Q(u['unit']))*10**15//1
                                                -2*up(additional))
        assert results[loc]['amplitude_lower']>0
    return dict(unit='1e-15', count=4, speed_upper=up(V), force_upper=up(cap),
                required_probe_error=up(m*eta), probe_momentum_upper=up(m*V),
                old_absolute_error=up(eta), zero_reading_admissible=True,
                impulse_upper=up(m*(V+eta)), kinetic_upper=up(m*V**2/2),
                heat_upper=up(heat), slip_upper=up(slip), perturbation_upper=up(deviation),
                extra_per_difference=up(additional), graph_peak_upper=up(graph_peak),
                read=results)


def up(q):
    return -((-q)*10**15//1)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit("Assertions required")
    print(json.dumps(run(), sort_keys=True, indent=2))
