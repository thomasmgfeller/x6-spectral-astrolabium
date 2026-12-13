"""Endliche Fenster, lokale Grenzkontakte und durchgehende positive Linien."""
from fractions import Fraction as F
from itertools import combinations

EARLY = frozenset(range(4))
LATE = frozenset(range(7,11))
WINDOW = F(15,32), F(17,32)


def pfade(links, positiv):
    children = {i:sorted(j for a,j in links if a==i and j in positiv and j not in EARLY)
                for i in positiv}
    def extend(path):
        if path[-1] in LATE:
            if len(path)>2:
                yield path
            return
        for j in children[path[-1]]:
            yield from extend(path+(j,))
    return sorted(p for i in sorted(EARLY & positiv) for p in extend((i,)))


def vier_marken(points, edges, clock):
    """Exakte Kandidatenbreite und kleinste Halbfenster für vier raumartige Schnittmarken."""
    def abstand(point):
        a,b=(F(t)-F(1,2) for t in clock[point])
        return (max(a,-b,F(0)),max(abs(a),abs(b)))
    antic=[q for k in range(len(points)+1) for q in combinations(sorted(points),k)
           if all((i,j) not in edges and (j,i) not in edges for i,j in combinations(q,2))]
    four=[(max(abstand(i)[0] for i in q),max(abstand(i)[1] for i in q),q) for q in antic if len(q)==4]
    return dict(maximale_Antikette=max(map(len,antic)),Vierergruppen=len(four),
                kleinstes_Halbfenster=[str(min(row[j] for row in four)) for j in (0,1)] if four else None,
                Beispiel=min(four,key=lambda r:r[1])[2] if four else None,
                maximale_Zahl_im_Prueffenster=max(len(q) for q in antic if all(abstand(i)[1]<=F(1,32) for i in q)))


