"""Schnittladungen, positive Flussbedingung und einmaliger Modelltransfer."""
from fractions import Fraction as F
from intervalle import box, band

FRUEH = (0,1,2,3)
SPAET = (7,8,9,10)
KRAGEN = FRUEH + SPAET
GERAET = {(15,16), (16,18), (17,18), (18,7)}


def kern(relation, n, breite=0):
    rel = set(map(tuple, relation))
    assert all(i!=j for i,j in rel)
    assert all((i,k) in rel for i,j in rel for h,k in rel if j==h)
    assert all(i in FRUEH for i,j in rel if j in FRUEH)
    result = {}
    for i,j in sorted(rel):
        h = sum((i,k) in rel and (k,j) in rel for k in range(n))
        coeff = box((1,-9,16,-8,0)[min(h,4)] - F((i,j) in GERAET,10**11))
        if n==23 and (i,j) in {(22,21),(22,7)}:
            center = F(100) if j==21 else F(-89,8)
            coeff += box((center-breite,center+breite))
        result[i,j] = coeff
    return result


def ideale(n, edges):
    pred = [sum(1<<i for i,j in edges if j==v) for v in range(n)]
    order = sorted(range(n),key=lambda i:(pred[i].bit_count(),i))
    out = [0]
    for v in order:
        out += [mask | (1<<v) for mask in out if not pred[v] & ~mask]
    assert len(out)==len(set(out)) and (1<<n)-1 in out
    return out


def beobachte(y, w, edges):
    terms = {(i,j): -v*w[j]*(y[j]-y[i]) for (i,j),v in edges.items()}
    q = sum((f for (i,j),f in terms.items() if i in FRUEH and j not in FRUEH),box(0))
    b = sum((w[i] for i in range(len(y)) if i not in KRAGEN),box(0))/(y[7]-y[3])
    return q,b,terms


def flusstest(n, edges, terms):
    # d=Ausgang minus Eingang. Die freien inneren Bilanzen sind am zertifizierten Sattel null.
    d = [box(0) for _ in range(n)]
    for (i,j),f in terms.items():
        d[i] += f
        d[j] -= f
    for i in range(n):
        if i not in KRAGEN:
            assert d[i].lo <= 0 <= d[i].hi
            d[i] = box(0)
    cuts = ideale(n,edges)
    worst, mask_worst = None, None
    neg = und = 0
    for mask in cuts:
        inside = lambda i: bool(mask & (1<<i))
        direct = sum((f for (i,j),f in terms.items() if inside(i) and not inside(j)),box(0))
        by_nodes = sum((d[i] for i in KRAGEN if inside(i)),box(0))
        by_complement = -sum((d[i] for i in KRAGEN if not inside(i)),box(0))
        lo = max(by_nodes.lo,direct.lo,by_complement.lo)
        hi = min(by_nodes.hi,direct.hi,by_complement.hi)
        assert lo<=hi
        neg += int(hi<0)
        und += int(lo<0<=hi)
        if worst is None or hi<worst.hi:
            worst,mask_worst = box((lo,hi)),mask
    return dict(Ideale=len(cuts),sicher_negativ=neg,Vorzeichen_offen=und,
                niedrigste_gesicherte_Obergrenze=worst.data(),
                zugehoeriges_Ideal=[i for i in range(n) if mask_worst & (1<<i)],
                Urteil="AUSGESCHLOSSEN" if neg else "OFFEN" if und else "EXISTENZ_FUER_LOKALE_BILANZEN")


def randvarianten(n, edges, terms, w, q):
    """Nachanalyse: Subtraktion interner Kragenströme und vollständige Kragenaggregation."""
    innen = lambda e: all(v in FRUEH for v in e) or all(v in SPAET for v in e)
    rest = {e:v for e,v in edges.items() if not innen(e)}
    probe = flusstest(n,rest,{e:terms[e] for e in rest})
    # Ein positiver Pfad genügt für die grobe Bilanz (früh +Q, spät -Q, innen null).
    # Nur positiv besetzte Ereignisse und Hasse-Links der ursprünglichen Gesamtordnung.
    links = {(i,j) for i,j in edges if not any((i,k) in edges and (k,j) in edges for k in range(n))}
    paths = [(i,) for i in FRUEH if w[i].lo>0]
    while paths:
        successes = [p for p in paths if len(p)>=3 and p[-1] in SPAET]
        if successes:
            path = min(successes)
            break
        paths = [p+(j,) for p in paths for i,j in sorted(links)
                 if i==p[-1] and i not in SPAET and j not in FRUEH and w[j].lo>0]
    else:
        raise AssertionError("Kein positiver Innenpfad zwischen den Kragen")
    assert q.lo>0 and any(v not in KRAGEN for v in path)
    return {'ohne_krageninterne_Kanten':probe,'zusammengefasste_Kragen':{
            'positiver_Hassepfad':list(path),'Pfadfluss':q.data(),'alle_inneren_Nettobilanzen':'0'}}


