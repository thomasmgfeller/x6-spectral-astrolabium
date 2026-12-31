"""SW23. Electrical model, ns / V / pF / ohm / pJ. Standard library only."""
from decimal import Decimal as D, localcontext, ROUND_FLOOR
from functools import lru_cache
import json


def _num(x):
    d = x.precise if isinstance(x, _Edge) else D(str(x))
    if not d.is_finite():
        raise ValueError("nonfinite input")
    return d


class _Edge(float):
    """Expose numeric ns values. Keep extra precision for dead-time tests."""
    def __new__(cls, value):
        out = super().__new__(cls, value)
        out.precise = value
        return out


def components(witness):
    g = 1/D(50) + (1/D(10000) if witness else 0)
    c = D(6 if witness else 4)
    r = 1/(g + 1/D(50))
    return r/50, r*c/1000, c


def intervals(times):
    a = b = None
    for t in sorted(map(_num, times)):
        if a is None or t > b:
            if a is not None:
                yield a, b
            a = t
        b = t+3
    if a is not None:
        yield a, b


@lru_cache(maxsize=1024)
def decay(duration, tau):
    if duration >= 120*tau:
        return D(0)  # discarded fraction < 8e-53
    return (-duration/tau).exp()


@lru_cache(maxsize=1024)
def delay(high, initial, tau, level):
    return tau*((high-initial)/(high-level)).ln()


def edges(times, threshold=0.25, witness=True):
    """One physical line. Both receivers use witness=True for the loaded node."""
    with localcontext() as ctx:
        ctx.prec = 48
        high, tau, _ = components(witness)
        level = _num(threshold)
        if not 0 < level < high:
            raise ValueError("threshold")
        last, v, out = None, D(0), []
        for a, b in intervals(times):
            if last is not None:
                v *= decay(a-last, tau)
            peak = high-(high-v)*decay(b-a, tau)
            if v < level < peak:
                out.append(_Edge(a+delay(high,v,tau,level)))
            v, last = peak, b
        return out


def record(edges, dead, error=0.0):
    """Nonextending inhibition per line. Time error may also be a function of t."""
    with localcontext() as ctx:
        ctx.prec = 48
        out, ready = [], None
        gap = _num(dead)
        if gap < 0:
            raise ValueError("dead time")
        for t in sorted(map(_num, edges)):
            if ready is not None and t < ready:
                continue
            ready = t+gap
            jitter = _num(error(float(t)) if callable(error) else error)
            raw = (t+2+jitter+D("0.5")).to_integral_value(rounding=ROUND_FLOOR)
            out.append(int(raw)-2)
        return out


def energy(times, witness=True):
    """Exact segment integrals up to decimal precision, including final decay."""
    with localcontext() as ctx:
        ctx.prec = 48
        high, tau, c = components(witness)
        source = series = term = probe = peak = v = D(0)
        last = None
        def segment(dt, drive):
            nonlocal source, series, term, probe, peak, v
            a = drive*high
            z = v-a
            # dt=None means final discharge to zero, duration to infinity
            x = D(0) if dt is None else decay(dt, tau)
            width = D(0) if dt is None else dt
            first = a*width + z*tau*(1-x)
            second = a*a*width + 2*a*z*tau*(1-x) + z*z*tau*(1-x*x)/2
            source += 20*drive*(drive*width-first)
            series += 20*(drive*drive*width-2*drive*first+second)
            term += 20*second
            if witness:
                probe += second/10
            v = a+z*x
            peak = max(peak,v)
        for a, b in intervals(times):
            if last is not None:
                segment(a-last,0)
            segment(b-a,1)
            last = b
        segment(None,0)
        if abs(source-series-term-probe) > D("1e-24"):
            raise AssertionError("power balance")
        numbers = dict(plateau_V=high, tau_ns=tau, peak_V=peak,
                       source_pJ=source, series_pJ=series, load_pJ=term,
                       witness_pJ=probe, max_C_pJ=c*peak**2/2,
                       continuous_high_mW=20*(1-high))
        return {k:round(float(v),12) for k,v in numbers.items()}


def test():
    assert record([0,7,8],8)==[0,8]
    assert record([0,8,9],9)==[0,9]
    assert record([0.25,10.25],8,0.25)==[1,11]
    assert record([0,8.0,16.0],8,-0.5)==[0,8,16]
    assert record([0,7.9999999999],8)==[0]
    assert record([0,10],8,lambda t:0.05*t)==[0,11]
    assert record(edges([77,83]),8)==[77]
    assert record(edges([5,85]),9)==[5,85]
    assert len(edges([5,7,10]))==1 and len(edges([5,8.01]))==1
    assert len(edges([5,9]))==2
    # Launch spacing is not identical to threshold crossing spacing.
    assert record(edges([0,8]),8)==[0] and record(edges([0,8.0000001]),8)==[0,8]
    assert record(edges([0,9]),9)==[0] and record(edges([0,9.0000001]),9)==[0,9]
    report={}
    for w in (False,True):
        always = [0.225,0.25,0.275]
        times = [round(float(edges([0],x,w)[0]),12) for x in always]
        close = edges([0,3.08],witness=w)
        assert len(close)==(1 if w else 2)
        report["loaded" if w else "baseline"] = dict(
            crossings_with_80ps_low=len(close),
            single=energy([0],w), pair=energy([37,43],w),
            rise_ns_at_225_250_275_mV=times)
        assert 0 < times[0] < times[1] < times[2] < 1
    ex = edges([37,43])
    assert len(ex)==2 and record(ex,8)==record(ex,9)==[37]
    report["two_pulses"] = dict(crossings_ns=[round(float(t),12) for t in ex],
                                H=record(ex,8), W=record(ex,9))
    return report


if __name__=="__main__":
    print(json.dumps(test(),sort_keys=True,indent=2))
