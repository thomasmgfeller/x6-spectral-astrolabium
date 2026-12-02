"""Finite lateral extension of the archived N23 states. Python 3.10+."""
from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction
from functools import lru_cache
from itertools import combinations
from math import ceil, floor, isqrt
from pathlib import Path

from quellen.ordnung import coefficients, relation

ROOT = Path(__file__).resolve().parent
SCALE = 10**12
LAYER = (1, -9, 16, -8, 0)
TAG = 1 << 21
DOMAIN = (1 << 23) - 1
CONTRACT = '2b3b744e186daf600baa0da98c154f22ca792a5509403c65e3b9cf23c63df9e0'


@dataclass(frozen=True)
class Box:
    """Integer endpoints in the units of the expression. Products never rescale."""
    lo: int
    hi: int

    def __post_init__(self):
        if self.lo > self.hi:
            raise ValueError('empty interval')

    def __add__(self, other):
        if isinstance(other, int):
            return Box(self.lo + other, self.hi + other)
        return Box(self.lo + other.lo, self.hi + other.hi)

    __radd__ = __add__

    def __neg__(self):
        return Box(-self.hi, -self.lo)

    def __sub__(self, other):
        return self + (-other)

    def __mul__(self, other):
        if isinstance(other, int):
            a, b = self.lo * other, self.hi * other
            return Box(min(a,b), max(a,b))
        products = [x*y for x in (self.lo,self.hi) for y in (other.lo,other.hi)]
        return Box(min(products),max(products))

    __rmul__ = __mul__

    def square(self):
        upper = max(self.lo**2,self.hi**2)
        return Box(min(self.lo**2,self.hi**2) if self.separated() else 0, upper)

    def separated(self):
        return self.lo > 0 or self.hi < 0


ZERO = Box(0, 0)


def quotient(num, den):
    if isinstance(den, int):
        den = Box(den, den)
    if not den.separated():
        raise ValueError('interval contains zero')
    endpoints = [Fraction(n,d) for n in (num.lo,num.hi) for d in (den.lo,den.hi)]
    return Box(floor(min(endpoints)), ceil(max(endpoints)))


def roots(a, b, c):
    """Outer integer boxes for real roots. None means bounds unavailable."""
    if a == 0:
        if b.separated():
            return [quotient(-c,b)]
        if b == ZERO and c.separated():
            return []
        return None
    disc = b.square() - (4*a)*c
    if disc.hi < 0:
        return []
    upper = isqrt(disc.hi)
    rad = Box(isqrt(max(0,disc.lo)), upper + int(upper**2 != disc.hi))
    return [quotient(-b-rad,2*a), quotient(-b+rad,2*a)]


