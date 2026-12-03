"""Read a joint dust-shell instrument packet; only the supplied observations are used.

Model assumptions for a physical reading: a single spherical, radially filled
dust body, independently calibrated comoving markers, synchronised clocks and a working
exterior scout at each station. The clock station sits somewhere on the
material side, and the exterior scout at most one local collar width farther out.
Repeated inner/station/exterior presence bits bracket the outer edge under these
premises.
They cannot certify the absence of a further disconnected exterior dust layer.
Count IDs belong to the calibrated collar detector's event stream; no spacetime
coordinates or hidden angular mask enter this reader. The order tests causal
compatibility of tagged pulses; their radial optical identity is instrument data.
"""

from decimal import Decimal, ROUND_CEILING, localcontext
from graphlib import CycleError, TopologicalSorter
from math import inf, isfinite, nextafter
from pathlib import Path
import sys

from area import PI_HI, area_interval

# Reuse the published data contracts for tagged echoes and calibrated directions.
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "collar_measurement"))
from echo_records import Record, echo_distance
import wedge_records


PACKET_FIELDS = {
    "protocol", "tracks", "records", "pairs", "count_ids", "duration",
    "tick_size", "rho", "kappa",
}
TRACK_FIELDS = {
    "station", "inner", "exterior", "before", "after", "echo", "ticks",
    "side_events", "bracket", "coverage",
}


class Unresolved(Exception):
    """A necessary experimental channel is missing, invalid or inconclusive."""


def sequence(value, length):
    return isinstance(value, (list, tuple)) and len(value) == length


def event_id(value):
    return type(value) is int and value >= 0


def scalar(value, allow_zero=False):
    if type(value) not in (int, float):
        return False
    try:
        return isfinite(value) and (value >= 0 if allow_zero else value > 0)
    except OverflowError:
        return False


def parse_order(rows):
    if not isinstance(rows, (list, tuple)):
        raise Unresolved("echo")
    order = set()
    graph = TopologicalSorter()
    for row in rows:
        if not sequence(row, 2) or not all(event_id(i) for i in row):
            raise Unresolved("echo")
        lo, hi = row
        order.add((lo, hi))
        graph.add(hi, lo)
    try:
        graph.prepare()
    except CycleError as exc:
        raise Unresolved("echo") from exc
    return order


def instrument_records(rows):
    if not isinstance(rows, (list, tuple)):
        raise Unresolved("echo")
    records = {}
    for row in rows:
        if not sequence(row, 3):
            raise Unresolved("echo")
        event, device, role = row
        if (not event_id(event) or event in records or not isinstance(device, str)
                or not device or role not in ("before", "after", "send", "reflect", "receive")):
            raise Unresolved("echo")
        records[event] = (device, role)
    return records


def consume(records, event, device, role, channel):
    if not event_id(event) or records.pop(event, None) != (device, role):
        raise Unresolved(channel)


def material(track, records, order):
    bits = track["bracket"]
    if not sequence(bits, 2):
        raise Unresolved("material")
    for sample in bits:
        if not sequence(sample, 3) or any(type(bit) is not int for bit in sample):
            raise Unresolved("material")
        if tuple(sample) != (1, 1, 0):
            raise Unresolved("material")

    side = track["side_events"]
    if not sequence(side, 2) or not all(sequence(row, 2) for row in side):
        raise Unresolved("material")
    for channel, before, after in (
        ("station", track["before"], track["after"]),
        ("inner", side[0][0], side[1][0]),
        ("exterior", side[0][1], side[1][1]),
    ):
        consume(records, before, track[channel], "before", "material")
        consume(records, after, track[channel], "after", "material")
        if (before, after) not in order:
            raise Unresolved("material")


def radar(track, records, order, tick_size):
    triple, ticks = track["echo"], track["ticks"]
    if (not sequence(triple, 3) or not sequence(ticks, 2)
            or any(type(t) is not int for t in ticks)):
        raise Unresolved("echo")
    station, mirror = track["station"], track["inner"]
    s, e, r = triple
    tagged = []
    for event, device, role, tick in (
        (s, station, "send", ticks[0]), (e, mirror, "reflect", None),
        (r, station, "receive", ticks[1]),
    ):
        consume(records, event, device, role, "echo")
        # The instrument supplies exactly one transaction per station in this trial.
        tagged.append(Record(event, device, role, station, tick))
    inner_before, inner_after = (row[0] for row in track["side_events"])
    if not all(pair in order for pair in (
        (track["before"], s), (r, track["after"]),
        (inner_before, e), (e, inner_after),
    )):
        raise Unresolved("echo")
    try:
        half = echo_distance(order, tagged, station, station, mirror, tick_size)
    except OverflowError as exc:
        raise Unresolved("echo") from exc
    if half is None or not isfinite(half):
        raise Unresolved("echo")
    return ticks[1] - ticks[0], half


