"""SW18. QEDR0001 byte-level reference. No physical FPGA or clock model."""
import json
from struct import Struct
from zlib import crc32

MAGIC = b"QEDR0001"
HEAD = Struct(">8sBBHII")
CRC = Struct(">I")
PREAMBLE = {"A": Struct(">8sII"), "B": Struct(">4sII7s")}
WIDTH = {"A": 17, "B": 13}
PREFIX = Struct(">IIB")


def _identity(run, tag):
    if type(run) is not int or not 1 <= run <= 0xffffffff:
        raise ValueError("run")
    if type(tag) is not str or tag not in WIDTH:
        raise ValueError("path")


def _payload(run, tag, raw):
    h = PREAMBLE[tag]
    if type(raw) is not bytes or len(raw) < h.size:
        raise ValueError("raw size")
    n = h.unpack_from(raw)[2]
    if not 1 <= n <= 36000 or len(raw) != h.size + n*WIDTH[tag]:
        raise ValueError("raw count")
    expected = (h.pack(b"SW11/v1A", run, n) if tag == "A" else
                h.pack(b"SW.B", run, n, b"SW11/v1"))
    if not raw.startswith(expected):
        raise ValueError("reader")
    for i in range(n):
        offset = h.size + i*WIDTH[tag]
        sid, start, aborted = PREFIX.unpack_from(raw, offset)
        if sid != i+1 or start != 8*i or aborted > 1:
            raise ValueError("START")
        if tag == "A" and max(raw[offset+9:offset+17]) > 15:
            raise ValueError("tick")


def _seal(body):
    return bytes(body) + CRC.pack(crc32(body))


def encode(run, tag, raw):
    _identity(run, tag)
    _payload(run, tag, raw)
    return _seal(HEAD.pack(MAGIC, ord(tag), 0, 0, run, len(raw)) + raw)


def decode(run, tag, wire):
    _identity(run, tag)
    if type(wire) is not bytes or not 24 <= len(wire) <= 24+PREAMBLE[tag].size+36000*WIDTH[tag]:
        raise ValueError("frame size")
    expected = (MAGIC, ord(tag), 0, 0, run, len(wire)-24)
    if HEAD.unpack_from(wire) != expected:
        raise ValueError("frame header")
    if crc32(wire[:-4]) != CRC.unpack_from(wire, len(wire)-4)[0]:
        raise ValueError("CRC")
    raw = wire[HEAD.size:-4]
    _payload(run, tag, raw)
    return raw


def transfer(wire, capacity, readiness):
    """One frozen buffer. Refuse insufficient capacity before any output."""
    if len(wire) > capacity:
        raise ValueError("overflow")
    data = bytearray()
    for ready in readiness:
        # Valid until the last byte has been accepted. Hold data while stalled.
        current = wire[len(data)]
        if ready:
            data.append(current)
            if len(data) == len(wire):
                return bytes(data)
    raise ValueError("timeout")


def _check(ok):
    if not ok:
        raise AssertionError("SW18")


def _reject(problem, callback, *args):
    try:
        callback(*args)
    except ValueError:
        return problem
    raise AssertionError(problem)


def test():
    _check(crc32(b"123456789") == 0xcbf43926)
    result = {}
    for tag in "AB":
        # One last-tick observation on port 3. Aborted trials retain all bits.
        sample = (bytes.fromhex("535731312f7631410000000100000001"
                                "0000000100000000010000000000000008") if tag=="A" else
                  bytes.fromhex("53572e420000000100000001535731312f7631"
                                "00000001000000000100000080"))
        wire = encode(1, tag, sample)
        _check(decode(1, tag, wire) == sample)
        _check(transfer(wire, len(wire), [False,False,True]*len(wire)) == wire)
        errors = [
            _reject("overflow", transfer, wire, len(wire)-1, ()),
            _reject("timeout", transfer, wire, len(wire), [True]*(len(wire)-1)),
            _reject("run", decode, 2, tag, wire),
            _reject("path", decode, 1, "B" if tag=="A" else "A", wire),
            _reject("cut", decode, 1, tag, wire[:-1]),
            _reject("repeat", decode, 1, tag, wire+wire)]
        for j in range(len(wire)*8):
            w = bytearray(wire)
            w[j//8] ^= 1 << (j%8)
            _reject("single bit", decode, 1, tag, bytes(w))
        row = HEAD.size + PREAMBLE[tag].size
        for name, pos, mask in (("version",7,1), ("fault",9,1), ("reserved",11,1),
                                ("length",19,1), ("config",row-1,1),
                                ("id",row+3,1), ("clock",row+7,1), ("abort",row+8,2)):
            changed = bytearray(wire[:-4])
            changed[pos] ^= mask
            errors.append(_reject(name, decode, 1, tag, _seal(changed)))
        modified = bytearray(wire[:-4])
        modified[-1] ^= 1
        _check(decode(1, tag, _seal(modified)) != sample)
        result[tag] = dict(one_trial_hex=wire.hex(), single_bits_rejected=len(wire)*8,
                           rejected=errors, stalled_transfer_ok=True,
                           resealed_observation_passes_transport=True,
                           full_bytes=24+PREAMBLE[tag].size+36000*WIDTH[tag])
    return result


if __name__ == "__main__":
    print(json.dumps(test(), sort_keys=True, indent=2))
