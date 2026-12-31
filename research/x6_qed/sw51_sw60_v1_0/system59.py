"""SW59. Fixed SW17 fixtures and independent synthetic end-to-end checks."""
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import duo

sw17 = duo.old.blindtest
N = 36000
PLAN = ((5901, 'ideal', True), (5902, 'null', False), (5903, 'light', True))


def drive(wave):
    signals = [[], [], [], [], []]
    ledger = []
    for i, (aborted, ticks) in enumerate(wave):
        ledger.append(aborted)
        signals[0].append(80*i+5)
        for j, mask in enumerate(ticks):
            for p in range(4):
                if mask & (1 << p):
                    signals[p+1].append(80*i+10*j+5)
    return tuple(map(tuple, signals)), tuple(ledger)


def snapshot(obj):
    """Read fixed model memory again. No new acquisition or resampling."""
    if isinstance(obj, tuple):
        return tuple(snapshot(x) for x in obj)
    if isinstance(obj, bytes):
        return memoryview(obj).tobytes()
    return obj


def bind(run, banks, ledger):
    return duo.seal(banks, N, run, copy=snapshot(banks), log=duo.PROTOCOL, aborts=ledger)


def controls(run, held, assigned, key, lines, ledger):
    # Each control starts from an unmodified input. No call to score.
    swap = list(key)
    j = next(j for j, label in enumerate(swap) if label != swap[0])
    swap[0], swap[j] = swap[j], swap[0]
    reject = duo.old.block
    reasons = dict(key_swap=reject(sw17.reveal, run, assigned, swap))
    table = held[0][-1]
    modified = table[:-1] + bytes([table[-1] ^ 1])
    exported = ((*held[0][:-1], modified), *held[1:])
    reasons['changed_export'] = reject(duo.audit, run, N, held, exported)
    starts = (lines[0][0], 8.2, *lines[0][1:])
    banks = duo.acquire(N, (starts, *lines[1:]))
    reasons['extra_START'] = reject(bind, run, banks, ledger)
    return reasons


def exercise(run, name, expected):
    key = sw17.key_for(run)
    assigned = sw17.pack(run, key)
    wave, diagnosis = sw17.fixture(run, name, key)
    sw17.require(len(wave) == len(diagnosis) == len(key) == N, 'incomplete plan')
    lines, ledger = drive(wave)
    held = bind(run, duo.acquire(N, lines), ledger)
    values = duo.audit(run, N, held, snapshot(held))
    rejected = controls(run, held, assigned, key, lines, ledger) if run == 5901 else {}
    labels = sw17.reveal(run, assigned, key)
    sw17.require(len(values) == N, 'truncated acquisition')
    for i, (got, target) in enumerate(zip(values, diagnosis), 1):
        sw17.require(got == target, (run, i, got, target))
    counts = Counter(values)
    if name == 'light':
        sw17.require(all(counts[x] > 0 for x in sw17.FAILURES), 'missing failure class')
    hits, wrong, direct = sw17.independent(key, diagnosis)
    result = duo.old.statistik.score(labels, values)
    low = result['arms']['XY']['bound_numerator']
    high = result['max_upper_numerator']
    sw17.require(low == max(0, hits-144) and high == min(6000, 6144-wrong), 'bounds')
    sw17.require(result['pass'] is direct is expected, 'verdict')
    return dict(run=run, profile=name, ids_checked=N, counts=dict(counts),
                key_sha256=sha256(assigned).hexdigest(),
                table_sha256=sha256(held[0][-1]).hexdigest(),
                hits_XY=hits, min_reference_errors=wrong, L=low, U_max=high,
                denominator=6000, verdict=result['pass'], independent=direct,
                rejected=rejected)


if __name__ == '__main__':
    results = [exercise(*entry) for entry in PLAN]
    print(json.dumps(dict(synthetic=True, series=results), sort_keys=True, indent=2))
