# SPDX-License-Identifier: Apache-2.0
"""I1.13. Zwei lokale Enduhren aus der eingehenden Reaktion der Hauptkinder."""
from collections import defaultdict
from fractions import Fraction as Q
from pathlib import Path
import sys

if not __debug__:
    raise SystemExit('Ohne -O ausführen.')
REF = Path(__file__).resolve().parents[1]/'ref'
sys.path.insert(0, str(REF.joinpath(*(['ref']*5))))
from starre import feld, alt, spalten, I, nah
from entscheidung import FEST
from wachstum import S, FENSTER, TAU
from abschluss import angebote, sende, netz, eltern
from schalter import schalte

W = Q(1, 2**20)
# Polynome der normierten D-, a-, W- und Spreizkoordinaten.
# Schlüssel i+32j+1024k+32768l. Der höchste Gesamtgrad bleibt kleiner als 32.
ETA = {32**3: Q(1)}


def plus(*ps):
    d = defaultdict(Q)
    for p in ps:
        for k, v in p.items():
            d[k] += v
    return {k:v for k,v in d.items() if v}


def mal(p,q):
    if not isinstance(p,dict):
        p = {0:p}
    if not isinstance(q,dict):
        q = {0:q}
    d = defaultdict(Q)
    for k,v in p.items():
        for l,w in q.items():
            d[k+l] += w*v
    return {k:v for k,v in d.items() if v}


def sub(p,q):
    return plus(p,mal(-1,q))


def norm(p):
    return sum(map(abs,p.values()))


def band(p):
    # Für die ursprünglichen I1.6-Felder einschliesslich des exakten Fixpunkts.
    return nah(I(p.get(0,Q())),sum(abs(v) for k,v in p.items() if k)+Q('6e-20'))


def schichten(past):
    """Nur die strikte Vergangenheit eines Hauptkindes, keine Sonderkante zu ihm."""
    return {i:(1,-9,16,-8,0)[min(4,sum(i in p for p in past.values()))] for i in past}


def hauptmeldung(past,frueher,t,w):
    c = schichten(past)
    G = plus(*(mal(a,sub(t,frueher[i])) for i,a in c.items() if a))
    return t,mal(w,G)


def ende(t,b,eta):
    """Ein Ausgang kennt nur die gemeinsame Meldung und den eigenen Versatz."""
    return plus(t,mal(plus({0:Q(1)},eta),mal(1/W,b)))


def struktur(n):
    e = n-1
    E = {(i,k) for i,k in alt(n) if k != e}
    P = netz(set(range(e)),E)
    post = {v:msg for v in P if (msg:=sende(v,P,{2:2*n-51}))}
    team, = angebote(post.values())
    ziel = team.union(*(P[i] for i in team))
    assert team == eltern(ziel,P) and ziel == {i for i,k in alt(n) if k==e}
    H = {i for i in team if post[i][0]=='H'}
    assert H == set(range(23,e)) and all(not any(i in P[k] for k in P) for i in H)
    assert 12 not in ziel and (6,12) in E
    assert len({P[i] for i in H})==1
    ideals = [frozenset()]
    for i in sorted(P,key=lambda k:len(P[k])):
        ideals.extend([v|{i} for v in ideals if P[i]<=v])
    for v in ideals:
        a = angebote([msg for i,msg in post.items() if i in v])
        assert a == ({team} if ziel<=v else set())
    assert len(set(ideals))==len(ideals)==(452 if n==25 else 488)
    # Zwei unabhängige Anwendungen derselben Paarregel.
    doppelt = E | {(i,k) for k in (e,n) for i in ziel}
    c = spalten(n+1,doppelt)
    for ij,a in FEST.items():
        c[ij] += a
    assert c[6,12]==1
    for i in P:
        assert c.get((i,e),0)==c.get((i,n),0)
    for h in H:
        assert c[h,e]==c[h,n]==1 and all(j!=h for i,j in FEST)
        assert schichten({i:P[i] for i in P[h]})=={i:c[i,h] for i in P[h]}
    print('N',n,'Ideale',len(ideals),'Eltern',sorted(team),'Hauptmeldungen',sorted(H))
    return P,team,H,c


