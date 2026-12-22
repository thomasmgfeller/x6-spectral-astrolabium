# SPDX-License-Identifier: Apache-2.0
"""I1.6. Gewichte an 4, 5 und 6. Python 3.12 mit Standardbibliothek.

Der Referenzlauf I1.5 liefert die globale Eindeutigkeit mit dem Sekantensatz
und die Erschöpfung der Varianten. Hier werden die 15 benötigten Boxen neu
aufgebaut. Dezimalgrenzen in den Tests sind exakte rationale Zahlen.
"""
from pathlib import Path
from math import ceil
from itertools import permutations
import sys

if not __debug__:
    raise RuntimeError("Bitte ohne Optimierungsoption starten.")
sys.path.insert(0, str(Path(__file__).resolve().parent/'ref'))
from boxen import aufbau15
from ordnung import (Q, GRENZEN, C, M, relation, kopplung, sym, sub, Poly, lo,
                     hi, transform, iteration)
from nachweis import diff, betrag, tangente
from intervalle import I
import sekanten

# Zusatz in N26, Hülle der Nullstelle über a,W sowie engeres Intervall
# für den Referenzschnitt a=0, W=2049. Alle Grenzen werden nachgeprüft.
NULLEN = {
    ():       ('1940.5367','1940.5378','1940.53724084','1940.53724086'),
    (13,):    ('1940.5367','1940.5378','1940.53725588','1940.53725590'),
    (11,):    ('1940.5473','1940.5486','1940.54788743','1940.54788745'),
    (11, 13): ('1940.5641','1940.5656','1940.56473188','1940.56473190'),
}
GRENZEN25 = {'L':'.01246','B':'.00189','U':'.06154'}
GRENZEN26 = {'B':'.03071','U':'.00302'}


def struktur(n, zusatz, E, t, r):
    trio = (4, 5, 6)
    basis, kanten = relation(n, M)
    assert E == basis | {(i, n-1) for i in zusatz}
    assert zusatz in sekanten.varianten(n)
    # Zwei Berechnungen der letzten Kopplungsspalte.
    c = {(i, j): Q(h, C) for i, j, h in kanten}
    for i, h in kopplung(n, zusatz).items():
        c[i, n-1] = c.get((i, n-1), 0) + h
    spalten = sekanten.endgraph(n, zusatz)[0]
    assert all(c.get((i,j), 0) == spalten[j].get(i, 0) for i,j in E)
    past = {j: {i for i, k in E if k == j} for j in range(n)}
    assert {j for j in past if past[j] == {0, 1, 2, 3}} == set(trio)
    prefix = set(range(7))
    lokal = {(i,j) for i,j in E if i in prefix and j in prefix}
    for perm in permutations(trio):
        p = dict(enumerate(range(n)))
        p.update(zip(trio, perm))
        assert {(p[i], p[j]) for i,j in lokal} == lokal
        assert all(c.get((p[i],p[j]),0) == c.get((i,j),0) for i,j in lokal)
        # In der vollständigen Ordnung sind nur 4 und 5 austauschbar.
        assert ({(p[i],p[j]) for i,j in E} == E) == (p[6] == 6)
    assert all(spalten[j] == {0:-8, 1:16, 2:-9, 3:1} for j in trio)
    assert all(c.get((4,j), 0) == c.get((5,j), 0) for j in range(n))
    # Der quadratische Term in F verschwindet. F' = 2 G und G ist negativ.
    assert sum(spalten[4].values()) == 0
    g = -sum(h*t[i] for i,h in spalten[4].items())
    assert Q('1.1665') < lo(-g,r) <= hi(-g,r) < Q('1.1666')
    # Ein rein strukturelles Rollenmerkmal der späteren Ordnung.
    links = E - {(i,k) for i,j in E for h,k in E if j == h}
    eltern = {j: {i for i, k in links if k == j} for j in range(n)}
    for i in trio:
        kinder = [j for j in range(n) if i in eltern[j]]
        assert sorted(len(eltern[j]) for j in kinder) == [2, 3] + [4]*(n-24)
        paar = [j for j in kinder if len(eltern[j] & set(trio)) == 2]
        assert paar == ([11] if i in (4,5) else [])


def norm(typ, D):
    l,h = GRENZEN[typ]
    return (2*D-l-h)/(h-l)


def zulaessig(typ, zusatz, t, w, E, r):
    # D=1941 ist immer zulässig. Für L mit Zusatz 13 wird zusätzlich die
    # ganze Umgebung [1940,1941] der vier Gleichheitsstellen eingeschlossen.
    d0 = Q(1940) if typ == 'L' and zusatz == (13,) else Q(1941)
    d1 = Q(1941)
    u = norm(typ, (d1+d0+(d1-d0)*sym(-1))/2)
    assert -1 <= lo(u,[]) <= hi(u,[]) <= 1
    def positiv(f):
        assert lo(sub(f, {-1:u}), r) > 0
    for i,v in enumerate(w):
        if i in (15, 17, 20, 22):
            assert v == Poly()
        else:
            positiv(v)
            positiv(1-v)
    def nenner(i):
        return w[i] if i in (8,9,10) else Poly(1)
    for i,j in E:
        positiv(t[j]*nenner(i)-t[i]*nenner(j))


