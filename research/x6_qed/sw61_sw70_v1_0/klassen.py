"""SW63. Two bits per valid sample, earliest in bits 7:6. Python 3.11+."""
import itertools
import json
import re


ENC = bytes((v > 1) + (v > 35) + (v >= 40) for v in range(256))
DEC = tuple(bytes((v >> shift) & 3 for v in range(256)) for shift in (6, 4, 2, 0))
INVALID = re.compile(rb'[\x40-\xff]')
HIGH = re.compile(rb'\x03+')


def classes(buf):
    if type(buf) is not bytes or INVALID.search(buf):
        raise ValueError('A storage')
    return buf.translate(ENC)


def pack(buf):
    seq = classes(buf)
    seq += bytes(-len(seq) % 4)
    # Byte-wide lanes prevent carries between symbols and between words.
    word = 0
    for j in range(4):
        word = (word << 2) | int.from_bytes(seq[j::4], 'big')
    return word.to_bytes(len(seq) // 4, 'big')


def decode(wire, n):
    if type(n) is not int or n < 0 or type(wire) is not bytes or len(wire) != (n+3)//4:
        raise ValueError('A wire length')
    seq = bytearray(4 * len(wire))
    for j, table in enumerate(DEC):
        seq[j::4] = wire.translate(table)
    if any(seq[n:]):
        raise ValueError('A padding')
    del seq[n:]
    return seq


def check(buf, wire):
    """Require the caller to check the planned sample count and raw custody."""
    expect = classes(buf)
    seq = decode(wire, len(expect))
    if seq != expect:
        raise ValueError('A wire contents')
    if any(seq[:40]) or any(seq[-40:]):
        raise ValueError('A quiet')
    out = []
    limit = -1
    for m in HIGH.finditer(seq):
        i, j = m.span()
        if not 4 <= j-i <= 7:
            raise ValueError('A length')
        if i > limit:
            limit = i+18
        else:
            if min(seq[end:i]) < 2:
                raise ValueError('A recovery')
            if j-1 > limit:
                limit += 19
        out.append((i-40, j-i))
        end = j
    return out


def direct(buf):
    """Raw reference using groupby rather than the wire decoder."""
    if any(v > 1 for v in buf[:40]+buf[-40:]):
        raise ValueError('A quiet')
    out, i, limit = [], 0, -1
    for high, chunk in itertools.groupby(buf, key=lambda c: c >= 40):
        data = list(chunk)
        if high:
            if not 4 <= len(data) <= 7:
                raise ValueError('A length')
            if i <= limit and any(c <= 35 for c in low):
                raise ValueError('A recovery')
            if i > limit:
                limit = i+18
            elif i+len(data)-1 > limit:
                limit += 19
            out.append((i-40, len(data)))
        else:
            low = data
        i += len(data)
    return out


def outcome(f, *args):
    try:
        return f(*args)
    except ValueError as ex:
        return str(ex)


def main():
    if not __debug__:
        raise RuntimeError('run without -O')
    assert classes(bytes(range(64))) == bytes([0]*2+[1]*34+[2]*4+[3]*24)
    for bad in range(64,256):
        assert outcome(pack,bytes([bad])) == 'A storage'
    for b in range(256):
        key = [(b >> s) & 3 for s in (6,4,2,0)]
        original = bytes((1,2,36,63)[v] for v in key)
        assert pack(original) == bytes([b]) and decode(bytes([b]),4) == bytes(key)
    counts = {}
    for k, gap, val, m in itertools.product(range(3,9), range(1,23),
                                           (0,1,2,35,36,39,40,63), range(3,9)):
        v = bytes(40)+bytes([40])*k+bytes([val])*gap+bytes([63])*m
        v += bytes([36])*3+bytes([45])*5+bytes([35])*2+bytes([45])*4+bytes(40)
        result = outcome(check,v,pack(v))
        assert result == outcome(direct,v)
        reason = result if isinstance(result,str) else 'accepted'
        counts[reason] = counts.get(reason,0)+1
    flips = pad = 0
    for length in range(280,284):
        v = bytes(60)+bytes([40])*5+bytes(length-65)
        w = pack(v)
        assert check(v,w) == [(20,5)]
        for i in range(8*len(w)):
            diff = bytearray(w)
            diff[i//8] ^= 128 >> (i%8)
            if i >= 2*len(v):
                err = 'A padding'
                pad += 1
            else:
                err = 'A wire contents'
            assert outcome(check,v,bytes(diff)) == err
            flips += 1
        for malformed in (w[:-1],w+b'\x00',bytearray(w),None):
            assert outcome(check,v,malformed) == 'A wire length'
    for pos in (0,39,240,279):
        v = bytes(pos)+bytes([2])+bytes(279-pos)
        assert outcome(check,v,pack(v)) == 'A quiet'
    # Same wire, distinct original and distinct diagnostic at threshold 41.
    a = bytes(60)+bytes([40])*5+bytes(215)
    b = bytes(60)+bytes([41])*5+bytes(215)
    assert pack(a)==pack(b) and a!=b and check(a,pack(b))==direct(a)
    assert not any(x>=41 for x in a) and any(x>=41 for x in b)
    n = 5*(160*36000+120)
    return dict(codes=64,invalid_bytes=192,wire_words=256,sequences=counts,
                rejected_bit_flips=flips,including_padding=pad,quiet_failures=4,
                same_wire_distinct_raw=[40,41],raw_bytes=n*6//8,local_bytes=n//4,
                local_Gbit_s=20,raw_Gbit_s=60)


if __name__=='__main__':
    print(json.dumps(main(),indent=2,sort_keys=True))
