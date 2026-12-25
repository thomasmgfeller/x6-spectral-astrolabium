# SPDX-License-Identifier: Apache-2.0
"""N15. Two equivalent implementations and an unlabelled order reader."""
from collections import defaultdict
from hashlib import sha256
from itertools import combinations
from pathlib import Path

if not __debug__:
    raise SystemExit("Run without -O")
sizes = (12,24,48,96)


def graph(V, edges):
    G = {x:set() for x in V}
    for a,b in edges:
        assert a != b
        G[a].add(b)
        G[b].add(a)
    return G


def seed(m,d=0):
    """m vertices, one cycle of length m-d and an attached path of length d."""
    assert 0 <= d <= m-4
    h=m-d
    edges=[(i,(i+1)%h) for i in range(h)]
    edges.extend((0 if i==h else i-1,i) for i in range(h,m))
    return graph(range(m),edges)


def bonds(G):
    return {frozenset((x,y)) for x in G for y in G[x]}


def step(G):
    """Build the line graph by pairing edges at each vertex."""
    def pairs():
        for x in G:
            for y,z in combinations(G[x],2):
                yield frozenset((x,y)),frozenset((x,z))
    return graph(bonds(G),pairs())


def defect(G):
    d=sum((len(v)-2)**2 for v in G.values())
    assert d%2 == 0
    return d//2


def history(G, height=5):
    """Construct strict past sets by the two-parent birth rule only."""
    assert height >= 1
    past={x:set() for x in G}
    pairs=bonds(G)
    for _ in range(height):
        parents={}
        for p in pairs:
            v=len(past)
            assert v not in past
            parents[v]=p
            past[v]=set(p).union(*(past[i] for i in p))
        pairs={frozenset((x,y)) for x,y in combinations(parents,2)
               if parents[x]&parents[y]}
    return past


def recover(past):
    """Recover heights, covers and every slice graph from strict past sets."""
    H=defaultdict(set)
    level={}
    parents={}
    for i in sorted(past,key=lambda j:len(past[j])):
        assert all(past[j] < past[i] for j in past[i])
        level[i]=1+max((level[j] for j in past[i]),default=-1)
        H[level[i]].add(i)
        parents[i]=frozenset(past[i].difference(*(past[j] for j in past[i])))
    graphs=[]
    for t,V in sorted(H.items()):
        if t>0:
            assert all(len(parents[j])==2 and parents[j]<=H[t-1] for j in V)
            assert len({parents[j] for j in V})==len(V)
            G=graph(V,((a,b) for a,b in combinations(V,2) if parents[a]&parents[b]))
        else:
            G=graph(V,(parents[j] for j in H[1]))
        if 0<t<max(H):
            expected=bonds(G)
            observed={parents[j] for j in H[t+1]}
            if expected!=observed:
                raise ValueError("birth mismatch")
        graphs.append(G)
    return graphs


def stats(G):
    return len(G),len(bonds(G)),defect(G),sorted(map(len,G.values()))


def main():
    assert sha256(Path(__file__).with_name("Plan.md").read_bytes()).hexdigest()=="ac7be0a0bbf67f67bd07901c34c0b460e87b80d9c5fe46abc82e12c95405da1b"
    for m in sizes:
        split=graph(range(m),[(i,(i+1)%(m//2)+i//(m//2)*(m//2)) for i in range(m)])
        assert len(bonds(split))==m and all(i//(m//2)==j//(m//2) for i,j in bonds(split))
        for name,G in (("Kreis",seed(m)),("Blatt",seed(m,1)),("Zwei",split)):
            start=history(G,1)
            assert len(start)==2*m and sum(map(len,start.values()))==2*m
            assert defect(recover(start)[0])==int(name=="Blatt")
            bad=history(G,2)
            bad.pop(max(bad))
            try:
                recover(bad)
            except ValueError as e:
                assert str(e)=="birth mismatch"
            else:
                raise AssertionError("missing child went undetected")
            C=history(G)
            rename={x:sha256(str(x).encode()).digest() for x in C}
            assert len(set(rename.values()))==len(C)
            rev={rename[i]:{rename[x] for x in C[i]} for i in reversed(C)}
            A=recover(C)
            B=recover(rev)
            assert len(A)==len(B)==6
            for j,(a,b) in enumerate(zip(A,B)):
                assert stats(G)==stats(a)==stats(b)
                assert {rename[x]:{rename[y] for y in a[x]} for x in a}==b
                if j<5:
                    G=step(G)
            print(m,name,'n',*[len(g) for g in A],'D0',defect(A[0]),'Paare',sum(map(len,C.values())))
    print("PASS N15 | 12 Historien, 12 Umbenennungen, 12 Fehlkontrollen | P3 HOLD")


if __name__=="__main__":
    main()
