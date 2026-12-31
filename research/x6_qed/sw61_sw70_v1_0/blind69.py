"""SW69. Public test vectors with a reader isolated from the label sequence."""
import json
import sys
from collections import Counter
from hashlib import sha256
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import trio

deck = trio.old.blindtest
check = deck.require
N, J = 36000, 25824 - 1
PLAN = ((6901,'ideal',True), (6902,'null',False), (6903,'light',True))


def drive(wave):
    start = tuple(80*i + (4.25 if i == J else 5) for i in range(N))
    ports = [[] for _ in range(4)]
    for i, (_, ticks) in enumerate(wave):
        for tick, bits in enumerate(ticks):
            while bits:
                p = bits.bit_length()-1
                ports[p].append(80*i + 10*tick + 5)
                bits ^= (1 << p)
    return (start, *map(tuple, ports)), tuple(a for a,_ in wave)


def predict_c(wave):
    # Independent plan-based prediction. Isolated nominal impulses always
    # yield three consecutive nominal C samples, with a 20 ns leading guard.
    buf = [bytearray(80*N+60) for _ in range(5)]
    for i, (_, ticks) in enumerate(wave):
        k = 20 + 80*i
        s = k + (4 if i == J else 5)
        buf[0][s:s+3] = b'\x01'*3
        for p in range(4):
            for j, value in enumerate(ticks):
                if value & (1 << p):
                    t = k + 10*j + 5
                    buf[p+1][t:t+3] = b'\x01'*3
    return tuple(map(bytes,buf))


def bind(run, raw, aborts):
    return trio.seal(raw, N, run, copy=trio.snapshot(raw),
                     log=trio.PROTOCOL, aborts=aborts)


def flip(record, bank, index):
    line = bytearray(record[bank][0])
    line[index] ^= 1
    edited = (bytes(line), *record[bank][1:])
    return (*record[:bank], edited, *record[bank+1:])


def controls(run, key, sealed_key, raw, held, lines, aborts):
    reject = trio.old.block
    bad = list(key)
    j = next(i for i,v in enumerate(key) if v != key[0])
    bad[0],bad[j] = bad[j],bad[0]
    reasons = dict(swap=reject(deck.reveal, run, sealed_key, bad),
                   C_export=reject(trio.audit, run, N, held, flip(held,6,25)),
                   A_transfer=reject(bind, run, flip(raw,7,12), aborts))
    starts = (*lines[0][:J+1], 80*J+7.45, *lines[0][J+1:])
    pair = trio.acquire(N, (starts, *lines[1:]))
    check(pair[:4] == raw[:4] and pair[8] == raw[8], 'other banks changed')
    check(all(pair[i] != raw[i] for i in (4,5,6,7)), 'missing excitation')
    altered = (*pair[:4], raw[4], raw[5], pair[6], raw[7], pair[8])
    reasons['shared_AB'] = reject(bind, run, altered, aborts)
    check(reasons == dict(swap='assignment changed', C_export='custody',
                          A_transfer='A wire contents', shared_AB='C length'), reasons)
    return reasons


def bounds(labels, truth):
    # Count mistakes in each reference, crediting every unknown to that arm.
    correct, wrong = Counter(), Counter()
    for (arm, state), result in zip(labels, truth):
        if result in ('+','-'):
            (correct if result == state[-1] else wrong)[arm] += 1
    upper = {a: min(6000,6144-wrong[a]) for a in deck.ARMS if a != 'XY'}
    lower = max(0,correct['XY']-144)
    return dict(XY=lower,**upper), lower > 4000 and lower > max(upper.values())


def trial(run, profile, required):
    key = deck.key_for(run)
    sealed_key = deck.pack(run,key)
    wave, truth = deck.fixture(run,profile,key)
    check(len(wave)==len(truth)==len(key)==N, 'plan')
    lines, aborts = drive(wave)
    expected = predict_c(wave)
    raw = trio.acquire(N,lines)
    held = bind(run,raw,aborts)
    values = trio.audit(run,N,held,trio.snapshot(held))
    check(held[6] == expected, 'C vs plan')
    rejected = controls(run,key,sealed_key,raw,held,lines,aborts) if run==6901 else {}
    labels = deck.reveal(run,sealed_key,key)
    check(len(values)==N, 'IDs')
    for i,(x,y) in enumerate(zip(values,truth),1):
        check(x==y,(run,i,x,y))
    counts = Counter(values)
    if profile == 'light':
        check(all(counts[v]>0 for v in deck.FAILURES), 'missing failure class')
    arm_bounds, independent = bounds(key,truth)
    actual = trio.old.statistik.score(labels,values)
    check(arm_bounds == {a:b['bound_numerator'] for a,b in actual['arms'].items()}, 'bounds')
    check(actual['pass'] is independent is required, 'decision')
    return dict(run=run,profile=profile,ids_checked=N,C_bits_checked=sum(map(len,expected)),
                counts=dict(counts),bounds=arm_bounds,L=arm_bounds['XY'],
                U_max=actual['max_upper_numerator'],denominator=6000,
                verdict=actual['pass'],independent=independent,rejected=rejected,
                key_sha256=sha256(sealed_key).hexdigest(),
                table_sha256=sha256(held[0][-1]).hexdigest())


if __name__=='__main__':
    print(json.dumps(dict(synthetic=True,series=[trial(*r) for r in PLAN]),
                     sort_keys=True,indent=2))
