# SPDX-License-Identifier: Apache-2.0
"""Ganze Zahlen für Einzelerweiterung und einen weiteren gewöhnlichen S1-Ort.
Aufruf mit den beiden unveränderten Eingaben Modell.json und Zentren_neu.json.
Der Test verwendet die schon eingeschlossenen A7-Boxen als Voraussetzung.
"""
from collections import Counter
from fractions import Fraction as Q
from hashlib import sha256
from pathlib import Path
import json

# Rechengitter 10^-80, zeitlicher Radius 10^-58.
M = 10**80
R = 10**22


def _load(path, digest):
    raw = Path(path).read_bytes()
    assert sha256(raw).hexdigest() == digest
    return json.loads(raw)


def _graph(n, E):
    V = set(range(n))
    pred = {j:{i for i,k in E if k == j} for j in V}
    succ = {i:{j for k,j in E if k == i} for i in V}
    assert all(pred[i]<pred[j] for i,j in E)
    ideals = [frozenset()]
    for i in sorted(V, key=lambda j:(len(pred[j]),j)):
        ideals.extend([S|{i} for S in ideals if pred[i] <= S])
    assert len(set(ideals)) == len(ideals) == {25:470,26:506}[n]
    inner = V-{0,1,2,8,9,10,n-1}
    beta = (1,-9,16,-8,0)
    early = {S:{i:beta[min(4,len(succ[i]&S))] for i in S} for S in ideals}
    pairs, counts = [], Counter()
    for S in ideals:
        for T in ideals:
            if not S <= T:
                continue
            counts['geschachtelt'] += 1
            # Der erste neue Punkt liegt für i in S im offenen Intervall zum zweiten.
            late = {i:beta[min(4,len(succ[i]&T)+int(i in S))] for i in T}
            active = {i for i in inner&T if early[S].get(i,0) or late[i]}
            if any(early[S].get(i,0)*late[i] >= 0 for i in active):
                continue
            counts['nach_Vorzeichen'] += 1
            ratio = {i:Q(-early[S][i],late[i]) for i in active}
            if any(i in pred[j] and ratio[i] >= ratio[j] for i in active for j in active):
                continue
            counts['nach_Ordnung'] += 1
            pairs.append((S,T,late))
    assert tuple(counts[k] for k in ('geschachtelt','nach_Vorzeichen','nach_Ordnung')) == {
        25:(49388,294,40),26:(62046,298,40)}[n]
    return early, pairs, counts


def _poly(beta,t):
    """F=A u²+2bu+c mit u=t_neu−max t_i. b und c in Einheiten 1/M bzw. 1/M²."""
    m = max((t[i] for i in beta),default=0)
    A = sum(beta.values())
    b = sum(v*(m-t[i]) for i,v in beta.items())
    c = 19*M*M + sum(v*(m-t[i])**2 for i,v in beta.items())
    # max ist 1-Lipschitz. Der maximierende Index muss nicht eindeutig sein.
    db = 2*R*sum(map(abs,beta.values()))
    dc = 4*R*sum(abs(v)*(m-t[i]+R) for i,v in beta.items())
    return A,b,c,db,dc


def _roots(beta,t):
    """Anzahl strikt späterer Wurzeln und Anzahl davon mit positiver Steigung."""
    if not beta:
        return 'leer',0,0,0
    A,b,c,db,dc = _poly(beta,t)
    D = b*b-A*c
    err = db*(2*abs(b)+db)+abs(A)*dc
    assert (abs(D)-err)*100000 > 39749*M*M
    assert abs(c)>dc  # kein Gleichstand der neuen Zeit mit dem letzten Vorgänger
    if D < 0:
        assert A
        return 'keine',0,0,0
    if not A:
        assert abs(b)>db
        count = int(b*c<0)
        up = count*int(b>0)
        kind = 'linear_eine' if count else 'linear_keine'
    elif A*c<0:
        count,up,kind = 1,int(A>0),'quadratisch_eine'
    else:
        assert abs(b)>db
        count = 2*int(A*b<0)
        up = count//2
        kind = 'quadratisch_zwei' if count else 'keine'
    if count:
        assert (D-err)*10**8 > 50341813*M*M and 50341813>7095**2
    return kind,count,up,D-err if count else 0


def _terminal(late,t):
    """Freier späterer Ort, auch wenn der frühere Ort als Rand vorgegeben ist."""
    if not late:
        return 'leer'
    A,b,c,db,dc = _poly(late,t)
    # Mit d=Abstand zum alten Maximum und e=Abstand zum ersten neuen Ort
    # folgt e=−Ad−b. Einsetzen in F ergibt U d²+2Vd+W.
    U,V,W = A*(A+1), (A+1)*b, c+b*b
    dv,dw = abs(A+1)*db, dc+db*(2*abs(b)+db)
    assert W>dw and U>=0
    if V>=dv:
        return 'positiv'
    assert U>0 and (abs(V)+dv)**2 < U*(W-dw)
    return 'negative_Diskriminante'


def run(modell,zentren):
    if not __debug__:
        raise RuntimeError('Ohne -O oder -OO prüfen.')
    data = _load(modell,'785552f24efe425bea60fc159e3a3c70e9a8b6fb46916f0ce32041d465006ea3')[0]
    boxes = _load(zentren,'928e00471b51c38eb6644fe4f589e4fcda4a1a069703512084767b12fcd7ea84')
    assert len(boxes)==31
    output = {}
    for n in (25,26):
        early,pairs,struct = _graph(n,set(map(tuple,data[str(n)]['E'])))
        kinds,terminal = Counter(),Counter()
        total = positive = cases = 0
        lowers = []
        for key,vec in boxes.items():
            if int(key[:2])!=n:
                continue
            if Q(vec[n+6])<0:
                assert key=='26_8.45_4_+1'
                continue
            cases += 1
            ticks = [M*Q(v) for v in vec[:n]]
            assert all(v.denominator==1 for v in ticks)
            t = [int(v) for v in ticks]
            up = {}
            for S,weights in early.items():
                kind,count,up[S],lower = _roots(weights,t)
                kinds[kind] += 1
                total += count
                positive += up[S]
                if count:
                    lowers.append((lower,key,sorted(S)))
            for S,T,late in pairs:
                assert up[S]==0  # frühe Innenzeit braucht zwingend positive Steigung
                terminal[_terminal(late,t)] += 1
        assert cases=={25:18,26:12}[n]
        assert sum(kinds.values())==cases*len(early)
        assert sum(terminal.values())==40*cases
        low,key,where = min(lowers)
        assert where == [0,1,2,15,16,17,20]
        output[str(n)] = dict(Ideale=len(early),Boxen=cases,Pruefungen=sum(kinds.values()),
            Klassen=dict(kinds),Strikte_Wurzeln=total,Davon_steigend=positive,
            Kleinste_D_Untergrenze=str(Q(low,M*M)),Zeuge=[key,where],
            Paarstruktur=dict(struct),Spaeterer_frei=dict(terminal))
    # Geänderte Wirkung am Anfangsanker. Nicht Teil der gewöhnlichen Erweiterungen.
    assert (Q(161,20)-8)*20 == 1
    assert -9*20+Q(161,20)*20+19 == 0
    return output


if __name__ == '__main__':
    import argparse
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('modell',type=Path)
    p.add_argument('zentren',type=Path)
    opt=p.parse_args()
    print(json.dumps(run(opt.modell,opt.zentren),ensure_ascii=False,indent=2))
