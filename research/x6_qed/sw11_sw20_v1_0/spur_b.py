"""SW13 independent port recorder. All times are integer ticks."""
from itertools import combinations
import json
from struct import Struct

HEAD = Struct(">4sII7s")
ROW = Struct(">IIB4B")
MAGIC = b"SW.B"
CONFIG = b"SW11/v1"


def _header(run, n):
    if type(run) is not int or not 1 <= run <= 0xffffffff:
        raise ValueError("B run")
    if type(n) is not int or not 1 <= n <= 36000:
        raise ValueError("B size")
    return HEAD.pack(MAGIC, run, n, CONFIG)


def capture(run, wave):
    """Transpose the unfiltered 8 x 4 bits at each START into four shift registers."""
    if type(wave) is not tuple:
        raise ValueError("B input")
    stream = bytearray(_header(run, len(wave)))
    for i, trial in enumerate(wave, 1):
        if type(trial) is not tuple or len(trial) != 2:
            raise ValueError("B trial")
        abort, ticks = trial
        if type(abort) is not int or abort not in (0, 1):
            raise ValueError("B abort")
        if type(ticks) is not tuple or len(ticks) != 8 or any(
                type(m) is not int or not 0 <= m <= 15 for m in ticks):
            raise ValueError("B mask")
        ports = []
        for bit in (1, 2, 4, 8):
            reg = 0
            for mask in ticks:
                reg = (reg >> 1) | (128 if mask & bit else 0)
            ports.append(reg)
        stream.extend(ROW.pack(i, (i - 1) * 8, abort, *ports))
    return bytes(stream)


def _status(abort, ports):
    if abort:
        return "abort"
    mass = sum(p.bit_count() for p in ports)
    if mass == 0:
        return "loss"
    if mass > 1:
        return "double"
    if not (sum(ports) & 0x3c):
        return "invalid"
    return "-" if ports[1] or ports[3] else "+"


def decode(run, n, data):
    """Return immutable (ID, start, abort, 8 masks, status) records or reject."""
    expected = _header(run, n)
    if (type(data) is not bytes or len(data) != HEAD.size + n * ROW.size
            or not data.startswith(expected)):
        raise ValueError("B envelope")
    rows = []
    for k in range(n):
        i, t0, abort, *ports = ROW.unpack_from(data, HEAD.size + k * ROW.size)
        if i != k + 1 or t0 != 8 * k or abort > 1:
            raise ValueError("B ledger")
        ticks = [0] * 8
        for p, reg in enumerate(ports):
            while reg:
                j = reg.bit_length() - 1
                ticks[j] |= 1 << p
                reg ^= 1 << j
        rows.append((i, t0, abort, tuple(ticks), _status(abort, ports)))
    return tuple(rows)


def selftest():
    # Fixtures enumerate slots as 4*time + port, independently of the byte order.
    sets = [bits for k in range(4) for bits in combinations(range(32), k)]
    sets.append(tuple(range(32)))
    samples, expected = [], []
    for abort in (0, 1):
        for bits in sets:
            word = sum(1 << bit for bit in bits)
            masks = tuple((word >> (4 * j)) & 15 for j in range(8))
            samples.append((abort, masks))
            if abort:
                label = "abort"
            elif not bits:
                label = "loss"
            elif len(bits) > 1:
                label = "double"
            elif bits[0] not in range(8, 24):
                label = "invalid"
            else:
                label = "+-"[bits[0] % 2]
            expected.append(label)
    wave = tuple(samples)
    n = len(wave)
    data = capture(0xffffffff, wave)
    decoded = decode(0xffffffff, n, data)
    for i, (ident, start, abort, ticks, label) in enumerate(decoded):
        if (ident, start, (abort, ticks), label) != (i+1, 8*i, wave[i], expected[i]):
            raise AssertionError(i)
    # Confirm wire convention directly, independently of round-trip tests.
    for pos in range(32):
        off = HEAD.size + (1 + pos) * ROW.size + 9
        if data[off:off+4] != (1 << (8*(pos % 4) + pos//4)).to_bytes(4, "little"):
            raise AssertionError("port order")
    bad = [data[:-1], data+b"X"]
    for index in range(HEAD.size+9):
        altered = bytearray(data)
        altered[index] ^= 128
        bad.append(bytes(altered))
    for item in bad:
        try:
            decode(0xffffffff, n, item)
        except ValueError:
            continue
        raise AssertionError("B structural rejection")
    # Exercise the full study ledger including the final tick.
    full = (wave[0],) * 35999 + (wave[-1],)
    rows = decode(1, 36000, capture(1, full))
    if len(rows) != 36000 or rows[-1] != (36000, 287992, 1, (15,)*8, "abort"):
        raise AssertionError("size")
    return dict(local_vectors=n, port_order_checks=32, structural_rejections=len(bad),
                outcomes={k: expected.count(k) for k in sorted(set(expected))},
                full_size=len(rows), bytes_for_full_size=HEAD.size + ROW.size * len(rows))


if __name__ == "__main__":
    print(json.dumps(selftest(), sort_keys=True, indent=2))
