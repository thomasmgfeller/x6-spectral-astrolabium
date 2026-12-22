# SPDX-License-Identifier: Apache-2.0
"""Drei Reaktionssummen vor dem Endpaar. Nur exakte Arithmetik.
Die Uhrenschranken werden aus der unveränderten I1.8-Referenz übernommen.
"""
import sys
from collections import Counter
from fractions import Fraction as Q
from hashlib import sha256
from itertools import combinations, combinations_with_replacement as paare
from pathlib import Path
if not __debug__:
    raise SystemExit("Ohne -O ausführen.")
REF = Path(__file__).resolve().parent/"ref"
assert sha256((REF/"starre.py").read_bytes()).hexdigest()=="5657b1b7f6a20b65352d3a116522d6fb51acf717160d34e9bbb5b4a44c93dcff"
sys.path.insert(0,str(REF))
from starre import daten,zeiten,I,W,R,S

# Lineare Formen in den Uhren. Gleiche Terme vor jeder Einschliessung sammeln.
def L(*args):
    v=Counter()
    for k,p in args:
        if type(p) is int:
            v[p]+=k
        else:
            for i,c in p.items():
                v[i]+=k*c
    return {i:c for i,c in v.items() if c}

def minus(a,b):
    return L((1,a),(-1,b))

def unten(z,t):
    return sum(c*(t[i].l if c>0 else t[i].h) for i,c in z.items())

def dot(x,y):
    return sum(r*s for r,s in zip(x,y,strict=True))

def kreuz(x,y):
    a,b,c=x
    d,e,f=y
    return b*f-c*e,c*d-a*f,a*e-b*d

def einheit(n):
    if n==25:
        return (6,21,23),L((Q(9,10),23),(-Q(9,10),21))
    return (13,11,21),L((Q(1,2),13),(-Q(1,2),11))

def trennung(S0,T,b,t,K,P,Q0):
    """Ganzzahlige Prüfzeugen für das gesamte Paar, beide Anteile und Zeiten frei."""
    a,j=P
    c,k=Q0
    # Vektor im Skalarprodukt mit U(P) bzw. U(Q).
    def produkt(w,a,j):
        v=L((dot(w,a),j),(-dot(w,b),T))
        return L((1,v),*((x*(r-s),i) for x,r,s,i in zip(w,b,a,S0,strict=True)))
    for x,y in combinations((a,c,b,(1,0,0),(0,1,0),(0,0,1)),2):
        z=kreuz(x,y)
        if not any(z):
            continue
        for w in (z,tuple(-v for v in z)):
            if dot(w,a)<0 or dot(w,c)<0:
                continue
            u=produkt(w,a,j)
            v=produkt(w,c,k)
            if unten(u,t)<0 or unten(v,t)<0:
                continue
            rest=L((1,u),(1,v),(-sum(map(abs,w)),K))
            if unten(rest,t)>=0:
                return w
    raise AssertionError((S0,P,Q0))