def outer_area_bound(high, half, duration, kappa):
    """Round the additional localisation allowance outwards.

    Expand 4*pi*(sqrt(high/(4*pi))+gap)^2 to avoid dividing or subtracting
    uncertain quantities. The surface-to-station radius gap is bounded by
    the drift-corrected thickness on the flat FLRW slice.
    """
    with localcontext() as ctx:
        ctx.prec = 46
        ctx.rounding = ROUND_CEILING
        high, half, duration, kappa = map(Decimal.from_float,
                                         map(float, (high, half, duration, kappa)))
        gap = half * (kappa * duration).exp().next_plus()
        perimeter_term = (PI_HI * high).sqrt().next_plus()
        maximum = high + 4 * gap * perimeter_term + 4 * PI_HI * gap * gap
        return nextafter(float(maximum), inf)


def measure(packet):
    if not isinstance(packet, dict) or set(packet) != PACKET_FIELDS:
        raise Unresolved("undetermined")
    tracks = packet["tracks"]
    if not sequence(tracks, len(wedge_records.ANGLES)):
        raise Unresolved("undetermined")
    if not all(isinstance(t, dict) and set(t) == TRACK_FIELDS for t in tracks):
        raise Unresolved("undetermined")
    equipment = [t[key] for t in tracks for key in ("station", "inner", "exterior")]
    if (not all(isinstance(device, str) and device for device in equipment)
            or len(set(equipment)) != len(equipment)):
        raise Unresolved("material")
    reports = {t["station"]: t["coverage"] for t in tracks}
    if reports.keys() != wedge_records.ANGLES.keys():
        raise Unresolved("undetermined")
    try:
        coverage = wedge_records.read(reports, packet["protocol"])
    except (TypeError, ValueError) as exc:
        raise Unresolved("undetermined") from exc
    if coverage != "full within class":
        raise Unresolved(coverage)

    if not scalar(packet["tick_size"]) or not scalar(packet["duration"]):
        raise Unresolved("echo")
    if not scalar(packet["rho"]) or not scalar(packet["kappa"], allow_zero=True):
        raise Unresolved("count")
    order = parse_order(packet["pairs"])
    records = instrument_records(packet["records"])
    device_events = set(records)
    durations = set()
    for track in tracks:
        material(track, records, order)
        ticks, half = radar(track, records, order, packet["tick_size"])
        durations.add(ticks)
    if records or len(durations) != 1 or half > packet["duration"] / 2:
        raise Unresolved("echo")
    counts = packet["count_ids"]
    if not isinstance(counts, (list, tuple)) or not all(event_id(i) for i in counts):
        raise Unresolved("count")
    selected = set(counts)
    if len(selected) != len(counts) or selected & device_events:
        raise Unresolved("count")
    try:
        lower, upper = area_interval(len(selected), packet["rho"], packet["duration"],
                                     half, packet["kappa"])
        # The counting collar stops at the clock station. At the final cut the
        # station is inside the outer material edge; its exterior scout bounds
        # the unmeasured possible radial offset by one drift-corrected width.
        # On the flat FLRW dust slice the increment of areal radius is the
        # proper radial distance. The lower area endpoint remains valid.
        upper = outer_area_bound(upper, half, packet["duration"], packet["kappa"])
    except (ValueError, ArithmeticError) as exc:
        raise Unresolved("count") from exc
    if not isfinite(lower) or not isfinite(upper) or not 0 <= lower <= upper:
        raise Unresolved("count")
    return {"status": "area", "area": [lower, upper]}


def read(packet):
    """A numeric interval is released only when all observation gates pass."""
    try:
        return measure(packet)
    except Unresolved as missing:
        return {"status": str(missing)}


if __name__ == "__main__":
    import argparse
    import gzip
    import json

    parser = argparse.ArgumentParser(description="Read one observation packet without its generator or geometry.")
    parser.add_argument("packet", type=Path)
    source = parser.parse_args().packet
    raw = source.read_bytes()
    if source.suffix == ".gz":
        raw = gzip.decompress(raw)
    print(json.dumps(read(json.loads(raw)), allow_nan=False))
