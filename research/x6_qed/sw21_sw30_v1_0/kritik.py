"""SW24. Independent decimal RC and dead-time counterexamples. Units ns, V, pJ."""
from decimal import Decimal as D, localcontext
import json


def circuit(tap):
    g = D("0.0401" if tap else "0.04")
    return D("0.02") / g, D("0.006" if tap else "0.004") / g


def pair(t, gap, trip="0.250", tap=True):
    """Two equal pulses, gap from end of first to onset of second."""
    high, tau = circuit(tap)
    t, gap, trip = D(t), D(gap), D(trip)
    first = t - tau * (1 - trip / high).ln()
    peak = high * (1 - (-3 / tau).exp())
    assert peak > trip
    if gap <= 0:
        return [first]
    low = peak * (-gap / tau).exp()
    if low >= trip:
        return [first]
    recovery = tau * ((high - low) / (high - trip)).ln()
    assert 0 < recovery < 3
    return [first, t + 3 + gap + recovery]


def marks(edges, holdoff, err="0"):
    # Closed two-pulse decision, no iterated simulation or external decoder.
    if not edges:
        return []
    assert 1 <= len(edges) <= 2
    count = 1 + int(edges[-1] - edges[0] >= holdoff)
    return [int(e + D(err) + D("0.5")) for e in edges[:count]]


def audit(t, gap):
    rows = {}
    for trip in ("0.225", "0.250", "0.275"):
        edges = pair(t, gap, trip)
        rows[trip] = dict(crossings_ns=[format(x, ".9f") for x in edges],
                          H=marks(edges, 8), W=marks(edges, 9))
    return rows


def load(tap):
    high, tau = circuit(tap)
    f = 3 - tau * (1 - (-3 / tau).exp())
    source = 20 * (3 - high * f)
    witness = high ** 2 * f / 10 if tap else D(0)
    return {k:format(x, ".9f") for k,x in
            dict(plateau_V=high,tau_ns=tau,source_pJ=source,
                 witness_resistor_pJ=witness,
                 fall_to_250mV_ns=tau*(high*(1-(-3/tau).exp())/D("0.25")).ln()).items()}


def check():
    probes = {k:audit(t, gap) for k,t,gap in (
        ("start", "4.5", "0.25"), ("adjacent", "27", "3"),
        ("asymmetric", "27", "5.5"), ("clear", "27", "9"),
        ("overlap", "27", "-1"), ("coupling", "27", "0.09"))}
    for name, size, h, w in [
            ("start", 2, [5], [5]), ("adjacent", 2, [27], [27]),
            ("asymmetric", 2, [27,36], [27]), ("clear", 2, [27,39], [27,39]),
            ("overlap", 1, [27], [27])]:
        for v in probes[name].values():
            assert len(v["crossings_ns"]) == size and v["H"] == h and v["W"] == w
    for trip in probes["start"]:
        a,b = pair("4.5","0.25",trip)
        assert 2 < a < b < 8
        a,b = pair("27","3",trip)
        assert 22 < a < 28 and 32 < b < 38
        assert marks([a,b],8,"0.5") == [28] and marks([a,b],9,"-0.5") == [27]
    assert len(pair("27","0.09",tap=False)) == 2
    assert len(pair("27","0.09")) == 1
    assert len(pair("27","0.09",trip="0.275")) == 2
    early = pair("1.7","-1")[:1]  # first crossing of a single isolated pulse
    assert early[0] < 2 and marks(early,8) == marks(early,9) == [2]
    onset = [pair("27","3")[0]]
    assert marks(onset,8,"10") == marks(onset,9,"10") == [37]
    # A common active-output failure that leaves valid, live record headers.
    healthy = [marks(onset, holdoff) for holdoff in (8, 9)]
    blank = [marks([], holdoff) for holdoff in (8, 9)]
    suppressed = [r[:0] for r in healthy]
    assert healthy != blank == suppressed
    hidden = probes["asymmetric"]["0.250"]
    assert hidden["H"][:-1] == hidden["W"] == healthy[0]
    return dict(probes=probes, no_tap=load(False), with_tap=load(True),
                early_start_ns=format(early[0],".9f"), early_mark=2,
                allowed_opposite_offsets_ns=[28,27],
                outside_P_common_offset_10ns=[37,37],
                outside_P_channel_suppression=dict(healthy=healthy, silent=suppressed, empty=blank))


if __name__ == "__main__":
    with localcontext() as ctx:
        ctx.prec = 48
        print(json.dumps(check(), sort_keys=True, indent=2))
