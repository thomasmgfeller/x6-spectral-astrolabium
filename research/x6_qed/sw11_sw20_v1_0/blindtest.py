"""SW17. Synthetic test only. Public seeds, no laboratory keys."""
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import bindung

ARMS = ("XY", "AB", "BA", "mix", "dephase", "IZ")
TRIALS = 36000
FAILURES = ("loss", "double", "invalid", "abort")


def require(check, cause):
    if not check:
        raise AssertionError(cause)


def key_for(run):
    deck = [(a, axis+sign) for a in ARMS for axis in "XYZ" for sign in "+-"]*1000
    ids = sorted(range(TRIALS), key=lambda i: sha256(f"SW17/deck/{run}/{i}".encode()).digest())
    return tuple(deck[i] for i in ids)


def pack(run, key):
    return json.dumps([run, key], separators=(",", ":")).encode("ascii")


def reveal(run, held, offered):
    if held != pack(run, offered):
        raise ValueError("assignment changed")
    return list(offered)


def fixture(run, name, key):
    wave = []
    truth = []
    limit = {"light": 1, "strong": 7}.get(name, 0)
    for i, (arm, state) in enumerate(key, 1):
        random = sha256(f"SW17/events/{run}/{i}".encode()).digest()
        perfect = ((arm == "XY" and name != "null") or (arm == "AB" and name == "tie"))
        value = state[1] if perfect or state[0] == "Z" else "+-"[random[0] & 1]
        ctrl = 0 if arm == "IZ" else random[1] & 1
        mask = 1 << (2*ctrl + int(value == "-"))
        tick = 2 + (random[2] % 4)
        # Uniform twenty-way draw by discarding the upper 16 byte values.
        if next(b for b in random[4:] if b < 240) % 20 < limit:
            value = FAILURES[random[3] % 4]
        ticks = [0]*8
        if value != "loss":
            ticks[0 if value == "invalid" else tick] = mask
        if value == "double":
            ticks[6] = mask
        wave.append((int(value == "abort"), tuple(ticks)))
        truth.append(value)
    return tuple(wave), truth


def independent(key, truth):
    # Count definite reference mistakes, without using any SW16 results.
    hits = 0
    wrong = Counter()
    for (arm, state), v in zip(key, truth):
        if arm == "XY":
            hits += int(v == state[1])
        elif v in ("+", "-") and v != state[1]:
            wrong[arm] += 1
    fewest_errors = min(wrong[a] for a in ARMS[1:])
    return hits, fewest_errors, hits > 4144 and hits + fewest_errors > 6288


def rejected(fn, *args):
    try:
        fn(*args)
    except ValueError:
        return True
    raise AssertionError("integrity gate bypassed")


def scenario(run, name):
    from statistik import score
    key = key_for(run)
    held = pack(run, key)
    wave, truth = fixture(run, name, key)
    original, table = bindung.seal(run, wave)
    rows = bindung.read(run, TRIALS, original, original, table)
    values = [r[-1] for r in rows]
    labels = reveal(run, held, key)
    require(values == truth and len(values) == TRIALS, "acquisition")
    hits, wrong, verdict = independent(key, truth)
    result = score(labels, values)
    low = result["arms"]["XY"]["bound_numerator"]
    high = max(result["arms"][a]["bound_numerator"] for a in ARMS[1:])
    require(low == max(0, hits-144) and high == min(6000, 6144-wrong), "bounds")
    require(verdict == result["pass"], "decision")
    counts = Counter(values)
    if name in ("light", "strong"):
        require(all(counts[v] > 0 for v in FAILURES), "missing failure class")
    resp = dict(run=run, key_sha256=sha256(held).hexdigest(), table_sha256=sha256(table).hexdigest(),
                counts=dict(counts), hits_XY=hits, fewest_reference_errors=wrong,
                lower_numerator=low, highest_upper_numerator=high, denominator=6000,
                direct_pass=verdict, expected_pass=name in ("ideal", "light"), score=result)
    if name == "ideal":
        # Swap two labels while keeping all six-by-six counts unchanged.
        modified = list(key)
        other = next(i for i, entry in enumerate(key) if entry != key[0])
        modified[0], modified[other] = modified[other], modified[0]
        # Last bit in a valid A tick mask, before custody. B remains honest.
        r, a, b = original
        tampered = (r, a[:-1]+bytes([a[-1]^1]), b)
        resp["rejected"] = dict(key_swap=rejected(reveal, run, held, modified),
                                one_reader=rejected(bindung.close, run, TRIALS, tampered))
    return resp


if __name__ == "__main__":
    runs = {name:scenario(i,name) for i,name in enumerate(("ideal","null","tie","light","strong"),1701)}
    print(json.dumps(dict(synthetic=True, series=runs), sort_keys=True, indent=2))