def nullstelle(zusatz, daten):
    T,r,q,_,_,free,_,_,w,_,_ = daten
    f = w[4]-w[6]
    l,h = GRENZEN['L']
    dx = [[diff(p,j) for j in range(len(T))] for p in T]
    vec = tangente(T,r,-1,Q(1),dx)
    # Ableitung des affinen Ursprungs plus die zweier Korrekturen.
    i,j = (free.index(26+k) for k in (4,6))
    assert f == f[()] + f[(-1,)]*sym(-1) + sym(i)-sym(j)
    df = (I(f[(-1,)])+I(*vec[i])-I(*vec[j]))*2/(h-l)
    assert Q('.0070498') < df.l <= df.h < Q('.0070503')
    a,b,c,d = map(Q, NULLEN[zusatz])
    assert 1940 < a < c < d < b < 1941
    for D,sign in ((a,-1),(b,1)):
        assert lo(sign*sub(f,{-1:norm('L',D)}),r) > 0
    for D,sign in ((c,-1),(d,1)):
        params = {-1:norm('L',D), -2:0, -3:0}
        v,e = iteration(T,r,q,params,steps=16,digits=46)
        ff = sub(f,{**params, **{k:x+sym(k) for k,x in enumerate(v)}})
        assert lo(sign*ff,e) > 0
    print('PASS L N26', zusatz, 'Nullstelle D, alle a,W und Referenz', NULLEN[zusatz])


def trennung(basis, zusatz):
    """Gleiche Parameter. Direkter Vergleich mit der Variante nur 13.

    Variante des Sekantenverfahrens in ref/vergleich.py, nun für w4-w6.
    Zwei getrennte absolute Fehlerboxen reichen für dieses enge Paar nicht.
    """
    _,r0,_,H0,b0,free0,_,_,_,z0,_ = basis
    T,r,_,H,b,free,_,_,_,z,_ = zusatz
    assert b0 == b and free0 == free
    m = len(T)
    verschiebung = {i:sym(i)+z0[i]-z[i] for i in range(m)}
    delta = [sub(p,verschiebung)-h for p,h in zip(H,H0,strict=True)]
    # Vier geänderte Reaktionszeilen. Der neue Vorfaktor wird durch eigene
    # Formalparameter in genau diesen Zeilen gewonnen.
    idx = [i for i,p in enumerate(delta) if p]
    assert len(idx) == 4
    B = transform([p+sym(-4-i) if delta[i] else p for i,p in enumerate(H)])
    assert [sub(p,{-4-i:0 for i in idx}) for p in B] == T
    rhs = [sum((p.get((-4-i,),Q())*delta[i] for i in idx),Poly()) for p in B]
    mitte = {i:(p+sym(i+m))/2 for i,p in verschiebung.items()}
    A = [[sub(diff(p,i),mitte) for i in range(m)] for p in T]
    R = r0+r
    g = [Poly({k:v for k,v in p.items() if k in ((),(-1,))}) for p in rhs]
    rest = [betrag(p-u+sum((a*x for a,x in zip(row,g,strict=True) if a),Poly()),R)
            for p,u,row in zip(rhs,g,A,strict=True)]
    N = 10**75
    E = [[ceil(betrag(p,R)*N) for p in row] for row in A]
    def dot(row,h):
        return sum(a*v for a,v in zip(row,h,strict=True))
    h = [0]*m
    for _ in range(35):
        h = [ceil(Q(101,100)*(v*N+Q(dot(row,h),N)))+1
             for v,row in zip(rest,E,strict=True)]
    assert all(v*N*N+dot(row,h) < u*N for v,row,u in zip(rest,E,h,strict=True))
    i,j = (free.index(26+k) for k in (4,6))
    fehler = Q(h[i]+h[j],N)
    assert Q('1.04e-7') < lo(g[j]-g[i],[])-fehler
    assert hi(g[j]-g[i],[])+fehler < Q('1.13e-7')
    assert Q('1.04e-7') > Q('.000014')*Q('.0070503')
    assert Q('1.13e-7') < Q('.000017')*Q('.0070498')
    print('PASS L N26, Abstand D nur 13 minus Basis strikt zwischen 0.000014 und 0.000017.')


def pruefe():
    for typ in 'LBU':
        eng = {}
        for n,zusatz in [(25,())]+[(26,a) for a in NULLEN]:
            daten = aufbau15(typ,2*n-51,zusatz)
            _,r,_,_,_,_,E,t,w,_,status = daten
            assert status == ('?' if n == 26 and zusatz == ((11,) if typ == 'U' else (13,)) else 'OK')
            struktur(n,zusatz,E,t,r)
            if status == '?':
                zulaessig(typ,zusatz,t,w,E,r)
            f = w[4]-w[6]
            sig = 2*n-51
            assert lo(sig*sub(f,{-1:norm(typ,Q(1941))}), r) > Q('.00306')
            if n == 26 and typ == 'L':
                nullstelle(zusatz,daten)
                if zusatz in ((),(13,)):
                    eng[zusatz] = daten
            else:
                grenze = (GRENZEN25 if n == 25 else GRENZEN26)[typ]
                assert lo(sig*f,r) > Q(grenze)
                print('PASS',typ,n,zusatz,'w4-w6 hat Vorzeichen',sig,'und Betrag >',grenze)
        if typ == 'L':
            trennung(eng[()],eng[(13,)])
    print('PASS 15 Boxen. D=1941 stets zulaessig, |w4-w6| > 0.00306, Minimalfehler > 0.00153.')


if __name__ == '__main__':
    pruefe()
