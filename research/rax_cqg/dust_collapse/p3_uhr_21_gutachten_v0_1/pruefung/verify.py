"""Offline-Prüfung der Auswertung. Mit optionalem Archiv direkter zweiter Datenweg."""
import argparse, json, sys
from pathlib import Path
sys.dont_write_bytecode=True
if not __debug__:
    raise SystemExit('Ohne -O oder -OO starten.')
from audit import BASE, WORDS, K, Q, Z, R, H, sha, encode, analyse, derive, graph_rows
from pruefen import analytic_bounds, clock, blind, run, target

def watch(d):
    analytic_bounds()
    for g in d['groups']:
        pkt=tuple(map(Q,g['packet']))
        n=g['n']
        assert pkt[-1]==(-1 if n==25 else 1)
        assert Q('1.999')<pkt[0]<Q('2.00001')
        held={j:(Q(t) if t else None,Q(w)) for j,t,w in g['held']}
        assert all(0<held[j][1]<Q(1,250) for j in (7,8,9,10))
        assert held[10][0]<11 and held[n-1][0]+Q(1,16384)<Q('7.1')
        edges=tuple(map(tuple,d['order'][str(n)]))
        C=graph_rows(edges,n,pkt[1])
        assert all((0,j) in edges for j in range(1,n))
        assert set(range(n))-{i for i,j in edges}=={10,n-1}
        assert (1,2) in edges and (2,3) in edges
        def incoming(j):
            return {i:r[j] for i,r in C.items() if j in r}
        assert incoming(3)=={0:16,1:-9,2:1}
        assert sum(map(abs,incoming(3).values()))+sum(map(abs,C[3].values()))<=69
        assert {j:v for j,v in C[3].items() if v>0}=={4:1,5:1,6:1,11:16}
        assert sum(-v for v in C[3].values() if v<0)<=24
        assert all((j,7) in edges or (j,n-1) in edges for j in C[3])
        assert all(incoming(j)=={0:-8,1:16,2:-9,3:1} for j in (4,5,6))
        assert incoming(11)=={2:-8,3:16,4:1,5:1} and C[11]=={7:16,8:-8,12:1,14:-9}
        assert set(C[7])=={8,9,10}
        mass=list(C[7].values())+[-c for c in incoming(7).values()]
        assert all(sum(abs(c) for c in mass if c*sg>0)<=76 for sg in [-1,1])
        assert incoming(16)=={0:-8,1:16,2:-9,15:1-Q(1,10**11)}
        assert incoming(19)=={1:-8,2:16,15:-9,16:1}
        assert incoming(21)=={2:-8,15:16,16:-9,17:-9,19:1,20:-9,22:1+pkt[1]}
        pred=clock(pkt)
        # Auch die zweite lokale Wurzel ist hinter allen Vorgängern.
        other=clock((*pkt[:-1],-pkt[-1]))[21]
        t=pred[21]
        assert t[1]<other[0] if n==25 else other[1]<t[0]
        old=tuple(map(Q,g['clock']))
        assert max(t[0],old[0])<=min(t[1],old[1])
        assert all(blind(old,b)==blind(t,b) for b in (78,14))
        for word,dt,coords,previous in g['samples']:
            for j,(lo,hi) in pred.items():
                c=5+Q(coords[str(j)],H)
                assert c-R<=lo<=hi<=c+R
        if (g['f'],g['s'])==('N25_light_24','zero'):
            top=(15*(target(max(WORDS))+Q(14,K))+17*(7+Q(4,K)))/32
            assert (t[0]-top)*K>Q('1.29898')

def main():
    arg=argparse.ArgumentParser(description=__doc__)
    arg.add_argument('--quelle',type=Path, help='Unverändertes X6_Retardierte_Uhr_21_Pruefpaket.zip')
    p=arg.parse_args()
    listed=set()
    for item in (BASE/'SHA256SUMS').read_text().splitlines():
        digest,name=item.split('  ',1)
        assert name not in listed and name==Path(name).name
        assert sha((BASE/name).read_bytes())==digest,name
        listed.add(name)
    assert {'Gruppen.csv','Entscheide.csv','Auszug.json','Bilanz.json','verify.py','pruefen.py','audit.py','Nachweis.md','X6_Uhr21_Gutachten.html'}<=listed
    raw=(BASE/'Auszug.json').read_bytes()
    d=json.loads(raw)
    if p.quelle:
        assert encode(derive(p.quelle))==raw
        run(p.quelle)
    watch(d)
    for name,expected in analyse(d).items():
        assert (BASE/name).read_bytes()==expected,name
    print('PASS | 96 Pakete, 1152 Fenster, 4608 Reaktionsintervalle, 576 Arm- und 768 Endzeitpaare.')
    print('PASS | alt 780/372/0, neutral 993/84/75, bekannt 1116/36/0, neu 792/360/0.')
    print('PASS | 360 notwendige Enthaltungen bzw. 117 Mindestfehler bei Antwortpflicht.')
    print('Interne Prüfung im festgehaltenen Modell. Keine externe Bestätigung.')
if __name__=='__main__': main()
