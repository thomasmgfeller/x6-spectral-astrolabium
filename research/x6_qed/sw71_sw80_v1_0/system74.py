"""Full F replays using SW69 fixtures. No truth input to the reader."""
from functools import lru_cache
from hashlib import sha256
import json
from math import ceil
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent/'sw61_sw70_v1_0')]
import blind69 as b
import zeit
import transport

N = b.N
NS = 10**9  # attoseconds


@lru_cache(None)
def edges(local):
    return tuple((ceil(up*NS), ceil(down*NS)) for up, down in b.trio.above(local, .25))


def sample(lines):
    lanes = []
    for line in lines:
        lane = bytearray(80*N+60)
        for base, local in b.trio.sw42.chunks(line):
            for up, down in edges(local):
                # The chosen offsets keep each sample in its nominal ns.
                for k in range(up//NS, down//NS+1):
                    i = 20+base+k
                    t = k*NS+750_000_000+zeit.error_as(i)
                    if up <= t < down:
                        lane[i] = 1
        lanes.append(bytes(lane))
    return tuple(lanes)


def read(run, records, reports, aborts):
    # At terminal barrier, after the waiting interval and transfer
    if not zeit.accepted(reports):
        raise ValueError('reference')
    held = b.bind(run, records, aborts)
    return b.trio.audit(run, N, held, b.trio.snapshot(held))


def trial(run, profile, expected):
    key = b.deck.key_for(run)
    packed = b.deck.pack(run, key)
    wave, truth = b.deck.fixture(run, profile, key)
    lines, aborts = b.drive(wave)
    raw = b.trio.acquire(N, lines)
    timed = sample(lines)
    reports = zeit.reports()
    assert timed == raw[6] == b.predict_c(wave)
    stored = tuple(transport.transfer(list(timed)))
    marks = int(reports[0][1]), int(reports[-1][1])
    watched = b.trio.monitor(N, marks=marks)
    records = (*raw[:6], stored, raw[7], watched)
    values = read(run, records, reports, aborts)
    assert stored == timed and len(values) == N and list(values) == list(truth)
    controls = {}
    if run == 6901:
        nominal = [(idx, 0, delay, voltage, reset)
                   for idx, _, delay, voltage, reset in reports]
        lost = tuple(transport.transfer(list(raw[6]), hold=(0, 25)))
        assert lost == (bytes(26) + raw[6][0][26:], *raw[6][1:])
        assert raw[6][0][25:28] == bytes([1]*3) and lost[0][25:28] == bytes([0,1,1])
        changed = (*raw[:6], lost, *raw[7:])
        observed = read(run, changed, nominal, aborts)
        assert observed == values
        controls['held_before_index'] = dict(accepted=True, address=25,
                                              lane='START', changed_bits=1,
                                              equal_decoded_ids=len(observed))
        for name, rows in [('no_end', reports[:-1]), ('no_start', reports[1:])]:
            try:
                read(run, records, rows, aborts)
            except ValueError as e:
                assert str(e) == 'reference'
                controls[name] = 'blocked'
            else:
                raise AssertionError(name)
    labels = b.deck.reveal(run, packed, key)
    actual = b.trio.old.statistik.score(labels, values)
    bounds, independent = b.bounds(key, truth)
    assert bounds == {k:v['bound_numerator'] for k,v in actual['arms'].items()}
    assert actual['pass'] is independent is expected
    return dict(run=run, profile=profile, ids=len(values), markers=len(reports),
                C_bits=sum(map(len, stored)), C_sha256=sha256(b''.join(stored)).hexdigest(),
                same_as_nominal=True, accepted=True, SW16=expected, bounds=bounds,
                denominator=6000, controls=controls)


if __name__ == '__main__':
    print(json.dumps([trial(*args) for args in b.PLAN], sort_keys=True, indent=2))
