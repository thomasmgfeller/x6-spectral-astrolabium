"""SW14. Independent structural challenges to the sealed acquisition model."""
from hashlib import sha256
import json
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from bindung import capture, close, audit

RUN = 914


def require(check, name):
    if not check:
        raise AssertionError(name)


def blocked(name, fn, *args):
    try:
        fn(*args)
    except ValueError:
        return
    raise AssertionError("accepted in M: " + name)


def trial(*bits, stop=0):
    """Each index is 4*tick+port."""
    word = sum(1 << b for b in bits)
    return stop, tuple((word >> (4*k)) & 15 for k in range(8))


def verify_labels(table, expected):
    version, run, n, rows = json.loads(table)
    require((version, run, n) == ("SW11/v1", RUN, len(expected)), "metadata")
    require([row[-1] for row in rows] == expected, "sequence")


def changed(data, bit):
    i, j = divmod(bit, 8)
    return data[:i] + bytes([data[i] ^ (1 << j)]) + data[i+1:]


def replace(trace, pos, data):
    return trace[:pos] + (data,) + trace[pos+1:]


def test():
    results = {}
    wave = (trial(8), trial(23), trial(), trial(14, 15), trial(24),
            trial(0, 28, stop=1), trial(10))
    n = len(wave)
    orig = capture(RUN, wave)
    table = close(RUN, n, orig)
    verify_labels(table, ["+", "-", "loss", "double", "invalid", "abort", "+"])
    audit(RUN, n, orig, orig, table)
    results["pre_single_bit_rejected"] = {}
    results["post_single_bit_rejected"] = {}
    for pos, tag in enumerate(("register", "A", "B")):
        for bit in range(8*len(orig[pos])):
            exports = replace(orig, pos, changed(orig[pos], bit))
            blocked(tag, close, RUN, n, exports)
            blocked(tag, audit, RUN, n, orig, exports, table)
        results["pre_single_bit_rejected"][tag] = 8*len(orig[pos])
        results["post_single_bit_rejected"][tag] = 8*len(orig[pos])
    for bit in range(8*len(table)):
        blocked("table", audit, RUN, n, orig, orig, changed(table, bit))
    results["post_single_bit_rejected"]["table"] = 8*len(table)
    r, a, b = orig
    first, second, tail = a[16:33], a[33:50], a[50:]
    defects = {"missing_A": (r, b"", b), "missing_B": (r, a, b""),
               "missing_register": (b"", a, b),
               "delete_A": (r, a[:16]+second+tail, b),
               "dup_A": (r, a[:16]+first+first+tail, b),
               "extra_A": (r, a+second, b),
               "swap_A": (r, a[:16]+second+first+tail, b),
               "wrong_ID_A": (r, a[:16]+second[:4]+first[4:]+a[33:], b),
               "time_A": (r, a[:20]+second[4:8]+a[24:], b),
               "wrong_run": capture(RUN+1, wave),
               "wrong_config_A": (r, b"?" + a[1:], b),
               "swap_register": (r[:16]+r[24:32]+r[16:24]+r[32:], a, b)}
    changes = {"false_loss": trial(), "target": trial(9), "control": trial(10),
               "same_window": trial(12), "outside": trial(4),
               "false_abort": trial(8, stop=1), "false_double": trial(8, 11)}
    for name, event in changes.items():
        fake = capture(RUN, (event,) + wave[1:])
        defects[name+"_A"] = (r, fake[1], b)
        defects[name+"_B"] = (r, a, fake[2])
    swapped = capture(RUN, (wave[1], wave[0]) + wave[2:])
    defects["assignment_A"] = (r, swapped[1], b)
    defects["assignment_B"] = (r, a, swapped[2])
    for name, exports in defects.items():
        blocked(name, close, RUN, n, exports)
        blocked(name, audit, RUN, n, orig, exports, table)
    results["rejected_pre_and_post"] = sorted(defects)
    # Hidden second outcome becomes loss. Valid alternate input, both paths replaced.
    alt = capture(RUN, (wave[0], trial()) + wave[2:])
    replacement = close(RUN, n, alt)
    verify_labels(replacement, ["+", "loss", "loss", "double", "invalid", "abort", "+"])
    require(replacement != table, "different observable tables")
    # Outside M, the custodians see identical bytes for actual loss and substitution.
    audit(RUN, n, alt, alt, replacement)
    # Inside M, recomputed checksums cannot replace independently held originals.
    blocked("coordinated_post", audit, RUN, n, orig, alt, replacement)
    results["joint"] = dict(post="BLOCKED", common_input="INDISTINGUISHABLE",
                             pre_both="INDISTINGUISHABLE",
                             original_sha256=[sha256(d).hexdigest() for d in (*orig, table)],
                             replacement_sha256=[sha256(d).hexdigest() for d in (*alt, replacement)])
    return results


if __name__ == "__main__":
    print(json.dumps(test(), sort_keys=True, indent=2))
