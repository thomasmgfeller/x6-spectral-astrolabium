# SPDX-License-Identifier: Apache-2.0
"""Unabhängige Ordnungsprüfung für X6-SCALE I1.18. Nur Python-Standardbibliothek."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from functools import cache
from math import factorial, prod
from itertools import permutations, product, chain

if not __debug__:
    raise SystemExit('Ohne Optimierung starten.')

def graph(n,enden=2):
    """Direkte Nachfolger des Stamms. 6 ist E. Die beiden Enden sind n−1 und n."""
    assert n in (25,26)
    kinder=tuple(range(23,n-1))
    ziel=tuple(range(n-1,n-1+enden))
    rein=ziel if n==26 else ()
    pp=(11,13,*kinder)
    nach=[(1,17,20),(2,22),(3,15),(4,5,6),pp,pp,(12,13,*kinder),
          (8,),(9,),(10,),(),(12,*rein),(14,),(14,*rein),(7,),(16,),
          (18,19),(18,22),(7,),(7,21),(18,22),kinder,(7,21)]
    nach.extend(ziel for j in kinder)
    nach.extend(() for j in ziel)
    return tuple(sum(1<<j for j in out) for out in nach)

def bits(m):
    while m:
        x=m&-m
        yield x.bit_length()-1
        m-=x

def rueckwaerts(out):
    """Zähle vom vollen Ideal durch Löschen eines jeweils maximalen Elements."""
    kanten={}
    @cache
    def f(I):
        if I==0:
            return (1,0,0,0,0)
        kanten[I]=[I^(1<<i) for i in bits(I) if not out[i]&I]
        assert kanten[I]
        total=frueh=0
        rang=[0,0,0]
        for A in kanten[I]:
            h,b,*r=f(A)
            total+=h
            if I^A==1<<6:  # E als letztes Element von I, seine Vorgänger im Wort sind A
                frueh+=h*int(bool(A&1<<11))
                rang[(A&0b110000).bit_count()]+=h
            else:
                frueh+=b
                for k in range(3):
                    rang[k]+=r[k]
        return total,frueh,*rang
    data=f((1<<len(out))-1)
    return data,kanten,sum(f(I)[0] for I in kanten)+1

def vertauscht(out):
    return tuple(sum(1<<i for i,x in enumerate(out) if x&1<<j) for j in range(len(out)))

def ordnung(out,kanten):
    """Transitive Hülle. Exakter Isomorphietest für die hier auftretenden Ideale."""
    post=list(out)
    for j in range(len(post)):
        for i in range(len(post)):
            if post[i]&1<<j:
                post[i]|=post[j]
    vor=vertauscht(post)
    assert all(not post[i]&vor[j] for i,v in enumerate(out) for j in bits(v))
    def signatur(I):
        # Alle Permutationen innerhalb einer invarianten Farbklasse berücksichtigen.
        gruppen=defaultdict(list)
        for j in bits(I):
            p,q=vor[j],post[j]&I
            gruppen[(p.bit_count(),q.bit_count(),
                tuple(sorted(vor[i].bit_count() for i in bits(p))),
                tuple(sorted((post[i]&I).bit_count() for i in bits(q))))].append(j)
        listen=[gruppen[k] for k in sorted(gruppen)]
        zwillinge=[g for g in listen if len({(vor[i],post[i]&I) for i in g})==1]
        faktor=prod(factorial(len(g)) for g in zwillinge)
        wahl=[(g,) if g in zwillinge else permutations(g) for g in listen]
        codes=Counter()
        for gruppierung in product(*wahl):
            reihe=list(chain.from_iterable(gruppierung))
            pos={v:i for i,v in enumerate(reihe)}
            code=tuple(sum(1<<pos[i] for i in bits(vor[j])) for j in reihe)
            codes[code]+=faktor
        c=min(codes)
        return c,codes[c],tuple(tuple(g) for g in zwillinge if len(g)>1)
    top=(1<<len(out))-1
    code,aut,paare=signatur(top)
    # Volle Ordnung. Die voneinander unabhängigen Zwillingsvertauschungen
    # erschöpfen hier die Automorphismengruppe.
    assert aut==prod(factorial(len(g)) for g in paare)
    gruppen=[sum(1<<i for i in g) for g in paare]
    orbits={(I&~sum(gruppen),tuple((I&x).bit_count() for x in gruppen))
            for I in [0,*kanten]}
    # Übergänge zwischen abstrakten Typen der induzierten Teilordnungen.
    form={0:()}
    a={():1}
    pfade={():1}
    gewicht={():1}
    for I,kleiner in sorted(kanten.items(),key=lambda item:item[0].bit_count()):
        c,g,_=signatur(I)
        form[I],a[c]=c,g
        if c in pfade:
            continue
        loesch=Counter(form[J] for J in kleiner)
        pfade[c]=sum(pfade[d] for d in loesch)
        # Wie viele verschiedene Vergangenheiten der neuen Geburt ergeben c?
        assert all((k*a[d])%g==0 for d,k in loesch.items())
        gewicht[c]=sum(gewicht[d]*(k*a[d]//g) for d,k in loesch.items())
    links=sum(v.bit_count() for v in out)
    rel=sum(v.bit_count() for v in post)
    frei=len(out)*(len(out)-1)//2-rel
    return aut,paare,len(orbits),len(pfade),pfade[code],gewicht[code],links,rel,frei

def terminwahl(kanten):
    """Jeweils gleichverteilt unter den im Zielgraphen verfügbaren Geburten."""
    a=defaultdict(list)
    for I,kleiner in kanten.items():
        for A in kleiner:
            a[A].append(I)
    @cache
    def p(A):
        if A&1<<6:
            return Q(0)
        if A&1<<11:
            return Q(1)
        return sum(p(I) for I in a[A])/len(a[A])
    return p(0)

def pruefe(n):
    out=graph(n)
    (L,F,a,b,c),kanten,prefix=rueckwaerts(out)
    N=len(out)
    V=len(kanten)+1
    K=sum(map(len,kanten.values()))
    tests=sum(I.bit_count() for I in kanten)
    assert (V,K,L,F,a,b,c)=={
       25:(506,1563,11713528128,2043797376,3223243584,3223243584,5267040960),
       26:(518,1591,55299285696,9487838496,15270482400,15270482400,24758320896)}[n]
    assert a==b==c-F and a+b+c==L
    for i,j,anz in [(11,6,F),(6,11,L-F)]:
        hilfe=list(out)
        hilfe[i]|=1<<j
        assert rueckwaerts(hilfe)[0][0]==anz
    aut,paare,bahnen,v,pfade,z,links,rel,frei=ordnung(out,kanten)
    assert z*aut==L
    p=terminwahl(kanten)
    assert p==Q(1,6)!=Q(F,L)
    print(f'N{n} | Knoten {N} | {N}! = {factorial(N)}')
    print('Links / Relationen / unvergleichbar',links,rel,frei)
    print('Ideale / Schritte / Kandidaten / Präfixe',V,K,tests,prefix)
    print('Folgen / 11 vor E / Ränge',L,F,a,b,c)
    print('Bruch / lokale Terminwahl / Zählerbits',Q(F,L),p,L.bit_length())
    print('Aut / Zwillinge / Idealbahnen',aut,paare,bahnen)
    print('Idealtypen / ungewichtete Typpfade / natürliche Beschriftungen',v,pfade,z)
    print('Transitive Perkolation p=1/2',z,'/ 2^',links+frei)
    eg,kg,_=rueckwaerts(graph(n,1))
    print('Mit nur einem Ende | Ideale / Folgen',len(kg)+1,eg[0])

if __name__=='__main__':
    for n in (25,26):
        pruefe(n)
