"""Read a tagged radar echo on a finite causal order in an ideal instrument control."""
from dataclasses import dataclass
from fractions import Fraction


@dataclass(frozen=True)
class Record:
    event: str
    device: str
    role: str
    pulse: str
    tick: int | None = None


def echo_distance(order, records, pulse, station, mirror, proper_time_per_tick):
    """Exact clocks and instantaneous reflection; None means unresolved."""
    tagged = [r for r in records if r.pulse == pulse]
    if len(tagged) != 3 or {r.role for r in tagged} != {"send", "reflect", "receive"}:
        return None
    by_role = {r.role: r for r in tagged}
    send, reflect, receive = (by_role[name] for name in ("send", "reflect", "receive"))
    if (station == mirror or send.device != station or receive.device != station
            or reflect.device != mirror or proper_time_per_tick <= 0):
        return None
    if ((send.event, reflect.event) not in order or (reflect.event, receive.event) not in order
            or type(send.tick) is not int or type(receive.tick) is not int or receive.tick <= send.tick):
        return None
    return (receive.tick - send.tick) * proper_time_per_tick / 2


def causal_order(positions):
    """Generator only: 3+1 Minkowski causal relation, including prescribed null legs."""
    order = set()
    for i, (t, *x) in positions.items():
        for j, (u, *y) in positions.items():
            if u > t and (u-t)**2 >= sum((a-b)**2 for a,b in zip(x, y, strict=True)):
                order.add((i, j))
    return order


def longest_chain_to_receiver(order):
    # Evaluate in the generator's topological order only as a diagnostic.
    sites = ["s", "a", "b", "e", "f", "r"]
    height = {"s": 1}
    for j in sites[1:]:
        candidates = [h for i, h in height.items() if (i, j) in order]
        if candidates:
            height[j] = max(candidates) + 1
    return height["r"]


def main():
    if not __debug__:
        raise SystemExit("Run Python without -O.")
    # A stationary sender at x=0, mirror at x=16. The coordinate unit is one tick.
    coarse = {"s": (0,0,0,0), "e": (16,16,0,0), "r": (32,0,0,0)}
    fine = {**coarse, "a": (8,0,0,0), "b": (16,0,0,0), "f": (24,0,0,0)}
    records = (Record("s","station","send","p",100), Record("e","mirror","reflect","p"),
               Record("r","station","receive","p",132))
    tick = Fraction(1,1024)
    orders = [causal_order(points) for points in (coarse, fine)]
    def read(order, reports):
        return echo_distance(order, reports, "p", "station", "mirror", tick)
    assert all(read(order, records) == Fraction(1,64) for order in orders)
    assert [longest_chain_to_receiver(order) for order in orders] == [3,5]
    assert read(orders[1], ()) is None and read(orders[1], (records[0],records[2])) is None
    assert read(orders[1], (*records, Record("b","mirror","reflect","p"))) is None
    assert read(orders[1], (*records[:1], Record("b","other","reflect","p"), records[2])) is None
    assert read(orders[1] - {("e","r")}, records) is None
    renamed = {name: str(19-k) for k, name in enumerate(fine)}
    relabelled = {(renamed[i], renamed[j]) for i,j in orders[1]}
    reports = [Record(renamed[r.event],r.device,r.role,r.pulse,r.tick) for r in reversed(records)]
    assert read(relabelled, reports) == Fraction(1,64)
    print("Echo distance 1/64 in both controls; longest chains contain 3 and 5 events.")
    print("Missing, ambiguous, wrong-device or causally unsupported echo: unresolved.")


if __name__ == "__main__":
    main()
