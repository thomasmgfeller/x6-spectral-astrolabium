"""SW13. Model of an external custodian. Original bytes, not self-reported hashes."""
from pathlib import Path
import sys
import json
sys.path.insert(0,str(Path(__file__).resolve().parent))
import spur_a
import spur_b


def capture(run, wave):
    if type(wave) is not tuple:
        raise ValueError("immutable input required")
    registry = spur_a.register(run,len(wave))
    return registry, spur_a.capture(run,wave), spur_b.capture(run,wave)


def valid(exports):
    if (type(exports) is not tuple or len(exports)!=3 or
            any(type(v) is not bytes for v in exports)):
        raise ValueError("three immutable streams required")


def close(run,n,exports):
    """No labels, keys, axes or arm names enter this stage."""
    valid(exports)
    registry,a,b = exports
    if registry != spur_a.register(run,n):
        raise ValueError("registry")
    left = spur_a.decode(run,n,a)
    right = spur_b.decode(run,n,b)
    if left != right or len(left)!=n:
        raise ValueError("raw streams disagree")
    for j,(i,start,abort,ticks,status) in enumerate(left):
        if (i,start)!=(j+1,j*8):
            raise ValueError("timeline")
    return json.dumps(["SW11/v1",run,n,left],separators=(",",":")).encode("ascii")


def audit(run,n,original,exports,table):
    valid(original)
    valid(exports)
    if original!=exports:
        raise ValueError("external custody conflict")
    result = close(run,n,original)
    if type(table) is not bytes or table != result:
        raise ValueError("derived record changed")
    return result


def seal(run,wave):
    n = len(wave)
    original = capture(run,wave)
    table = close(run,n,original)
    return original,table


def read(run,n,original,exports,table):
    return json.loads(audit(run,n,original,exports,table))[3]


def local_tests():
    # All singles, all pairs of distinct occupied bits, zero and full masks,
    # with and without abort. An independent set oracle fixes the priority.
    from itertools import combinations
    patterns = [()] + [(i,) for i in range(32)] + list(combinations(range(32),2)) + [tuple(range(32))]
    wave,expected=[],[]
    for abort in (0,1):
        for hits in patterns:
            ticks = tuple(sum(1<<(k%4) for k in hits if k//4==t) for t in range(8))
            wave.append((abort,ticks))
            status = ("abort" if abort else "loss" if not hits else "double" if len(hits)>1
                      else "invalid" if not 8<=hits[0]<24 else "+-"[hits[0]%2])
            expected.append(status)
    original,table = seal(73,tuple(wave))
    rows = read(73,len(wave),original,original,table)
    if [(r[2],tuple(r[3]),r[4]) for r in rows]!=[(a,t,s) for (a,t),s in zip(wave,expected)]:
        raise ValueError("oracle")
    return {s:expected.count(s) for s in sorted(set(expected))}


if __name__=="__main__":
    print(json.dumps(local_tests(),sort_keys=True))
