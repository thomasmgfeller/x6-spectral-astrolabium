"""Route the independent register search through both SW73 paths and SW62."""
import sys
import json
from pathlib import Path
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here))
import register83 as r


def run():
    tests = json.loads((here/'kritik84.json').read_bytes())
    rows = [(i,0,0,1000,False) for i in range(2)]
    out = []
    for s,i,d,p,q in tests['single_P_local_matches_start_ps_address_shift_ps_P_Q']:
        raw = r.make(s/1000)
        main = (r.sample(s/1000,i,d), *raw[6][1:])
        assert (r.bits(main),r.bits(raw[6])) == (p,q)
        held = r.capture(main,raw[6],(0,i))
        normal = r.capture(raw[6],raw[6])
        assert held == normal and main != held[0]
        verdict = r.attempt(raw,held,rows)
        assert verdict == r.attempt(raw,normal,rows)
        out.append([s,i,d,verdict])
    return out


if __name__ == '__main__':
    print(json.dumps(run(),indent=2))
