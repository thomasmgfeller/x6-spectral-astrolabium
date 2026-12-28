"""N389–398. Finite deterministic checks. Node indices belong to the observer."""
from itertools import combinations, product, permutations
from math import factorial
from collections import deque


def graph(k, edges):
    ports = [set() for _ in range(k)]
    for a, b in edges:
        ports[a].add(b)
        ports[b].add(a)
    return ports


def side(g, src, blocked):
    seen = {src}
    todo = [src]
    while todo:
        a = todo.pop()
        for b in g[a]:
            if b not in seen and b != blocked:
                seen.add(b)
                todo.append(b)
    return seen


def trees(k):
    for edges in combinations(combinations(range(k), 2), k - 1):
        g = graph(k, edges)
        if len(side(g, 0, -1)) == k:
            yield g


def path(k):
    return graph(k, [(i-1, i) for i in range(1, k)])


def star(k):
    return graph(k, [(0, i) for i in range(1, k)])


def send(a, b, g, marks, inbox):
    # The send event is enabled only by local receipts.
    if any((v, a) not in inbox for v in g[a] if v != b):
        return None
    values = [marks[a]]
    for v in g[a]:
        if v != b:
            values.extend(inbox[v, a])
    return tuple(sorted(values))


def answer(a, g, marks, inbox):
    values = [marks[a]]
    for v in g[a]:
        if (v, a) not in inbox:
            return 'pending'
        values.extend(inbox[v, a])
    values.sort()
    if any(x == y for x, y in zip(values, values[1:])):
        return 'reject'
    j = values.index(marks[a])
    return tuple(values[t] for t in (j-1, j+1) if 0 <= t < len(values))


def direct(marks):
    # N369 control: pair comparisons, never a routed packet.
    if len(set(marks)) < len(marks):
        return ['reject'] * len(marks)
    out = []
    for x in marks:
        lo = max((v for v in marks if v < x), default=None)
        hi = min((v for v in marks if v > x), default=None)
        out.append(tuple(y for y in (lo, hi) if y is not None))
    return out


def diameter(g):
    longest = 0
    for start in range(len(g)):
        q = deque([(start, 0)])
        seen = {start}
        while q:
            v, dist = q.popleft()
            longest = max(longest, dist)
            for w in g[v] - seen:
                q.append((w, dist + 1))
                seen.add(w)
        assert len(seen) == len(g)
    return longest


def run(g, marks, verbose=False, tree=True):
    k = len(g)
    left = {(a, b) for a in range(k) for b in g[a]}
    inbox = {}
    rounds = 0
    while left:
        wave = {}
        for a, b in sorted(left):
            msg = send(a, b, g, marks, inbox)
            if msg is not None:
                wave[a, b] = msg
        if not wave:
            break
        rounds += 1
        if verbose:
            print("round", rounds, wave)
        inbox.update(wave)
        left.difference_update(wave)
    out = [answer(a, g, marks, inbox) for a in range(k)]
    if tree:
        assert not left
        assert out == direct(marks)
        assert len(inbox) == 2 * (k-1)
        assert rounds == diameter(g)
        for (a, b), msg in inbox.items():
            assert msg == tuple(sorted(marks[i] for i in side(g, a, b)))
        for a in range(k):
            assert sum(len(inbox[b, a]) for b in g[a]) == k-1
            assert sum(len(inbox[a, b]) for b in g[a]) == (len(g[a])-1)*k + 1
    return inbox, rounds, out


def schedules(g):
    # Enumerate all legal serial atomic transmissions for one injective input.
    marks = tuple(range(len(g)))
    expected = direct(marks)
    arcs = sorted((a, b) for a in marks for b in g[a])
    oracle = {(a, b): tuple(sorted(side(g, a, b))) for a, b in arcs}
    inbox = {}

    def visit():
        if len(inbox) == len(arcs):
            assert [answer(a, g, marks, inbox) for a in marks] == expected
            return 1
        count = 0
        for a, b in arcs:
            if (a, b) in inbox:
                continue
            msg = send(a, b, g, marks, inbox)
            if msg is not None:
                assert msg == oracle[a, b]
                inbox[a, b] = msg
                count += visit()
                del inbox[a, b]
        assert count
        return count

    return visit()


def zigzag(k):
    m = k//2
    order = [m-1, k-1]
    for i in range(m-1):
        order.extend((i, k-2-i))
    return order


def hops(order):
    return sum(abs(a-b) for a, b in zip(order, order[1:]))


def main():
    sample = path(4)
    for x in [(3, 1, 2, 0), (9, 2, 2, 1)]:
        print("input", x)
        print("output", run(sample, x, True)[2])
    # Replacing a multiset by a set hides a duplicate at one end.
    inbox, _, _ = run(sample, (9, 2, 2, 1))
    inbox[1, 0] = tuple(sorted(set(inbox[1, 0])))
    assert answer(0, sample, (9, 2, 2, 1), inbox) == (2,)
    print("set mutant at 0", answer(0, sample, (9, 2, 2, 1), inbox))
    print("K trees assignments accepted serial_orders")
    for k in range(2, 7):
        n = words = accepted = orders = 0
        for g in trees(k):
            n += 1
            cases = product(range(k), repeat=k) if k <= 4 else [tuple(range(k))]
            for x in cases:
                words += 1
                _, _, out = run(g, x)
                accepted += out[0] != 'reject'
            if k <= 5:
                orders += schedules(g)
        assert n == k**(k-2)
        assert accepted == n * (factorial(k) if k <= 4 else 1)
        print(k, n, words, accepted, orders if k <= 5 else '-')
    for edges in [[(0, 1), (1, 2), (2, 0)], [(0, 1), (2, 3)]]:
        x = (1, 3, 2, 4)[:max(max(e) for e in edges)+1]
        result = run(graph(len(x), edges), x, tree=False)
        if len(x) == 3:
            assert result == ({}, 0, ['pending']*3)
        else:
            assert result[2] == [(3,), (1,), (4,), (2,)] and result[2] != direct(x)
        print("violated premise", edges, result, "target", direct(x))
    for k in (2, 4, 6, 8, 128):
        length = hops(zigzag(k))
        assert length == k*k//2-1
        if k <= 8:
            assert length == max(map(hops, permutations(range(k))))
        order = zigzag(k)
        cuts = [sum((x < i) != (y < i) for x, y in zip(order, order[1:]))
                for i in range(1, k)]
        assert cuts == [min(2*i, 2*(k-i), k-1) for i in range(1, k)]
        print("path K, output hops, central load", k, length, cuts[k//2-1])
    print("K topology packets words max_packet max_sent_words rounds")
    for k in (4, 8, 16, 32, 64, 128):
        labels = tuple(zigzag(k).index(v) for v in range(k))
        for name, g in [('path', path(k)), ('star', star(k)),
                        ('binary', graph(k, [((i-1)//2, i) for i in range(1, k)]))]:
            inbox, rounds, _ = run(g, labels)
            print(k, name, len(inbox), sum(map(len, inbox.values())),
                  max(map(len, inbox.values())),
                  max(sum(len(inbox[a, b]) for b in g[a]) for a in range(k)), rounds)


if __name__ == '__main__':
    main()