def entscheidung(n):
    C,P,sp,Z=daten(n)
    t=zeiten(n)
    T=n-1
    S0,K=einheit(n)
    assert unten(K,t) > (Q("1.10299") if n==25 else Q(".03936"))
    assert all(t[i].h<t[T].l for i in S0)
    def spalte(J):
        return tuple(sp[J][i] for i in S0)
    b=spalte(Z)
    assert b==((-9,-9,1) if n==25 else (1,1,16))
    rand=tuple(tuple(sp[P[j]][i] for j in (8,9,10)) for i in S0)
    assert rand==(((0,0,0),)*3 if n==25 else ((16,-8,0),(-8,0,0),(0,0,0)))
    def klasse(J):
        j=max((i for i in S0 if i in J),key=lambda i:t[i].l,default=0)
        assert all(t[i].h<t[j].l for i in S0 if i in J and j!=i)
        assert j or not any(spalte(J))
        return spalte(J),j
    klassen=Counter(map(klasse,sp))
    def richtig(k):
        return k[0]==b if n==25 else k[0][:2]==(1,1)
    for J in sp:
        if richtig(klasse(J)):
            if n==25:
                assert (13 not in J and C<=J)
            else:
                assert all(i in J and all(i not in P[j] for j in J) for i in (11,13))
        for i in S0:
            assert (sp[J][i]==1)==(i in J and all(i not in P[j] for j in J))
    def verbleibt(x,y):
        return richtig(x) and richtig(y) and (n==25 or 16 in (x[0][2],y[0][2]))
    geprueft=aus=alle=0
    for x,y in paare(sorted(klassen),2):
        a=klassen[x]
        m=a*(a+1)//2 if x==y else a*klassen[y]
        alle+=m
        if verbleibt(x,y):
            continue
        trennung(S0,T,b,t,K,x,y)
        geprueft+=1
        aus+=m
    assert (len(klassen),geprueft,alle,alle-aus)==(
        (15,119,102378,10) if n==25 else (37,699,119316,63))
    rest=[J for J in sp if richtig(klasse(J))]
    if n==25:
        assert set(rest)=={Z,Z|{11},Z|{18},Z|{11,18}}
    else:
        assert Counter(sp[J][21] for J in rest)=={0:24,1:2,-9:4,16:2}
    # Bei exakten Endbeiträgen und alten Stammuhren. Gleiche Teilung als Zeuge.
    exakt=0
    for A,B in paare(rest,2):
        if not verbleibt(klasse(A),klasse(B)):
            continue
        u=v=T
        if n==26:
            if sp[A][21]!=16:
                A,B=B,A
            assert sp[A][21]==16
            if sp[B][21]!=16:
                # Beide direkten Eltern 11 und 13 erzwingen den alten Zeitmittelwert.
                # Daher muss (c_B-16)(tau_B-t21) verschwinden.
                if 21 in B:
                    continue
                u=L((2,T),(-1,21))
                v=21
        for J,w in ((A,u),(B,v)):
            assert all(unten(minus(w,j),t)>0 for j in J if not any(j in P[h] for h in J))
        for i in S0:
            assert not L((sp[A][i],minus(u,i)),(sp[B][i],minus(v,i)),(-2*sp[Z][i],minus(T,i)))
        exakt+=1
    assert exakt==(10 if n==25 else 51)
    print(f"N{n} | Zeilen {S0}, {len(klassen)} Einzelklassen, {geprueft} Trennungen,"
          f" {aus} von {alle} ausgeschlossen, {alle-aus} verbleiben."
          f" Bei exakten Endbeiträgen und alten Stammuhren passen {exakt}.")
    return alle

def abstand(n):
    """Scharfe Gleichheit für p=1/2, symbolisch in allen Referenzzeiten."""
    C,P,sp,Z=daten(n)
    T=n-1
    S0,K=einheit(n)
    t=zeiten(n).copy()
    if n==25:
        A=Z
        B=P[13]|{13}
        v=minus(23,K)
        u=L((2,T),(-1,v))
        soll=({},K,K)
    else:
        A=Z-{11,13}
        B=P[11]|P[13]|{11,13}
        u=L((2,T),(-1,21))
        v=L((2,T),(-Q(1,2),11),(-Q(1,2),13))
        soll=(K,L((-1,K)),{})
    for J,w in ((A,u),(B,v)):
        assert J in sp
        assert all(unten(minus(w,j),t)>0 for j in J if not any(j in P[h]for h in J))
    assert (13 in B and sp[B][13]==1) if n==25 else 13 not in A
    for i,h in zip(S0,soll,strict=True):
        z=L((sp[A][i],minus(u,i)),(sp[B][i],minus(v,i)),(-2*sp[Z][i],minus(T,i)))
        assert z==h
    print(f"N{n} | Scharfe Grenze erreicht, halbe Teilung, falsches Direktbit.")