def alle_zeilen(m,s,e,c,t,w,p):
    # Erst die Verifikation benutzt den ganzen Graphen. Offene t8,t9,t10 als X=w*t.
    J = {i:{} for i in range(e) if i not in (8,9,10)}
    F = {i:{0:Q(19)} for i in (4,5,6,11,12,13,14,16,18,19,21,*range(23,e))}
    for (i,j),a in c.items():
        if i not in J:
            assert j not in J
            continue
        if not a:
            continue
        if j in F:
            d = sub(t[j],t[i])
            F[j] = plus(F[j],mal(a,mal(d,d)))
        if j in (8,9,10):
            f = mal(a,sub(p[f'X{j}'],mal(w[j],t[i])))
        else:
            f = mal(a,mal(w[j],sub(t[j],t[i])))
        J[i] = plus(J[i],f)
        if j in J:
            J[j] = sub(J[j],f)
    for i,(a,b) in enumerate(zip(*(schalte(m,d,s,0)[:3] for d in FENSTER[m]),strict=True)):
        J[i] = sub(J[i],{0:(a+b)/2,1:(b-a)/2})
    J[3] = plus(J[3],{0:1+S*Q(19,6),32**2:Q('.01')},mal(-S,t[3]))
    J[7] = plus(J[7],{0:7*S},mal(-S,t[7]))
    for i,v in TAU.items():
        J[i] = sub(J[i],mal(2*S,sub(t[i],{0:v})))
    assert all(not J[i] for i in range(23,e))
    assert all(k<32**3 for z in J.values() for k in z)
    assert max(map(norm,J.values()))<Q('6.9e-21')
    assert max(map(norm,F.values()))<Q('1.8e-27')
    assert norm(sub(J[20],J[17]))<Q('5e-42')


def pruefe(m,n,P,team,H,c):
    s,e = 2*n-51,n-1
    p = feld(m,s)
    altzeit = p[f't{e}']
    p = {k:v for k,v in p.items() if k!=f't{e}'}
    t = {i:p[f't{i}'] for i in range(1,e) if i not in (8,9,10)}
    t[0] = {}
    w = {i:p[f'w{i}'] for i in range(4,e) if i not in TAU}
    w.update({i:{0:Q(1,8)} for i in range(4)})
    w.update({i:{} for i in TAU})
    msgs = []
    for h in sorted(H):
        past = {i:P[i] for i in P[h]}
        frueher = {i:t[i] for i in past}
        msgs.append(hauptmeldung(past,frueher,t[h],w[h]))
        G = sum(a*(band(t[h])-band(t[i])) for i,a in schichten(past).items())
        assert G.l>19 and band(w[h]).l>Q('9e-8')
        d = band(w[h])*G/W
        l,r = ('4.402','4.497') if n==25 else ('1.9476','2.001')
        assert Q(l)<d.l<=d.h<Q(r)
        assert all((band(t[h])-band(t[k])).l>Q('1.63') for k in team-H)
    assert all(msg==msgs[0] for msg in msgs)
    t[e],t[n] = ende(*msgs[0],ETA),ende(*msgs[-1],mal(-1,ETA))
    w[e]=w[n]={0:W/2}
    mitte = mal(Q(1,2),plus(t[e],t[n]))
    assert mitte == ende(*msgs[0],{})
    fehler = norm(sub(mitte,altzeit))
    assert fehler<Q('5.87e-24')
    alle_zeilen(m,s,e,c,t,w,p)
    print(m,'N',n,'Zeitabstand ×10⁶',d.ints(10**6),
          'Abweichung vom Endpolynom ×10³⁰ ≤',-(-fehler*10**30//1),flush=True)


if __name__=='__main__':
    for n in (25,26):
        daten = struktur(n)
        for m in 'LBU':
            pruefe(m,n,*daten)
    print('PASS | 6 Quader, alle Spreizungen, J der Hauptkinder identisch null')
