"""SW12. Predetermined START ledger and independent tick-wide reader A."""
import hashlib
import itertools
import json
import struct
from collections import Counter


HEAD = struct.Struct(">8sII")
START = struct.Struct(">II")
RECORD = struct.Struct(">IIB8B")
LEDGER = b"SW11/v1R"
CHANNEL = b"SW11/v1A"


def _header(kind, run, n):
    if type(run) is not int or not 1 <= run <= 0xffffffff:
        raise ValueError("run")
    if type(n) is not int or not 1 <= n <= 36_000:
        raise ValueError("n")
    return HEAD.pack(kind, run, n)


def register(run, n):
    """Schedule independent of detection. Archive before processing any pulses."""
    header = _header(LEDGER, run, n)
    return header + b"".join(START.pack(i+1, 8*i) for i in range(n))


def capture(run, wave):
    """Encode all sampled ticks before any reconstruction or selection."""
    if type(wave) is not tuple:
        raise ValueError("wave")
    raw = bytearray(_header(CHANNEL, run, len(wave)))
    for i, frame in enumerate(wave):
        if type(frame) is not tuple or len(frame) != 2:
            raise ValueError("frame")
        abort, ticks = frame
        if type(abort) is not int or abort not in (0, 1):
            raise ValueError("abort")
        if type(ticks) is not tuple or len(ticks) != 8:
            raise ValueError("ticks")
        if any(type(mask) is not int or not 0 <= mask <= 15 for mask in ticks):
            raise ValueError("mask")
        raw.extend(RECORD.pack(i+1, 8*i, abort, *ticks))
    return bytes(raw)


def _status(abort, ticks):
    if abort:
        return "abort"
    count = sum(mask.bit_count() for mask in ticks)
    if count == 0:
        return "loss"
    if count > 1:
        return "double"
    for mask in ticks[2:6]:
        if mask:
            return "-" if mask & 0b1010 else "+"
    return "invalid"


def decode(run, n, data):
    """Validate exactly n frames against the expected run and reconstruct A."""
    header = _header(CHANNEL, run, n)
    if type(data) is not bytes or len(data) != HEAD.size + RECORD.size * n:
        raise ValueError("length/type")
    if data[:HEAD.size] != header:
        raise ValueError("header")
    rows = []
    for i, row in enumerate(RECORD.iter_unpack(data[HEAD.size:])):
        sid, t0, abort = row[:3]
        ticks = row[3:]
        if sid != i+1 or t0 != 8*i:
            raise ValueError("trial/time")
        if abort > 1 or max(ticks) > 15:
            raise ValueError("noncanonical frame")
        rows.append((sid, t0, abort, ticks, _status(abort, ticks)))
    return tuple(rows)


def _check(ok):
    if not ok:
        raise AssertionError("SW12")


def test():
    # Complete 0, 1, 2-bit supports, all ticks occupied, with and without abort.
    wave, expected = [], []
    for size in (0, 1, 2, 32):
        for bits in itertools.combinations(range(32), size):
            masks = [0]*8
            for bit in bits:
                masks[bit//4] |= 1 << (bit%4)
            if size == 1:
                label = "+-"[bits[0]%2] if 8 <= bits[0] < 24 else "invalid"
            else:
                label = "loss" if size == 0 else "double"
            wave.extend([(0, tuple(masks)), (1, tuple(masks))])
            expected.extend([label, "abort"])
    raw = capture(1, tuple(wave))
    decoded = decode(1, len(wave), raw)
    _check([(r[2], r[3]) for r in decoded] == wave)
    _check([r[4] for r in decoded] == expected)
    _check(register(1, len(wave))[HEAD.size:] ==
           b"".join(START.pack(*r[:2]) for r in decoded))

    # A single change in the header, timing or reserved positions is malformed.
    # Flipping any real observation bit gives a distinct decoded record.
    one = capture(1, (wave[0],))
    valid_changes = rejected = 0
    for byte in range(len(one)):
        for bit in range(8):
            mutated = bytearray(one)
            mutated[byte] ^= 1 << bit
            try:
                row, = decode(1, 1, bytes(mutated))
            except ValueError:
                rejected += 1
            else:
                _check((row[2], row[3]) != wave[0])
                _check(capture(1, ((row[2], row[3]),)) == mutated)
                valid_changes += 1
    _check(valid_changes == 33 and rejected == 231)
    ledger = register(1, 36_000)
    _check(len(ledger) == 288016 and START.unpack(ledger[-8:]) == (36000, 287992))
    return dict(ledger_run_1_sha256=hashlib.sha256(ledger).hexdigest(),
                ledger_bytes=len(ledger), full_capture_bytes=HEAD.size + 36000*RECORD.size,
                local_cases=len(wave), statuses=dict(Counter(expected)),
                visible_bit_changes=valid_changes, malformed_bits_rejected=rejected)


if __name__ == "__main__":
    print(json.dumps(test(), indent=2, sort_keys=True))