def analyse(rel, clock, weights):
    n=len(clock)
    edges=set(map(tuple,rel))
    assert all(i!=j for i,j in edges)
    assert all((i,k) in edges for i,j in edges for h,k in edges if j==h)
    nodes=set(range(n))
    inner=nodes-EARLY-LATE
    hasse={(i,j) for i,j in edges if not any((i,k) in edges and (k,j) in edges for k in nodes)}
    pos={i for i,(l,h) in enumerate(weights) if F(l)>0}
    zero={i for i,(l,h) in enumerate(weights) if F(l)==F(h)==0}
    assert pos|zero==nodes and not pos&zero
    window=set()
    for i in inner:
        l,h=map(F,clock[i])
        if WINDOW[0]<=l<=h<=WINDOW[1]:window.add(i)
        else:assert h<WINDOW[0] or l>WINDOW[1]
    candidates=window&pos
    contacts=[]
    radar={}
    for m in sorted(candidates):
        for z in sorted(window&zero):
            if (m,z) in edges or (z,m) in edges:continue
            past=sorted(i for i in pos if (i,m) in edges and (i,z) in edges)
            future=sorted(i for i in pos if (m,i) in edges and (z,i) in edges)
            if past and future:
                contacts.append(dict(Marke=m,Nullereignis=z,Vergangenheit=past,Zukunft=future))
        before=sorted(i for i in inner&zero if (i,m) in edges)
        after=sorted(i for i in inner&zero if (m,i) in edges)
        # Für den stationären Hinaus- und Rückweg zählen hier lediglich notwendige Ordnungsfolgen.
        radar[str(m)]=dict(leer_vorher=before,leer_nachher=after,
                           alle_Nachfolger=sorted(i for i in nodes if (m,i) in edges),
                           zwei_verschiedene_je_Seite=len(before)>=2 and len(after)>=2)
    paths=pfade(hasse,pos)
    assert paths
    def bounds(marks):
        hit=[p for p in paths if set(p)&marks]
        miss=[p for p in paths if not set(p)&marks]
        return dict(Pfade_mit_Treffer=len(hit),Anteil=[int(not miss),int(bool(hit))],
                    Weg_mit=list(hit[0]) if hit else None,Weg_ohne=list(miss[0]) if miss else None)
    # Nachprüfung des neu beobachteten Nullbefunds bei drei zulässigen Kantenvorschriften.
    positive_edges = {(i,j) for i,j in edges if i in pos and j in pos}
    induced = {(i,j) for i,j in positive_edges if not any((i,k) in positive_edges and (k,j) in positive_edges for k in pos)}
    relaxed = {}
    for name,graph in [('Hasse_nach_Entfernen_der_Nullereignisse',induced),('alle_positiven_kausalen_Paare',positive_edges)]:
        alt=pfade(graph,pos)
        witnesses=[p for p in alt if candidates & set(p)]
        missed=[p for p in alt if not candidates & set(p)]
        def skipped(path):
            return sum((a,b) not in hasse for a,b in zip(path,path[1:]))
        best=min(witnesses,key=lambda p:(skipped(p),len(p),p)) if witnesses else None
        contactset={c['Marke'] for c in contacts}
        contactpaths=[p for p in alt if contactset & set(p)]
        relaxed[name]=dict(Pfade=len(alt),Treffer=len(witnesses),
            nach_Marke={str(i):sum(i in p for p in alt) for i in sorted(candidates)},
            Kontakttreffer=len(contactpaths),Kontaktbeispiel=(min(contactpaths,key=lambda p:(skipped(p),len(p),p)) if contactpaths else None),
            Spanne=[int(not missed),int(bool(witnesses))],Beispiel=best,
            minimale_Anzahl_Nicht_Hasse_Schritte=skipped(best) if best else None,
            offene_Intervalle_des_Beispiels=[dict(Kante=[a,b],dazwischen=sorted(k for k in nodes if (a,k) in edges and (k,b) in edges)) for a,b in zip(best,best[1:]) if (a,b) not in hasse] if best else [])
    marktest={
        'alle_positiven_Innenereignisse':vier_marken(pos&inner,edges,clock),
        'auf_positiven_Hassepfaden':vier_marken(set().union(*map(set,paths))&inner,edges,clock),
        'nach_Entfernen_der_Nullereignisse':vier_marken(set().union(*map(set,pfade(induced,pos)))&inner,edges,clock)}
    return dict(Vier_Marken=marktest,Kantenvarianten=relaxed,Ereignisse=n,Relationen=len(edges),Hasse_Links=len(hasse),positive_Pfade=len(paths),
                positive_Fensterereignisse=sorted(candidates),leere_Fensterereignisse=sorted(window&zero),
                Kontakte=contacts,Echobedingung=radar,alle_Fenstermarken=bounds(candidates),
                Kontaktmarken=bounds({x['Marke'] for x in contacts}),
                einzelne_Marken={str(i):bounds({i}) for i in sorted(candidates)})


def auswerten(n22,n23):
    rel=n22['relation']
    rel23=rel+[[i,22] for i in n23['Vergangenheit_22']]+[[22,j] for j in n23['Zukunft_22']]
    out={}
    for side in ('heavy','light'):
        r=n22[side]
        out['N22/'+side]=analyse(rel,r['normalized_clocks'],r['weight_box'])
        assert out['N22/'+side]['positive_Fensterereignisse']==r['positive_in_window']
        assert [(x['Marke'],x['Nullereignis']) for x in out['N22/'+side]['Kontakte']]==[tuple(x['pair']) for x in r['contacts']]
        for scope in ('Zwei_Links_Nennpunkt','Zwei_Links_Parameterrechteck'):
            r=n23['Randpraeparationen'][side][scope]
            v=analyse(rel23,r['normierte_Uhren'],r['Gewichte'])
            assert sorted(v['leere_Fensterereignisse']+v['positive_Fensterereignisse'])==r['Uhrfenster_Ereignisse']
            out['N23/'+side+'/'+scope]=v
    return out