def members(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length()-1
        mask ^= bit


def mask(indices):
    return sum(1 << i for i in indices)


def ideals(pre):
    found = [0]
    for j in sorted(range(len(pre)),key=lambda j:pre[j].bit_count()):
        found += [p | 1 << j for p in found if pre[j] & p == pre[j]]
    return sorted(found)


def antichain_ideals(pre, post):
    """Independent enumeration by the maximal antichain of each ideal."""
    found = []
    def visit(choices, closure):
        found.append(closure)
        while choices:
            bit = choices & -choices
            choices ^= bit
            j = bit.bit_length()-1
            visit(choices & ~(pre[j] | post[j]), closure | bit | pre[j])
    visit(DOMAIN,0)
    return sorted(found)


def inputs():
    def load(name):
        return json.loads((ROOT/'quellen'/name).read_bytes())
    n22, n23 = load('N22.json'), load('N23.json')
    graph = relation(n22,n23)
    states = {name:block['Zwei_Links_Parameterrechteck']
              for name,block in n23['Randpraeparationen'].items()}
    return graph, states


def clock_boxes(state, extra):
    return tuple(Box(floor((Fraction(lo)-extra)*SCALE), ceil((Fraction(hi)+extra)*SCALE))
                 for lo,hi in state['rohe_Uhren'])


def topology(graph, positive):
    pre = [mask(i for i,j in graph if j==k) for k in range(23)]
    post = [mask(j for i,j in graph if i==k) for k in range(23)]
    all_ideals = ideals(pre)
    assert all_ideals == antichain_ideals(pre,post)
    filters = sorted(DOMAIN ^ p for p in all_ideals)
    assert filters == antichain_ideals(post,pre)
    ends = [q for q in all_ideals if q & TAG]
    seen = Counter()
    counts = Counter()
    classes = {}
    for p in (p for p in all_ideals if not p & TAG):
        possible_future = DOMAIN & ~TAG
        for i in members(p):
            possible_future &= post[i]
        futures = [u for u in filters if u & possible_future == u]
        pset = frozenset(members(p))
        first = coefficients(graph,pset)
        # Old material linked directly to a and causally incomparable with 21.
        lateral = any(k == 1 and positive & (1<<i) and not pre[21] & (1<<i)
                      for i,k in first.items())
        for q in ends:
            if p & q != p:
                continue
            qset = frozenset(members(q))
            old = coefficients(graph,qset,pset)
            assert old[21] == 1
            for u in futures:
                depth = (q & u).bit_count()
                link = LAYER[min(4,depth)]
                key = p,q,link
                counts['alle'] += 1
                counts['Geburt' if u == 0 else 'Einfuegung'] += 1
                if lateral and link == 1:
                    counts['direkter_positiver_Seitenkontakt_und_Link_a_b'] += 1
                seen[depth] += 1
                if key not in classes:
                    # Rebuild the extended strict order and count each open interval
                    # via past/future intersections, including insertion before old sites.
                    ext_post = [post[i] | ((1<<23) if i in pset else 0)
                                | ((1<<24) if i in qset else 0) for i in range(23)]
                    ext_post.extend([u | 1<<24,0])
                    ext_pre = [pre[i] | ((1<<23) if u & (1<<i) else 0) for i in range(23)]
                    ext_pre.extend([p,q | 1<<23])
                    assert all(ext_post[i] & (1<<j) and ext_post[j] & ~ext_post[i] == 0
                               for j in range(25) for i in members(ext_pre[j]))
                    def direct(i,j):
                        return LAYER[min(4,(ext_post[i] & ext_pre[j]).bit_count())]
                    assert all(direct(i,23)==v for i,v in first.items())
                    assert all(direct(i,24)==v for i,v in old.items())
                    assert direct(23,24)==link
                    classes[key] = [first,old,0]
                classes[key][2] += 1
    return classes, dict(sorted(counts.items())), dict(sorted(seen.items())), len(all_ideals)


def moments(weights, clocks, constant=19):
    """Coefficients of D(x) = A x² + B x + C, with x measured on SCALE."""
    active = [(w,clocks[i]) for i,w in weights.items() if w]
    first = sum((w*y for w,y in active),ZERO)
    second = sum((w*y.square() for w,y in active),ZERO)
    return sum(weights.values()), -2*first, second + constant*SCALE**2


def eliminant(first, old, link):
    """Necessary resultant for D_a and the terminal centred second moment."""
    a,b,c = first
    n,e,cap = old
    # e = -2 M; integer interval endpoints are even.
    assert e.lo % 2 == e.hi % 2 == 0
    moment = Box(-e.hi//2, -e.lo//2)
    d = link*n
    h = link*e
    f = (n+link)*cap - moment.square()
    return (a*f-d*c).square() - (a*h-d*b)*(b*f-h*c)


def direct_test(first, old, link, latest_p, latest_q):
    possible = roots(*first)
    if possible is None:
        return 'OFFEN'
    possible = [t for t in possible if latest_p is None or t.hi>latest_p]
    if not possible:
        return 'D_a_oder_Zeitordnung'
    n,lin,cap = old
    old_moment = Box(-lin.hi//2,-lin.lo//2)
    for t in possible:
        rhs = old_moment + link*t
        if n + link == 0:
            if rhs.separated():
                continue
            return 'OFFEN'
        s = quotient(rhs, n+link)
        if s.hi <= max(latest_q,t.lo):
            continue
        residual = (n*s + lin)*s + cap + link*(s-t).square()
        if not residual.separated():
            return 'OFFEN'
    return 'G_b_D_b_oder_Zeitordnung'


def shifted_test(first_weights, old_weights, clocks, link, latest_p, latest_q, constant=19):
    """Re-centre at each potential root to reduce interval dependencies."""
    first = moments(first_weights,clocks,constant)
    initial = roots(*first)
    if initial is None:
        return 'OFFEN'
    for whole in initial:
        centre = (whole.lo + whole.hi)//2
        shifted = [v-centre for v in clocks]
        refined = roots(*moments(first_weights,shifted,constant))
        if refined is None:
            refined = [whole-centre]
        for rel in refined:
            lo, hi = max(whole.lo,centre+rel.lo), min(whole.hi,centre+rel.hi)
            if latest_p is not None:
                lo = max(lo,latest_p)
            if lo>hi or (latest_p is not None and hi<=latest_p):
                continue
            t = Box(lo,hi)
            terminal = dict(old_weights)
            terminal[len(clocks)] = link
            all_times = list(clocks)+[t]
            total = sum(terminal.values())
            m = sum((w*all_times[i] for i,w in terminal.items() if w),ZERO)
            if total:
                s = quotient(m,total)
                if s.hi <= max(latest_q,t.lo):
                    continue
                origin = (s.lo+s.hi)//2
            else:
                if m.separated():
                    continue
                origin = (t.lo+t.hi)//2
            offsets = [(w,all_times[i]-origin) for i,w in terminal.items() if w]
            second = sum((w*v.square() for w,v in offsets),ZERO) + constant*SCALE**2
            first_moment = sum((w*v for w,v in offsets),ZERO)
            if total:
                defect = total*second - first_moment.square()
                if defect.separated():
                    continue
            elif first_moment.separated() or second.separated():
                continue
            return 'OFFEN'
    return 'Zentrierte_Dichte_oder_Uhrordnung'


def controls():
    # Planted joint zero for a model with constant 18 and integer clocks t=3,s=4.
    y = [Box(i*SCALE,i*SCALE) for i in [0,1,3]]
    first = moments({0:-2},y,18)
    old = moments({1:-3,2:8},y,18)
    assert not eliminant(first,old,1).separated()
    assert direct_test(first,old,1,0,3*SCALE)=='OFFEN'
    assert shifted_test({0:-2},{1:-3,2:8},y,1,0,3*SCALE,18)=='OFFEN'
    assert eliminant(first,(old[0],old[1],old[2]+SCALE**2),1).separated()
    assert roots(0,ZERO,ZERO) is None and roots(0,ZERO,Box(1,1))==[]
    assert roots(0,Box(-2,-2),Box(3,3))==[Box(1,2)]
    assert roots(1,ZERO,Box(1,1))==[] and roots(1,ZERO,ZERO)==[ZERO,ZERO]
    assert quotient(Box(1,3),-2)==Box(-2,0)


def evaluate(classes, state, extra, writer, side):
    clocks = clock_boxes(state,extra)
    @lru_cache(None)
    def latest(p):
        return max((clocks[i].lo for i in members(p)),default=None)
    counts = Counter()
    joint = Counter()
    unresolved = []
    for (p,q,link),(first,old,num) in sorted(classes.items()):
        a = moments(first,clocks)
        b = moments(old,clocks)
        z = eliminant(a,b,link)
        direct = direct_test(a,b,link,latest(p),latest(q))
        alg = 'getrennt' if z.separated() else 'offen'
        counts[alg] += num
        if alg=='offen' and direct=='OFFEN':
            direct = shifted_test(first,old,clocks,link,latest(p),latest(q))
        joint[(alg,direct)] += num
        if alg=='offen' and direct=='OFFEN':
            unresolved.append([p,q,link,num])
        if writer:
            writer.writerow([side,p,q,link,num,z.lo,z.hi,direct])
    return dict(Resultante=dict(sorted(counts.items())),
                Kreuzkontrolle=[dict(Resultante=k,Direkttest=v,Anbindungen=n)
                                for (k,v),n in sorted(joint.items())],
                Offene_Klassen=unresolved, Offen=sum(r[-1] for r in unresolved))


def run(extra, detail):
    assert hashlib.sha256((ROOT/'Pruefvertrag.md').read_bytes()).hexdigest() == CONTRACT
    controls()
    graph,states = inputs()
    active = {name:mask(i for i,w in enumerate(state['Gewichte']) if Fraction(w[0])>0)
              for name,state in states.items()}
    assert active['heavy'] == active['light'] and active['heavy'] & TAG
    classes,counts,depths,n = topology(graph,active['heavy'])
    if detail:
        detail.writerow(['Zweig','P_Bitmaske','Q_Bitmaske','k_ab','Anbindungen','Resultante_unten',
                         'Resultante_oben','Direkttest'])
    return dict(Stand='0bd6dd8da6bb02fdd91a4425c222bf3029adadfe',Skala=SCALE,
                zusaetzlicher_Uhrradius=str(extra),Ideale=n,
                Anbindungen=counts,Zwischenorte_a_b=depths,Gleichungsklassen=len(classes),
                Zweige={name:evaluate(classes,state,extra,detail,name)
                        for name,state in sorted(states.items())},
                P3={'Status':'HOLD','Pilotradien_NOT_RUN':8,'Pruefpunkte_NOT_RUN':60})


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Ohne -O starten')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--erzeugen',action='store_true')
    parser.add_argument('--zusatzradius',type=Fraction,default=Fraction(0))
    args = parser.parse_args()
    if args.zusatzradius < 0:
        parser.error('negativer Zusatzradius')
    stream = io.StringIO()
    writer = None if args.zusatzradius else csv.writer(stream,lineterminator='\n')
    result = run(args.zusatzradius,writer)
    output = (json.dumps(result,ensure_ascii=False,indent=2)+'\n').encode()
    if args.zusatzradius:
        print(output.decode(),end='')
    else:
        for name, data in [('Ergebnisse.json',output),('Zertifikate.csv',stream.getvalue().encode())]:
            path = ROOT/name
            if args.erzeugen:
                path.write_bytes(data)
            elif path.read_bytes() != data:
                raise SystemExit('Abweichendes Register '+name)
        print('PASS · Referenzregister reproduziert' if not args.erzeugen else 'Register erzeugt')
