"""SW74. Independent test of a missed first latch, before counting."""
from fractions import Fraction as F
from pathlib import Path
import json
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent/'sw61_sw70_v1_0'))
import trio as e


def decay(dt):
    """Enclose exp(-dt/tau) for integer dt in ps, by a geometric tail."""
    x = F(dt*4023, 1100000)
    assert 0 <= x < 32
    term = total = F(1)
    for k in range(1, 32):
        term *= x/k
        total += term
    return 1/(total + term*x/(32-x)), 1/total


def bounds(dt):
    """Single 3 ns pulse from rest. Voltage bounds in whole microvolts."""
    a, b = decay(min(dt, 3000))
    u, v = decay(max(0, dt-3000))
    top = F(2_000_000_000, 4023)
    return (top*(1-b)*u)//1, -((-top*(1-a)*v)//1)


def sample(s, aperture):
    # Only one timing perturbation, on the first sample of word six.
    rise, fall = next(e.above([s], .25))
    return bytes(rise <= e.D(i-20)+e.D('.75')+e.D(aperture(i))/1000 < fall
                 for i in range(140))


def install(raw, lane):
    return (*raw[:6], (lane, *raw[6][1:]), *raw[7:])


def read(raw):
    # Only the frozen and returned records are available to the reader.
    try:
        held = e.seal(raw, copy=e.snapshot(raw))
        return e.audit(1, 1, held, e.snapshot(held))
    except ValueError as ex:
        return str(ex)


def hold(lane, i):
    assert 0 < i < len(lane)
    return lane[:i]+lane[i-1:i]+lane[i+1:]


def trial():
    check = {str(t): bounds(t) for t in [190, 194, 1190, 2190, 3190]}
    assert max(check['190'][1], check['3190'][1]) < 250000
    assert min(check[t][0] for t in ['194', '1190', '2190']) > 250000
    # Search every changed five-lane sample, not only the desired edge.
    search = []
    for start in [4.56, 5]:
        nominal = e.acquire(1, e.old.lines(1, [], [start]))
        assert read(nominal) == ['loss']
        for jitter in [-4, 0, 4]:
            true = sample(start, lambda i: jitter if i == 24 else 0)
            if jitter == 0:
                assert true == nominal[6][0]
            assert read(install(nominal, true)) == ['loss']
            for i in range(1, len(true)):
                actual = hold(true, i)
                if true == actual:
                    continue
                altered = install(nominal, actual)
                search.append(dict(start_ns=start, jitter_ps=jitter, address=i,
                                   before=[j for j,b in enumerate(true) if b],
                                   after=[j for j,b in enumerate(actual) if b],
                                   nominal_equal=altered == nominal,
                                   reading=read(altered)))
    witness = next(t for t in search if t['start_ns'] == 4.56 and
                   t['jitter_ps'] == 4 and t['address'] == 24)
    assert witness['nominal_equal'] and witness['reading'] == ['loss']
    assert witness['before'] == [24,25,26] and witness['after'] == [25,26]
    assert any(t['reading'] == 'C length' for t in search)
    # Outside F. Common phase displacement of C and its measurement reference.
    offset = 100
    assert sample(5, lambda i: offset) == nominal[6][0]
    twin = e.acquire(1, e.old.lines(1, [], [4.25,7.45]))
    lone = e.acquire(1, e.old.lines(1, [], [4.25]))
    ab, abc = [e.replace(twin, lone, k) for k in ['AB','ABC']]
    assert read(ab) == 'C length'
    assert abc == lone and read(abc) == ['loss']
    return dict(microvolts=check, tested_positions_per_trace=139,
                altered_cases=search, AB=read(ab),
                outside_F=dict(ABC_equal=abc==lone, ABC_reading=read(abc),
                               common_phase_ps=offset, relative_ps=offset-offset,
                               common_reading=read(nominal)))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Disable optimization')
    print(json.dumps(trial(), indent=2))
