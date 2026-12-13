"""Finite prepared orders for connections from event 21 to a pre-existing collar."""
import json
from fractions import Fraction as Q
from pathlib import Path
from hashlib import sha256
from itertools import product

from quellen.modell import DEVICE, make

ROOT = Path(__file__).resolve().parent
LAYERS = (1, -9, 16, -8, 0)
PROBES = (*DEVICE, (22, 21), (22, 7))
INPUT_HASH = {"N22.json": "c75c0c97c1b536d0140d77b4f01d8bfa0a2aab487a1b05a2b58f2ebf23159c2f",
              "N23.json": "9a93196f40b528369cdbdb6498c3058d2570a7330949d0f137a48e97b39820ea"}
def load(name):
    raw = (ROOT/"quellen"/name).read_bytes()
    assert sha256(raw).hexdigest() == INPUT_HASH[name]
    return json.loads(raw)
PAIR = load("N22.json")
ARCHIVE = load("N23.json")
OLD, _ = make(PAIR, ARCHIVE["Vergangenheit_22"], ARCHIVE["Zukunft_22"])

def ideals(order):
    down = [frozenset()]
    for v in sorted(range(23),key=lambda j:sum(b==j for a,b in order)):
        past = {a for a,b in order if b==v}
        down += [p|{v} for p in down if past<=p]
    return sorted(down,key=lambda p:(len(p),sorted(p)))

def placements():
    filters = ideals({(b,a) for a,b in OLD})
    for p in ideals(OLD):
        if 21 not in p:
            continue
        for u in filters:
            if p&u:
                continue
            minimal = {b for b in u if not any((a,b) in OLD for a in u)}
            for gate in sorted(minimal & {7,8,9,10}):
                assert minimal == {gate}
                yield p,u,gate

def prepare(p,u,m):
    branches = tuple(range(23,23+m))
    order = OLD|set(product(p,u))|set(product(p,branches))|set(product(branches,u))
    def depth(a,b):
        return sum((a,v) in order and (v,b) in order for v in range(23+m))
    coeff = {}
    for a,b in sorted(order):
        c = Q(LAYERS[min(4,depth(a,b))]) - Q((a,b) in DEVICE,10**11)
        if (a,b)==(22,21):
            c+=100
        if (a,b)==(22,7):
            c-=Q(89,8)
        if c:
            coeff[a,b]=c
    broken=[(a,b) for a,b in PROBES if depth(a,b)>0]
    return order,coeff,broken

def mixed_order(family,u):
    order=OLD.copy()
    for b,p in enumerate(family,23):
        order.update(product(p,u))
        order.update((i,b) for i in p)
        order.update((b,j) for j in u)
    n=23+len(family)
    future=[set() for _ in range(n)]
    past=[set() for _ in range(n)]
    for a,b in order:
        future[a].add(b)
        past[b].add(a)
    assert all(not past[i]&future[i] and all(past[a]<=past[i] for a in past[i]) for i in range(n))
    factors={}
    for a,b in sorted(order):
        k=Q(LAYERS[min(4,len(future[a]&past[b]))])-Q((a,b) in DEVICE,10**11)
        if (a,b)==(22,21): k+=100
        if (a,b)==(22,7): k-=Q(89,8)
        if k: factors[a,b]=k
    return order,factors
