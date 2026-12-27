# SPDX-License-Identifier: Apache-2.0
"""Unabhängige Auswertung aus allen strikten Vorgängermengen."""
from fractions import Fraction as Q

H = Q(19, 3528)
C = (1, -9, 16, -8)


def audit(parents, time, h, fixed, unordered=False):
    past, weights, force, fields = [], [], [Q(0)] * len(time), []
    for j, direct in enumerate(parents):
        assert all(i < j for i in direct)
        past.append(set(direct).union(*(past[i] for i in direct)))
        edges = []
        for i in past[j]:
            delta = time[j] - time[i]
            assert delta > 0 or (unordered and j == len(time) - 1)
            level = sum(i in past[k] for k in past[j])
            if level < len(C):
                edges.append((i, C[level], delta))
        f = 19 + h * sum(c * dt**2 for i, c, dt in edges)
        w = Q(1, 8) if j < fixed else Q(1, 8) + f/4096
        if j >= fixed:
            assert 4096 * (w - Q(1, 8)) == f
        fields.append(f)
        weights.append(w)
        for i, c, dt in edges:
            impulse = c * w * dt
            force[i] += impulse
            force[j] -= impulse
        assert sum(force) == 0
        assert h * sum(t * p for t, p in zip(time, force)) == sum(
            wt * (19 - field) for wt, field in zip(weights, fields))
    return weights, force


def chain(n, z, fixed=0, gap=Q(1)):
    return audit([[]] + [[j] for j in range(n-1)],
                 list(range(n-1)) + [n-2+gap], z, fixed, gap <= 0)


def legal(ws):
    return all(0 < w < 1 for w in ws)


def check_bulk():
    for z in (H, 100*H, Q(531, 100), Q(531, 35), Q(531, 30),
              Q(531, 27), Q(531, 26), Q(531, 25), Q(531, 22),
              Q(531, 19), Q(531, 18)):
        W = (531 - 19*z)/4096
        right = [a*W for a in (32, -16, 2, 1)]
        for fixed in (0, 4):
            for n in (8, 9, 12, 20):
                w, p = chain(n, z, fixed)
                assert w[4:] == [W]*(n-4)
                assert legal(w) == (z < Q(531, 19 if fixed else 35))
                if not fixed:
                    assert [4096*wj for wj in w[:4]] == [
                        531, 531+z, 531-35*z, 531+109*z]
                assert p[4:-4] == [0]*(n-8) and p[-4:] == right
                assert sum(p[:4]) == -19*W
                if n == 8:
                    left = p[:4]
                assert p[:4] == left
        gap = (531 - 25*z)/(2*z)
        w, p = chain(13, z, 4, gap)
        assert w[-1] == 8*z/4096 and p[4:9] == [0]*5
        assert (legal(w) and gap > 0) == (z < Q(531, 25))
        assert (gap == 1) == (z == Q(531, 27))
        print('z', z, 'freie Gewichte', 35*z < 531,
              'feste Eingänge', 19*z < 531, 'zweite Lücke / s', gap)


def check_arms():
    d = Q(144, 35)
    # N56, Zeile 1, zwei Kinder je Paar 01 und 23, eines auf 45.
    parents, time = [[]], [Q(0)]
    for a in range(6):
        for j, t in enumerate((17, 32, 48, 56)):
            parents.append([len(time)-1 if j else 0])
            time.append(Q(t))
    for a in (0, 2, 4):
        for _ in range(3):
            parents.append([4*a+4, 4*a+8])
            time.append(Q(64))
    children = [25, 26, 28, 29, 31]
    w0, p0 = audit(parents, time, H, 25)
    assert w0[25:] == [Q(493, 4096)]*9 and not any(p0[25:])
    for s in (Q(1), d, Q(8), Q(12), Q(16), Q(19), Q(20)):
        ext = parents + [children, [34], [35], [36]]
        clocks = time + [64+d+i*s for i in range(4)]
        for n in range(35, 39):
            w, p = audit(ext[:n], clocks[:n], H, 25)
            if n == 35:
                assert p[-1] == 0
        W = (531 - 19*H*s*s)/4096
        assert 4096*w[-1] == 531-H*(251*s*s + 240*d*s + 40*d*d)
        assert p[-1] == (89*s+40*d)*w[-1]
        assert p[-4] == s*(w[-3] - 18*w[-2] + 48*w[-1])
        assert all(p[i] == p[children[0]] for i in children)
        assert all(not p[i] for i in range(25, 34) if i not in children)
        assert not legal(w) or (p[-4], p[-1]) != (32*s*W, s*W)
        print('s', s, 'Gewichte zulässig', legal(w),
              'erste Abweichung', p[-4]-32*s*W, 'letzte', p[-1]-s*W)


def check_reverse():
    z = Q(531, 100)
    W = (531 - 19*z)/4096
    target = [a*W for a in (32, -16, 2, 1)]
    for r in (4, 5):
        w, impact = audit([[], [0], [1], [2], [3]], [-r, -3, -2, -1, 0], z, 4)
        assert legal(w) and impact[-1] == W
        assert w[-1] == W/(1 if r == 4 else 9)
        # Die ersten vier Spalten entfernen, nur die neue Spalte behalten.
        _, initial = audit([[], [0], [1], [2]], [-r, -3, -2, -1], z, 4)
        old = [b-a+i for b, a, i in zip([0]+target, impact, initial)]
        assert sum(old) == sum(target)
        print('r', r, 'Gewicht', w[-1], 'Vorgängerreaktionen / s', *old)


if __name__ == '__main__':
    assert __debug__
    check_bulk()
    check_arms()
    check_reverse()
    print('PASS interne Gegenprüfung | Kette, Fünferstart, reduzierte Rückrechnung')
