# SPDX-License-Identifier: Apache-2.0
"""Release the clocks from rest. Outward-rounded short-time enclosures."""
from pathlib import Path
import sys, json
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here))
from kern import A, C, L, D, I, Q, iv, Order

roots = json.loads((here/'gegenprobe.json').read_text())['roots']
H = Q(1, 1000000)
radius = 12500 * H**2
band = I(-iv(radius).b, iv(radius).b)

class Trial(Order):
    def add(self, name, t, *args, **kw):
        return super().add(name, Q(5, 2) if name == 'r' else t, *args, **kw)

    def __init__(self, j):
        super().__init__()
        self.stem(6)
        self.stem(6)
        if j:
            def val(k):
                a, b = map(Q, roots[f'2,{j},0'][k])
                return I(iv(a).a, iv(b).b)
            a, b = [pin[1:] for pin in self.pins]
            x = self.add('X', val('x'), [a[0], b[0]])
            self.add('Y', val('y'), [x] + a[1:j-1] + b[1:])
            assert all(u.zero() and u.mag() < D // 10**10 for u in self.R[-2:])
        self.check()
        self.cols = []
        for anc in self.past:
            self.cols.append([(i, C[k]) for i in sorted(anc)
                              if (k := sum(i in self.past[q] for q in anc)) < 4])
        self.fix = {i + j for i in (0, 99) for j in range(4)}

    def field(self, t, direction=None):
        # Reconstruct loads (or their directional derivatives) directly.
        out = [iv(0)] * len(t)
        for j, terms in enumerate(self.cols):
            if direction is not None and direction[j].mag() == 0 and all(
                    direction[i].mag() == 0 for i, _ in terms):
                continue
            m, dm = iv(A), iv(0)
            edges = []
            for i, c in terms:
                d = t[j] - t[i]
                assert d.a > 0
                g = 0 if direction is None else direction[j] - direction[i]
                m += c * d**2
                dm += 2 * c * d * g
                edges.append((i, c, d, g))
            if j in self.fix:
                m, dm = iv(L/8), iv(0)
            assert m.inside(0, L)
            for i, c, d, g in edges:
                f = c * (m*d if direction is None else dm*d + m*g)
                out[i] += f
                out[j] -= f
        assert sum(out).zero()
        return out

def enclosure(u):
    scale = D // 10**6
    return [u.a // scale, -((-u.b) // scale)]


def decomposition(net, old, j):
    # Only the X and Y columns contribute to the change at old sites.
    # The protected targets have no direct terms in either new column.
    active = sorted(set(i for col in net.cols[198:] for i, _ in col if i < 198))
    assert len(active) == (j+2)*6 and set(active).isdisjoint(net.targets)
    pieces = {}
    terms = {i: [] for i in net.targets}
    for k in active:
        v = [iv(0)] * len(net.t)
        v[k] = net.R[k] - old.R[k]
        response = net.field(net.t, v)
        row = {}
        for i in net.targets:
            u = response[i]
            # For a structural zero, i and k share no column.
            common = any({i,k} <= ({n} | {a for a,_ in col})
                         for n,col in enumerate(net.cols) if n >= max(i,k))
            if not common:
                assert u.zero()
                continue
            assert u.a > 0 if net.names[i] in ('e','g') else u.b < 0
            row[i] = enclosure(u)
            terms[i].append(k)
        pieces[k] = row
    lengths = [len(terms[i]) for i in net.targets if terms[i]]
    assert lengths == [2,4,4,2,4,4]*(j+2)
    return pieces

def run():
    data = {}
    for j in (0, 3, 4):
        net = Trial(j)
        R = net.field(net.t)
        assert all((a-b).zero() for a,b in zip(R, net.R, strict=True))
        B = [t + band for t in net.t]
        F = net.field(B)
        assert max(f.mag() for f in F) < 25000 * D
        J = net.field(net.t, R)
        Jbox = net.field(B, F)
        if j == 0:
            ref, old = Jbox, net
        else:
            assert all(u.b < 0 for u in Jbox[198:])
        assert all(not Jbox[i].zero() for i in net.targets)
        assert Jbox[60].b < 0 if j else Jbox[60].a > 0
        assert Jbox[5].b < 0 and F[98].b < -5600 * D
        assert max(f.mag() for f in F) < 22325 * D
        targets = net.targets
        diff = {i:Jbox[i]-ref[i] for i in targets}
        assert sum(not u.zero() for u in diff.values()) == (6*(j+2) if j else 0)
        data[j] = {
            'contact_terms': decomposition(net, old, j) if j else {},
            'interval_divisor': 10**6,
            'peak_upper': (max(f.mag() for f in F)+D-1)//D,
            'targets_moving': [i for i in targets if not Jbox[i].zero()],
            'target_contrast': [i for i in targets if not diff[i].zero()],
            'J_R_at_rest': [z.dec(4) for z in J],
            'R_at_rest': [z.dec(5) for z in R],
            'acceleration': [enclosure(f) for f in F],
            'load_change_scaled': [enclosure(z) for z in Jbox],
        }
    return data

if __name__ == '__main__':
    print(json.dumps(run(), sort_keys=True, indent=2))
