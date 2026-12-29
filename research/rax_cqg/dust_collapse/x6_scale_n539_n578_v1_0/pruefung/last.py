# SPDX-License-Identifier: Apache-2.0
"""N549–558. Rational enclosures from rounded N523 data. No physical units."""
from fractions import Fraction as Q
from pathlib import Path
import hashlib
import json

source = Path(__file__).with_name('bilanz.json').read_bytes()
assert hashlib.sha256(source).hexdigest() == '96d0f4619b15d5a63274d0bc8f47ec43ddfcb683e2222578492aec8bab69c39f'
rows = json.loads(source)
assert len(rows) == 24
# Conservative error per scalar including omitted near-zero changes in N523.
eps = Q(1, 10**8)


def interval(x, radius):
    return [str(x - radius), str(x + radius)]


def storage(vec):
    value = sum(x*x for x in vec)/2
    bound = sum(abs(x) for x in vec)*eps + len(vec)*eps**2/2
    # A single hub. Roundoff in printed forces would leave a small hub load.
    assert abs(sum(vec)) <= len(vec)*eps
    center = sum(vec)/len(vec)
    projected = [x-center for x in vec]
    assert sum(projected) == 0
    assert value - sum(z*z for z in projected)/2 == len(vec)*center**2/2
    return interval(value, bound)


def test():
    cases, perturbations, ref = [], [], {}
    for row in rows:
        s, on, d, mode = (row[k] for k in ('sender','on','delta','mode'))
        rx, ry, mx, my = [Q(row[k]) for k in ('rx','ry','mx','my')]
        R = list(map(Q,row['reactions']))
        assert len(R) == 200 and R[-2:] == [rx,ry]
        b = [Q(0)]*198 + [rx,ry]
        for i, role, z in row['changes']:
            assert i < 198 and not b[i] and role in ('r','q','l','k')
            b[i] = Q(z)
        assert sum(bool(z) for z in b[:198]) == 30 + 6*on
        A, B = sum(b[:99]), sum(b[99:198])
        assert abs(A+B-Q(row['net'])) <= 199*eps
        assert R[98] == R[197] == Q(row['p']) < -5657
        case = dict(sender=s,on=on,delta=d,mode=mode,
                    A=interval(A,99*eps),B=interval(B,99*eps),
                    U_add=storage(b),U_all=storage(R))
        if on:
            e = Q(d,1000)
            transfer = e*(9*my-mx)
            assert abs((A-B)*(1-2*s)-transfer) <= (198+10*abs(e))*eps
            assert 29 < 9*my-mx-10*eps < 9*my-mx+10*eps < 30
            if mode == 'adjusted':
                assert rx == ry == 0
                case['sender_sum'] = interval(transfer/2,5*abs(e)*eps)
                if d:
                    assert (A-B)*(1-2*s)*d > 198*eps and A*B < 0
            if d == 0:
                assert all(1696223 < Q(z) < 1696224 for z in case['U_add'])
                assert all(3199713041 < Q(z) < 3199713042 for z in case['U_all'])
            ref[s,d,mode] = (R,b)
        else:
            assert abs(A) > 24 and abs(B) > 24 and A*B < 0
        cases.append(case)
    for s in (0,1):
        mark = 83+99*s
        for mode in ('fixed','adjusted'):
            R0,b0 = ref[s,0,mode]
            for d in (-1,1):
                R,b = ref[s,d,mode]
                e = Q(d,1000)
                # Only the selected sender's r and possibly X,Y move.
                # For adjusted controls the two latter reactions vanish.
                full = e*(R[mark]-R0[mark])
                add = e*(b[mark]-b0[mark])
                err = 2*abs(e)*eps
                assert full+err < -Q('0.0034')
                if mode == 'adjusted':
                    assert add-err > 0
                else:
                    assert add+err < 0
                perturbations.append(dict(sender=s,mode=mode,delta=d,
                    dot_all=interval(full,err),dot_add=interval(add,err)))
            if mode == 'fixed':
                Rp,bp = ref[s,1,mode]
                Rm,bm = ref[s,-1,mode]
                for a,c,h in ((Rp,R0,Rm),(bp,b0,bm)):
                    assert abs(a[mark]+h[mark]-2*c[mark]) > 4*eps
    # Cross-sender chord: from B at -0.001 to A at +0.001.
    # Both selected r coordinates move by +0.001, b_X = b_Y = 0.
    _,first = ref[1,-1,'adjusted']
    _,second = ref[0,1,'adjusted']
    chord = sum(second[i]-first[i] for i in (83,182))/1000
    radius = 4*eps/1000
    assert chord == Q('-0.00004734824') and chord+radius < 0
    return dict(cases=cases,secants=perturbations,error=str(eps),
                cross_add=interval(chord,radius))


if __name__ == '__main__':
    print(json.dumps(test(),sort_keys=True,separators=(',',':')))