def zweier(n):
    """Für jede Auswahl zweier vorgeschriebener Zeilen ein Gegenzeuge.
    Alte Stammfelder unverändert. Ausschliesslich die ausgewählten Zeilen geprüft.
    """
    C,P,sp,Z=daten(n)
    T=n-1
    t=zeiten(n).copy()
    t.update({0:I(0),1:I(1),2:I(2+Q(32,S))})
    b=sp[Z]
    def ideal(i):
        return P[i]|{i}
    def doppelt(j):
        return L((2,T),(-1,j))
    def uhr(i,r):
        return L((r,T),(1-r,i))
    def zulaessig(J,v):
        # Sobald 10 vorkommt, genügt t10 als Obergrenze seiner Vorgänger.
        assert J in sp
        for k in J:
            if not any(k in P[j] for j in J):
                assert unten(minus(v,k),t)>0
    # Erste Wahl bei zwei passenden Koeffizienten. Die alten Uhren genügen.
    kandidaten=[J for J in sp if (sp[J][13]==1 if n==25 else 13 not in J)
                and not J.intersection((8,9,10))]
    assert all(t[k].h<t[T].l for J in kandidaten for k in J)
    faelle=Counter()
    rows=[i for i in range(T) if i not in (8,9,10)]
    for i,j in combinations(rows,2):
        R0={i,j}
        W0=next((J for J in kandidaten if all(sp[J][k]==b[k] for k in R0)),None)
        if W0 is not None:
            A=B=W0
            u=v=T
            name="gleiche Spalte im Zeilenpaar"
        elif n==25 and 13 in R0:
            k,=R0-{13}
            B=ideal(10)
            assert 7 in P[10] and 9 in P[10]
            # Lokales Symbol 99 ist die positive Konstante 1.
            # t9<t10. Nur in diesen Zeugen werden alte offene Uhren gebraucht.
            if k==7:
                A=ideal(9)
                u=L((1,10),(1,99))
                v=L((2,u),(-1,7))
                assert minus(v,10)=={10:1,99:2,7:-1}
                assert minus(u,10)=={99:1}
            else:
                A=Z
                u=doppelt(k)
                v=L((1,10),(1,99))
                assert minus(v,10)=={99:1}
                zulaessig(A,u)
            name="N25 über die offenen Ausgänge"
        elif n==25:
            k,=R0-{4,5,6}
            A=ideal(13)
            u=k
            B=Z
            v=doppelt(k)
            name="N25 nur ein Ende mit 13"
        elif 13 in R0:
            k,=R0-{13}
            u=doppelt(13)
            if not b[k]:
                A=Z
                B=frozenset()
                v=T
            elif k==6:
                A=ideal(13)
                B=ideal(6)
                v=L((-16,minus(T,6)),(9,minus(u,6)),(1,6))
            else:
                A=ideal(13)
                B=Z-{13}
                v=doppelt(k)
            name="N26 mit Zeile 13"
        else:
            k,=R0-{11,12}
            A=ideal(11) if 11 in R0 else frozenset()
            u=doppelt(11)
            if k==6:
                B=ideal(23)
                v=uhr(k,Q(16,9))
            else:
                assert k in (4,5) and 11 in R0
                B=ideal(k)
                v=L((9,minus(u,k)),(1,k))
            name="N26 ohne Zeile 13"
        if not (n==25 and 13 in R0 and W0 is None):
            zulaessig(A,u)
            zulaessig(B,v)
        assert A in sp and B in sp
        assert (13 in A or 13 in B) if n==25 else (13 not in A or 13 not in B)
        if n==25 and 13 not in R0:
            assert sp[A][13]==1 or sp[B][13]==1
        for k in R0:
            assert not L((sp[A][k],minus(u,k)),(sp[B][k],minus(v,k)),(-2*b[k],minus(T,k)))
        faelle[name]+=1
    assert sum(faelle.values())==len(rows)*(len(rows)-1)//2
    assert faelle["gleiche Spalte im Zeilenpaar"]==(178 if n==25 else 206)
    print(f"N{n} | {sum(faelle.values())} Zweierwahlen mit exaktem Gegenzeugen.",dict(faelle))

def direkt():
    """Schwächere Frage für N25. Wann ist nur der direkte Link ausgeschlossen?"""
    C,P,sp,Z=daten(25)
    t=zeiten(25).copy()
    t.update({0:I(0),1:I(1),2:I(2+Q(32,S))})
    T=24
    assert (sp[Z][13],sp[Z][14])==(0,0)
    assert {(c[13],c[14]) for c in sp.values()}=={
        (1,0),(-9,1),(16,-9),(-8,16),(0,-8),(0,0)}
    A,B=P[13]|{13},P[14]|{14}
    u=L((1,13),(9,minus(T,13)))
    assert unten(minus(u,13),t)>0 and unten(minus(T,14),t)>0
    assert sp[A][13]==1 and sp[B][13]==-9
    assert not L((1,minus(u,13)),(-9,minus(T,13)))
    # Zeile 13 und eine beliebige zweite Zeile. Symbol 99 bezeichnet hier δ>0.
    u=L((1,13),(1,99))
    for k in range(T):
        if k in (8,9,10,13):
            continue
        assert sp[A][k] in (0,sp[Z][k])
        v=L((2,T),(-1,u if sp[A][k] else k))
        assert t[k].h<t[T].l and t[13].h<t[T].l
        assert not L((sp[A][k],minus(u,k)),(sp[Z][k],minus(v,k)),(-2*sp[Z][k],minus(T,k)))
        assert L((sp[A][13],minus(u,13)),(sp[Z][13],minus(v,13)))=={99:1}
    print("N25 | Zeilen 13, 14 entscheiden das Direktbit exakt."
          " Jede Zweierwahl hat ohne Mindestabstand Gegenzeugen mit beliebig kleinem Fehler.")

def haupt():
    assert sum(entscheidung(n) for n in (25,26))==221694
    for n in (25,26):
        abstand(n)
        zweier(n)
    direkt()
    assert 2*R/W==Q('1.4680064e-14')
    print("PASS | Drei ausgewählte Stammreaktionen je Zweig und zwei Uhrendifferenzen."
          " Keine Annahme über Endzeiten ausser strikter Ordnung.")

if __name__=="__main__":
    haupt()
