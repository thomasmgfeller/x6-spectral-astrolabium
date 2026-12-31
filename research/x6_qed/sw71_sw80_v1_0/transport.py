"""SW73. Nominal clocks, deterministic event order, no analogue CDC model."""
from collections import deque
from hashlib import sha256
from itertools import product
import json

N = 80 * 36000 + 60
ENC = {bytes(v): i for i, v in enumerate(product(range(2), repeat=4))}
DEC = tuple(ENC)
MASK = (1 << 20) - 1


class Veto(ValueError):
    pass


def pack(lanes, hold):
    # The source is not accessible downstream. There is no bit tag before packing.
    if hold is not None:
        lane, t = hold
        row = lanes[lane]
        lanes = list(lanes)
        lanes[lane] = row[:t] + row[t-1:t] + row[t+1:]
    for i, (a,b,c,d,e) in enumerate(zip(*(map(ENC.__getitem__,
            map(bytes, zip(x[::4], x[1::4], x[2::4], x[3::4]))) for x in lanes))):
        yield i << 20 | a << 16 | b << 12 | c << 8 | d << 4 | e


def fifo(words, delay, fault=None):
    # Times in ps. First complete word at origin. Write precedes simultaneous ACK.
    q = deque()
    ack = delay
    high = 0
    stored = []
    def pop():
        w = q.popleft()
        if fault and w >> 20 == fault[1]:
            kind = fault[0]
            if kind == 'loss':
                return
            if kind == 'swap':
                stored.insert(-1, w)
                return
            if kind == 'repeat':
                stored.append(w)
            if kind == 'flip':
                w ^= 1
        stored.append(w)
    for i, w in enumerate(words):
        t = 4000 * i
        while q and ack < t:
            pop()
            ack += 3200
        if not q and ack < t:   # skip unused slots
            ack += (t - ack + 3199) // 3200 * 3200
        if len(q) == 64:
            raise Veto('overflow')
        q.append(w)
        high = max(high, len(q))
    while q:
        pop()
        ack += 3200
    return stored, high


def readback(words, count, gaps):
    if len(words) != count:
        raise Veto('count')
    out = []
    for i, w in enumerate(words):
        if w >> 20 != i:
            raise Veto('index')
        # Frozen word and address held across retry intervals until ACK.
        elapsed = 0
        for gap in gaps.get(i, (3200,)):
            elapsed += gap
            if elapsed > 2_000_000:
                raise Veto('timeout')
        out.append(w)
    return tuple(out)


def run(lanes, hold=None, delay=200000, fault=None, gaps=None):
    size = len(lanes[0])
    if len(lanes) != 5 or not 140 <= size <= N or (size-60) % 80 or any(
            len(x) != size or max(x) > 1 for x in lanes):
        raise Veto('format')
    count = size // 4
    words = tuple(pack(lanes, hold))
    a, ha = fifo(words, delay)
    b, hb = fifo(words, delay, fault)
    original = readback(a, count, {})
    if original != readback(b, count, gaps or {}):
        raise Veto('copies')
    if fault and fault[0] == 'export':
        a[fault[1]] ^= 1
    if readback(a, count, {}) != original or readback(b, count, {}) != original:
        raise Veto('original')
    out = [bytearray() for _ in range(5)]
    for w in original:
        for row, shift in zip(out, (16,12,8,4,0)):
            row.extend(DEC[(w >> shift) & 15])
    return list(map(bytes, out)), [ha,hb]


def transfer(lanes, hold=None):
    return run(lanes, hold)[0]


def main():
    src = [bytes(20) + (bytes(5+10*i) + bytes([1])*3 + bytes(72-10*i))*36000
           + bytes(40) for i in range(5)]
    dst, high = run(src)
    assert src == dst and high == [51,51]
    result = dict(samples_per_lane=N, words_per_copy=N//4,
                  bytes_per_copy=N//4*5, high_water_at_200ns=high,
                  roundtrip_sha256=sha256(b''.join(dst)).hexdigest())
    # Two IDs with both guard intervals. Indices 4/5, 24/25 and 44/45
    # straddle the first ID, the second ID and the start of the tail.
    short = [x[:180] + bytes(40) for x in src]
    assert transfer(short) == short
    held = []
    for i in range(5):
        t = 25 + 10*i
        saved = transfer(short, (i,t))
        assert saved[i][t:t+3] == bytes([0,1,1])
        assert sum(a != b for a,b in zip(b''.join(short), b''.join(saved))) == 1
        held.append([i,t])
    result['undetected_holds'] = held
    delays = {}
    for d in (200000, 255999, 256000, 300000):
        try:
            delays[d] = run([x[:820]+bytes(40) for x in src], delay=d)[1]
        except Veto as exc:
            delays[d] = str(exc)
    assert list(delays.values()) == [[51,51],[64,64],'overflow','overflow']
    result['delay_ps'] = delays
    faults = {}
    for kind, expected in (('loss','count'), ('repeat','count'), ('swap','index'),
                           ('flip','copies'), ('export','original')):
        for i in (0,4,5,6,7,24,25,44,45,54):
            if kind == 'swap' and i == 0:
                continue
            try:
                run(short, fault=(kind,i))
            except Veto as exc:
                assert str(exc) == expected
                faults[f'{kind}_{i}'] = str(exc)
            else:
                raise AssertionError((kind,i))
    result['veto'] = faults
    for gap in (2000000,2000001):
        try:
            got, _ = run(short, gaps={54:(1000000,gap-1000000)})
            assert gap == 2000000 and got == short
            result[str(gap)] = 'read'
        except Veto as exc:
            assert gap == 2000001 and str(exc) == 'timeout'
            result[str(gap)] = str(exc)
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