def beste_gemeinsame_verstaerkung(tests, qr, br):
    """Scharfe relative Minimaxabweichung aus den Endantworten (rationale Einschliessung)."""
    ergebnis={}
    for leser,ref in [('Q',qr),('B',br)]:
        by_name={'N22/leichte_Eichpraeparation':ref/F(1,4)}
        for name,row in tests.items():
            if 'Parameterrechteck' in name:continue
            by_name[name]=box(row['roh_'+leser])/F(row['Ziel_nominell'])
        lo=box((min(x.lo for x in by_name.values()),min(x.hi for x in by_name.values())))
        hi=box((max(x.lo for x in by_name.values()),max(x.hi for x in by_name.values())))
        # Fehler ist monoton steigend im Maximum und fallend im Minimum.
        f=lambda high,low:(high-low)/(high+low)
        error=box((f(hi.lo,lo.hi),f(hi.hi,lo.lo)))
        gain=box(2)/(lo+hi)
        ergebnis[leser]=dict(optimale_Verstaerkung=gain.data(),relativer_Minimaxfehler=error.data(),
                Minimum_Beispiel=min(by_name,key=lambda k:by_name[k].hi),
                Maximum_Beispiel=max(by_name,key=lambda k:by_name[k].lo))
    return ergebnis


def auswerten(pair, n22, n23):
    yref = list(map(box,pair['light']['clock_box']))
    wref = list(map(box,pair['light']['weight_box']))
    edges22 = kern(pair['relation'],22)
    qr,br,terms = beobachte(yref,wref,edges22)
    assert qr.lo>0 and br.lo>0
    gq,gb = box(F(1,4))/qr,box(F(1,4))/br
    tests, cuts, varianten = {},{},{}
    cuts['N22/leichte_Eichpraeparation']=flusstest(22,edges22,terms)
    varianten['N22/leicht']=randvarianten(22,edges22,terms,wref,qr)
    for row in n22['cases']:
        if row['name']!='Referenz' and row['mode']!='einzeln':
            continue
        y,w = [list(map(box,row[k])) for k in ('y','w')]
        q,b,t = beobachte(y,w,edges22)
        for calc,key in ((q,'Q'),(b,'B')):
            source = box(row[key])
            assert max(calc.lo,source.lo)<=min(calc.hi,source.hi)
        tag = 'N22/'+row['name']
        cuts[tag]=flusstest(22,edges22,t)
        if row['name']=='Referenz':varianten[tag]=randvarianten(22,edges22,t,w,q)
        for scale,target in ((F(1,4),F(1)),(F(1),F(4))):
            tests[tag+'/'+str(target)] = transfer(y,w,edges22,scale,target,gq,gb)
    rel23 = pair['relation'] + [[i,22] for i in n23['Vergangenheit_22']] + [[22,j] for j in n23['Zukunft_22']]
    assert n23['Zusatzkoeffizienten']=={'eta':'-89/8','lambda':'100'}
    for side, variants in n23['Randpraeparationen'].items():
        for key in ('Zwei_Links_Nennpunkt','Zwei_Links_Parameterrechteck'):
            row = variants[key]
            width = F(0) if key.endswith('Nennpunkt') else F(row['Gebiet_plus_minus'])
            edges = kern(rel23,23,width)
            y,w = [list(map(box,row[k])) for k in ('rohe_Uhren','Gewichte')]
            assert len(y)==len(w)==23
            tag='N23/'+side+'/'+key
            q,_,t=beobachte(y,w,edges)
            cuts[tag]=flusstest(23,edges,t)
            if not width:varianten[tag]=randvarianten(23,edges,t,w,q)
            doses = [(F(1),F(1,4))] if side=='light' else [(F(1,4),F(1)),(F(1),F(4))]
            for scale,target in doses:
                tests[tag+'/'+str(target)] = transfer(y,w,edges,scale,target,gq,gb)
    return dict(Referenz_Q=qr.data(),Referenz_B=br.data(),Verstaerkung_Q=gq.data(),
                Verstaerkung_B=gb.data(),Schnitte=cuts,Transfer=tests,
                Randvarianten=varianten, Minimax=beste_gemeinsame_verstaerkung(tests,qr,br))


def transfer(y,w,edges,scale,target,gq,gb):
    """target wird erst beim Bewerten der beiden Ausgaben verwendet."""
    scaled=[v if i in FRUEH else scale*v for i,v in enumerate(w)]
    q,b,_=beobachte(y,scaled,edges)
    q0,b0,_=beobachte(y,w,edges)
    assert q==q0*scale and b==b0*scale
    # In jeder freien Bilanz skaliert jedes inzidente Empfängergewicht.
    assert all(j not in FRUEH for i,j in edges if i not in KRAGEN or j not in KRAGEN)
    mq,mb=gq*q,gb*b
    return dict(Dosis=str(scale),Ziel_nominell=str(target),M_Q=mq.data(),M_B=mb.data(),roh_Q=q.data(),roh_B=b.data(),
                Band_Q=band(mq,target),Band_B=band(mb,target))
