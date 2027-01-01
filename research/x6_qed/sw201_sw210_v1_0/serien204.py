"""SW204. Combine the SW184 complete-series reader with raw dwell and G200."""
from pathlib import Path
from typing import NamedTuple
import json
import math
import sys

BASE = Path(__file__).resolve().parent.parent / 'sw181_sw190_v1_0'
sys.path.insert(0, str(BASE))
from serien184 import b, N, w, normal_w, first_register, digest, u
from richtung173 import primitive, profile


class Block(NamedTuple):
    epoch: tuple
    lane: int
    codes: bytes
    times: tuple = (-100, 200, 350, 600)
    ready: bool = True
    alarm: bool = False


def pack(epoch, codes, alarm=False):
    rows = tuple(Block(epoch, i, data, alarm=alarm) for i, data in enumerate(codes))
    return rows, rows, rows  # immutable, identical custody, two readouts


def reader(epoch, frames, stored):
    if len(frames) != 3 or frames[0] != frames[1] or frames[0] != frames[2]:
        return False
    if len(frames[0]) != 5 or len(stored) != 5:
        return False
    decode = bytes(0 if x <= 23 else 1 if 77 <= x <= 100 else 255 for x in range(256))
    for i, (row, bits) in enumerate(zip(frames[0], stored)):
        if (row.epoch != epoch or row.lane != i or not row.ready or row.alarm
                or len(row.times) != 4 or len(bits) != 80*N+60 or max_byte_invalid(bits)
                or any(abs(x-y)>10 for x,y in zip(row.times, (-100,200,350,600)))
                or row.codes.translate(decode) != bits):
            return False
    return True


def max_byte_invalid(bits):
    return bool(bits.strip(b'\x00\x01'))


def aperture(name, stored):
    p = profile(name)
    # All supports disjoint, between the clamps. At 25 ohms even a
    # full swing draws <=40 mA/V from the monitored port.
    dwell = 0.
    for _, h, d, shape in u.pulses(name):
        assert .25 < h <= .75
        r = 1-.25/h if shape == 1 else math.sqrt(1-(.25/h)**(1/3))
        dwell = max(dwell, 2*d*r)
    mean = (primitive(p,0)-primitive(p,-.13))/.13
    x = 100*(stored+(1-2*stored)*mean)
    assert abs(x%1-.5)>1e-6 and abs(dwell-.05)>1e-7
    return math.floor(x+.5), round(dwell,10), dwell>=.05


def run(row, plan):
    epoch = (row['run'], row['all5'])
    key = b.deck.key_for(plan[0])
    wave,_ = b.deck.fixture(plan[0],plan[1],key)
    lines,aborts = b.drive(wave)
    if row['all5']:
        lines = (tuple(80*i+5 for i in range(N)), *lines[1:])
    ranges = w.nominal(lines)
    stored = first_register(ranges)
    assert digest(stored) == row['P_sha256']
    # Independent plateau flags from regular crossings, without stored bits.
    codes = tuple(r.translate(bytes([255,100,0])+b'\xff'*253) for r in normal_w(ranges))
    intact = pack(epoch,codes)
    assert reader(epoch,intact,stored)
    assert not reader(epoch,intact[:-1],stored)
    for change in [dict(ready=False),dict(epoch=()),dict(lane=4),dict(alarm=True),
                   dict(times=(-100,211,350,600)),dict(codes=codes[0][1:])]:
        wrong = (intact[0][0]._replace(**change), *intact[0][1:])
        assert not reader(epoch,(wrong,)*3,stored)
    out = dict(epoch=epoch, samples=sum(map(len,codes)), ids=row['ids'],
               SW16=row['decision'], code_sha256=digest(codes), cases=[])
    for c in row.get('cases',[]):
        i = c['index']
        bit = stored[0][i]
        assert c['stored']==bit!=c['D']
        code, dwell, alarm = aperture(c['name'],bit)
        lane = bytearray(codes[0])
        lane[i] = code
        packet = pack(epoch,(bytes(lane),*codes[1:]),alarm)
        ok = reader(epoch,packet,stored)
        prior = c['results']['C']
        released = ok and prior['released_ids']==N
        out['cases'].append(dict(index=i,profile=c['name'],code=code,dwell_ps=dwell,
            dwell_veto=alarm, prior_clear=bool(prior['released_ids']), new_clear=ok,
            identical=packet==intact and prior['visible_equal'],
            wrong_bit_released=released,ids=N if released else 0,
            SW16=prior['SW16'] if released else None))
    return out


if __name__=='__main__':
    assert N==36000
    old=json.loads((BASE/'serien184.json').read_bytes())
    print(json.dumps([run(row,p) for row,p in zip(old,[b.PLAN[0],*b.PLAN],strict=True)],
                     indent=2,sort_keys=True))
