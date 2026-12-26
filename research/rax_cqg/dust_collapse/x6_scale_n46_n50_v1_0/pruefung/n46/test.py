# SPDX-License-Identifier: Apache-2.0
"""Vergleich der Reaktionsfasern und der S6-Bahnen."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, permutations

if not __debug__:
    raise SystemExit('Run without -O')

V = range(6)
E = list(combinations(V,2))
R = (17,32,48,56)
b, k, h2 = Q(1,8),2048,Q(19,3528)
c = (1,-9,16,-8)
f = 19+2*h2*sum(C*(64-t)**2 for t,C in zip(R,c[::-1]))
w = b+f/(2*k)
q = tuple(C*(64-t) for t,C in zip(R,c[::-1]))
assert f == -19 and w == Q(493,4096) and sum(q) == 0 and sum(c) == 0
print('F w q',f,w,q)

def full(G,o):
    # Vorgängermengen im Niveauaufbau. Die Zähler benutzen alle Intervalle.
    times = [0]*o+list(R)*6+[64]*len(G)
    past = [set() for _ in range(o)]
    for a in V:
        for s in range(4):
            past.append(set(range(o)) | set(range(o+4*a,o+4*a+s)))
    for a,d in G:
        x,y = o+4*a+3,o+4*d+3
        past.append({x,y} | past[x] | past[y])
    assert len(times) == len(past)
    D,M,A = len(past),Q(0),Q(0)
    J = [Q(0)]*len(times)
    for j,S in enumerate(past):
        col = {}
        for i in S:
            m = sum(i in past[z] for z in S)
            col[i] = c[m] if m < 4 else 0
        D -= sum(col.values())
        F = 19+h2*sum(C*(times[j]-times[i])**2 for i,C in col.items())
        W = b
        if times[j] == 64:
            W += F/(2*k)
            assert W == w and k*(W-b)-F/2 == 0
            A += k*(W-b)**2/2
        M -= W*F/2
        for i,C in col.items():
            z = W*C*(times[j]-times[i])
            J[i] += z
            J[j] -= z
    assert not any(J[24+o:]) and sum(J)==0
    return D,M,A,*J[:24+o]

old = [full([],o) for o in (0,1)]
def deg(G):
    return tuple(sum(a in e for e in G) for a in V)

# Zuwächse in Einheiten pro Kind für die Wirkung und in Einheiten w für J/h.
by_signal = {}
by_degree = {}
classes = defaultdict(list)
todo = set(range(2**15))
seen = set()
full_checks = 0
while todo:
    mask = min(todo)
    G = tuple(e for i,e in enumerate(E) if mask >> i & 1)
    stabilizer = 0
    orbit = set()
    for p in permutations(V):
        H = tuple(sorted(tuple(sorted((p[i],p[j]))) for i,j in G))
        stabilizer += H==G
        orbit.add(H)
    assert len(orbit)*stabilizer == 720
    d = tuple(sorted(deg(G)))
    tri = sum(set(combinations(t,2)) <= set(G) for t in combinations(V,3))
    classes[d].append((tri,len(orbit),stabilizer))
    for H in sorted(orbit):
        m = sum(1 << E.index(e) for e in H)
        assert m in todo and m not in seen
        todo.remove(m)
        seen.add(m)
        a = deg(H)
        assert tuple(sorted(a)) == d
        j = [0]*24
        for pair in H:
            for u in pair:
                for s,v in enumerate(q):
                    j[4*u+s] += v
        sig = (len(H),*j)
        assert by_signal.setdefault(sig,a)==a and by_degree.setdefault(a,sig)==sig
        if a == (3,)*6:
            for o in (0,1):
                x = full(H,o)
                assert tuple(y-z for y,z in zip(x,old[o],strict=True)) == (
                    9,9*19*w/2,9*k*(w-b)**2/2,*([0]*o),*(w*z for z in j))
                assert x[:3] == (27+o,Q((-48796579,-57155363)[o],1204224),Q(3249,16384))
                full_checks += 1
assert len(seen) == 2**15
assert len({sig for sig in by_signal if sig[0]==9}) > 1
print('graphs',len(seen),'named signals',len(by_signal),'orbits',sum(map(len,classes.values())),
      'degree multisets',len(classes),'classes per multiset -> frequency',sorted(Counter(map(len,classes.values())).items()))
assert (len(by_signal),sum(map(len,classes.values())),len(classes)) == (6944,156,102)
for s in sorted(classes):
    if len(classes[s])==5:
        print('maximal fiber',s,sorted(classes[s]))
for d in range(6):
    print('regular',d,'(triangles, orbit, stabilizer)',sorted(classes[(d,)*6]))
print('full interval checks',full_checks)
assert sorted(classes[(3,)*6])==[(0,10,72),(2,60,12)]
assert sorted(classes[(2,)*6])==[(0,60,12),(2,10,72)]
assert full_checks==140
print('PASS N46 | fixed simple pair extensions | P3 HOLD')
