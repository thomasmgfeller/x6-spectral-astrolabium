"""SW83. P and Q have separate first registers, word counters and FIFO pairs."""
from pathlib import Path
import sys
import json

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent/'sw71_sw80_v1_0'),
                str(HERE.parent/'sw61_sw70_v1_0')]
import transport
import trio
import zeit82


def capture(p, q, hp=None, hq=None):
    # Only the signal generator knows about holds and true samples.
    return (tuple(transport.transfer(list(p), hp)),
            tuple(transport.transfer(list(q), hq)))


def read(run, n, other, banks, rows, aborts=None):
    # Terminal barrier. No access to waveform, injected faults or labels.
    if not zeit82.accepted(n, rows):
        raise ValueError('reference')
    p, q = banks
    if p != q:
        raise ValueError('P/Q')
    raw = (*other[:6], p, *other[6:])
    held = trio.seal(raw, n, run, copy=trio.snapshot(raw), aborts=aborts)
    return trio.audit(run, n, held, trio.snapshot(held))


def attempt(raw, banks, rows):
    try:
        return read(1, 1, raw[:6]+raw[7:], banks, rows)
    except ValueError as err:
        return str(err)


def make(*starts):
    return trio.acquire(1, trio.old.lines(1, [], list(starts)))


def sample(start, address, jitter):
    # Exact comparison against SW62 Decimal threshold interval.
    a, b = next(trio.above([start], .25))
    return bytes(a <= trio.D((i-20)*1000+750+(jitter if i == address else 0))/1000 < b
                 for i in range(140))


def bits(lanes):
    return ''.join(map(str, lanes[0][24:28]))


def edge(start, address, rows):
    raw = make(start)
    nominal = raw[6]
    p = (sample(start, address, 4), *nominal[1:])
    q = (sample(start, address, 0), *nominal[1:])
    assert nominal == q and p != q
    hp = (0, address)
    clean = capture(q, q)
    held = capture(p, q, hp)
    assert clean == held == (nominal, nominal)
    cases = {'nominal': clean, 'skew_only': capture(p, q),
             'hold_P_with_skew': held, 'P_and_Q_late': capture(p, p),
             'hold_P_both_late': capture(p, p, hp),
             'hold_Q_both_late': capture(p, p, None, hp),
             'common_hold_both_late': capture(p, p, hp, hp)}
    readings = {k:attempt(raw, v, rows) for k,v in cases.items()}
    for k,v in readings.items():
        assert v == ('P/Q' if k in ('skew_only','hold_P_both_late',
                                    'hold_Q_both_late') else ['loss']), (k,v)
    return dict(start_ps=round(start*1000), address=address,
                aperture_ps=[4,0], P_in=bits(p), Q_in=bits(q),
                P_out=bits(held[0]), Q_out=bits(held[1]),
                equal_all_visible_inputs=(held == clean), readings=readings)


def trial():
    rows = [(i,0,0,1000,False) for i in range(2)]
    pair, lone = make(4.25,7.45), make(4.25)
    checks = {}
    for rep in ('AB','ABC'):
        raw = trio.replace(pair,lone,rep)
        checks[rep] = attempt(raw, capture(raw[6],raw[6]), rows)
    assert checks == {'AB':'C length','ABC':['loss']}
    assert trio.replace(pair,lone,'ABC') == lone
    nominal = make(5)
    c = nominal[6]
    assert sample(5,25,0) == c[0]
    controls = {}
    for tag,hp,hq in [('normal',None,None),('P',(0,25),None),
                      ('Q',None,(0,25)),('common',(0,25),(0,25))]:
        controls[tag] = attempt(nominal, capture(c,c,hp,hq), rows)
    assert controls == dict(normal=['loss'],P='P/Q',Q='P/Q',common=['loss'])
    for missing in (rows[:1],rows[1:]):
        assert attempt(nominal,capture(c,c),missing) == 'reference'
    return dict(marks=rows, edges=[edge(4.56,24,rows),edge(4.564,27,rows)],
                address25=controls, shared_AB=checks['AB'],
                outside_model_ABC=checks['ABC'])


if __name__ == '__main__':
    print(json.dumps(trial(), indent=2, sort_keys=True))
