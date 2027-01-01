"""SW129. Independent local tests of hypothetical information channels."""
from fractions import Fraction as F
from itertools import product
import json


def mark(t):
    # Same phase as J, rounding to 10 ps with positive half ties upwards.
    return 10*((t+16+5)//10)


def observe(bit, pulse):
    def sample(t):
        return bit ^ int(pulse is not None and pulse[0] <= t < pulse[1])

    # Only local plateaux far from regular edges. Time origin is the P request.
    # Hold the normal rail selection (in C), with all regular events unchanged.
    width = 0 if pulse is None else pulse[1]-pulse[0]
    assert 0 <= width < 40
    assert sample(16) == bit
    dropped = int(width > 0)
    def pending(t):
        return int(pulse is not None and pulse[0] <= t < min(pulse[1], pulse[0]+40))

    return {
        'old': (sample(16), (), bit, 1+bit, 105, 125, 275, 425, 565, 585),
        'late': sample(4),
        'qualified_3ps': int(width >= 3),
        'pending_at_4': pending(4),
        'ideal_count': dropped,
        'ideal_marks': tuple(map(mark, pulse)) if dropped else (),
        'pending_at_0': pending(0),
    }, sample(0)


def policies(rows, fields):
    projections = [tuple(row[field] for field in fields) for row, _ in rows]
    keys = list(dict.fromkeys(projections))
    safe = exact = 0
    for bits in product((0, 1), repeat=len(keys)):
        rule = dict(zip(keys, bits))
        y = [rule[p] for p in projections]
        # Control mandatory. Non-mandatory records may be vetoed.
        safe += int(y[0] == 1 and all(not allow or obs['old'][2] == d
                                      for allow, (obs, d) in zip(y, rows)))
        exact += int(y == [d for _, d in rows])
    return dict(classes=len(keys), rules=2**len(keys), veto_rules=safe,
                reconstruction_rules=exact)


def test(address, bit):
    # All endpoints strict at each of the three sample times.
    rows = [observe(bit, p) for p in
            (None, (F(-3, 4), F(-1, 4)), (F(-1, 4), F(1, 4)))]
    assert [d for _, d in rows] == [bit, bit, 1-bit]
    assert rows[1][0]['ideal_marks'] == rows[2][0]['ideal_marks'] == (20, 20)
    weak = ('old', 'late', 'qualified_3ps', 'pending_at_4')
    result = {
        'late_and_filtered': policies(rows, weak),
        'plus_ideal_counter': policies(rows, weak + ('ideal_count',)),
        'plus_counter_and_marks': policies(rows, weak + ('ideal_count', 'ideal_marks')),
        'with_synchronous_pending': policies(rows, weak + ('pending_at_0',)),
    }
    assert [(x['classes'], x['veto_rules'], x['reconstruction_rules'])
            for x in result.values()] == [(1, 0, 0), (2, 1, 0), (2, 1, 0), (2, 1, 1)]
    return dict(address=address, observations=[o for o, _ in rows],
                actual=[d for _, d in rows], policies=result)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    print(json.dumps([test(23, 0), test(26, 1)], sort_keys=True, indent=2))
