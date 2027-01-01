"""Whole-series comparison at the SW111 interface, including short D pulses."""
from pathlib import Path
import sys
import json
from decimal import Decimal
from hashlib import sha256

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "sw111_sw120_v1_0"))
from serien114 import N, b, w, h, cell, e, first_register, digest, deliver


def compare():
    run, profile, required = b.PLAN[0]
    assert run == 6901 and required
    key = b.deck.key_for(run)
    plan = b.deck.pack(run, key)
    wave, _ = b.deck.fixture(run, profile, key)
    data, aborts = b.drive(wave)
    lines = (tuple(80*i + 5 for i in range(N)), *data[1:])
    assert all(x % 10 == 5 for row in lines for x in row) and not any(aborts)
    quiet = min(y-x-3 for row in lines for x, y in zip(row, row[1:]))
    assert quiet == 47
    raw = e.acquire(N, lines)
    ranges = w.nominal(lines)
    p = first_register(ranges)
    q = raw[6]
    assert q == p
    epoch = (run, 'all5')
    other = raw[:6] + raw[7:]
    r = h.seal(N, h.observe(lines, N))
    rows = h.zero(N)

    def interface(intervals, bits, edits):
        packet, banks = deliver(epoch, bits, q, edits)
        return (epoch, packet, run, N, other, banks, rows, r, w.observe(intervals, N), aborts)

    good = interface(ranges, p, ())
    expected = cell.read(*good)
    labels = b.deck.reveal(run, plan, key)
    stats = e.old.statistik.score(labels, expected)
    assert len(expected) == N == 36000 and stats['pass']
    prior = json.loads((HERE.parent/'sw111_sw120_v1_0/serien114.json').read_bytes())[-1]
    assert prior['P_sha256'] == digest(p)
    assert prior['bounds'] == {k:v['bound_numerator'] for k,v in stats['arms'].items()}
    tests = []
    for i in (23, 26):
        for width in ('20', '2', '0.000001'):
            alt = w.insert(ranges, 0, i*1000+750, Decimal(width))
            d = first_register(alt)
            assert d[1:] == p[1:]
            assert [j for j,(a,c) in enumerate(zip(p[0],d[0])) if a!=c] == [i]
            assert digest(d) == prior['controls'][str(i)]['input_sha256']
            # No replacement of J, E or Q. Only C selects the opposite rail.
            bad = interface(alt, d, [(0,i,'invert',0)])
            assert bad == good
            found = cell.read(*bad)
            assert len(found) == N and found == expected
            assert e.old.statistik.score(labels, found) == stats
            record = bad[1]['original'][0][p[0][i]]
            assert record.ack == (1+p[0][i],) and not record.alarm
            tests.append(dict(address=i, width_ps=width, input_D=d[0][i],
                              stored=bad[5][0][0][i], code=record.copied,
                              input_sha256=digest(d), equal_fields=len(bad),
                              equal_ids=len(found), equal_SW16=True))
            del bad
    return dict(ids=N, quiet_ns=quiet, bits=sum(map(len,p)), stored_sha256=digest(p),
                results_sha256=sha256(json.dumps(list(expected)).encode()).hexdigest(),
                bounds=prior['bounds'], SW16=stats['pass'], variants=tests)


if __name__ == '__main__':
    print(json.dumps(compare(), sort_keys=True, indent=2))
