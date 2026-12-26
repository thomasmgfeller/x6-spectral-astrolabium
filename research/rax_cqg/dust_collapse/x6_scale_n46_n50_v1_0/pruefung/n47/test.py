# SPDX-License-Identifier: Apache-2.0
"""Alle sichtbaren Teilmengen der zwei kubischen Endklassen. Kein Ziehen."""
from itertools import combinations, permutations

if not __debug__:
    raise SystemExit('Run without -O')

V = range(6)
B = [(i,j) for i in range(3) for j in range(3,6)]
P = [*combinations(range(3),2), *combinations(range(3,6),2), (0,3),(1,4),(2,5)]
def renamed(E,p):
    return tuple(sorted(tuple(sorted((p[i],p[j]))) for i,j in E))

def degrees(E):
    return tuple(sum(x in e for e in E) for x in V)

def view(E,edge):
    # Alte Arme als ausgezeichnete Ketten mit gleicher Präparation.
    # Keine alten Reaktionsänderungen aus späteren Ereignissen.
    pred = {'root': ()}
    fields = {'root': (0,'1/8')}
    for i in V:
        last = 'root'
        for h in (17,32,48,56):
            v = (i,h)
            pred[v] = (last,)
            fields[v] = (h,'1/8')
            last = v
    for a,b in E:
        pred[a,b] = ((a,56),(b,56))
        fields[a,b] = (64,'493/4096')
    # Gemeinsame Wurzel nur einmal, übrige Knoten hier ohne Verschmelzung.
    def chain(x):
        if x == 'root':
            return ()
        assert len(pred[x]) == 1
        return chain(pred[x][0]) + (fields[x],)
    before = (fields['root'], tuple(sorted(chain(x) for x in pred[edge])))
    return before, (before,fields[edge])

pair_orbit = {renamed([(0,1)],p)[0] for p in permutations(V)}
assert len(pair_orbit) == 15
print('first pair orbit',len(pair_orbit))
ends = [{renamed(e,p) for p in permutations(V)} for e in (B,P)]
assert list(map(len,ends)) == [10,60]
views = [view(E,e) for F in ends for E in F for e in E]
assert len(set(views)) == 1
print('local pairs tested',len(views),'views',views[0])
first = [None,None]
for t in range(10):
    S,T = [{z for E in F for z in combinations(E,t)} for F in ends]
    U,W = [{degrees(z) for z in Z} for Z in (S,T)]
    print('t',t,'edges B-only shared P-only',len(S-T),len(S&T),len(T-S),
          'degrees B-only shared P-only',len(U-W),len(U&W),len(W-U))
    for i,D in enumerate([S-T,T-S]):
        if D and first[i] is None:
            first[i] = t
            print('first exclusive','BP'[i],min(D))
    assert U <= W
    assert bool(W-U) == (3 <= t <= 6)
    assert bool(S&T) == (t<=7)
    assert bool(S-T) == (t>=6) and bool(T-S) == (t>=3)
    if t == 7:
        assert len(S&T) == 180
    if S&T:
        z = min(S&T)
        saved = (t,z,*(min(E for E in F if set(z)<=set(E)) for F in ends))
    assert (3,)*6 in U&W if t == 9 else (3,)*6 not in U|W
assert first == [6,3] and saved[0] == 7
print('last shared + completions',saved)
print('first exclusive B P',*first,'guaranteed',saved[0]+1)
print('PASS N47 | subset diagnostics conditional on family | P3 HOLD')
