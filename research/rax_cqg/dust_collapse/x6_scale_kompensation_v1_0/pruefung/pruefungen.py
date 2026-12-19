# SPDX-License-Identifier: Apache-2.0
"""Berechnet die Referenzergebnisse aus den unveränderten Eingaben."""
from collections import Counter
from fractions import Fraction as Q
from pathlib import Path
import json
import rollen, klassifikation, doppel, kompensation, block, erweiterung, quellen

def run(root):
    if not __debug__:
        raise RuntimeError('Ohne -O prüfen.')
    model=root/'Modell.json'
    z=root.parent/'Zentren_neu.json'
    k=klassifikation.run(root)
    assert k['untersuchte_Ideale_mit_7_oder_Endort']==1744
    print('PASS | 22 S1-Boxen neu eingeschlossen, Klassifikation auf 52 Zeitboxen',flush=True)
    a=doppel.run(model,z)
    s=erweiterung.stufen(root)
    both=list(a.values())+list(s.values())
    kinds=sum((Counter(b['Klassen']) for b in both),Counter())
    term=sum((Counter(b['Spaeterer_frei']) for b in both),Counter())
    assert sum(kinds.values())==25268
    assert sum(b['Strikte_Wurzeln'] for b in both)==6000
    assert sum(b['Davon_steigend'] for b in both)==1086
    assert term=={'leer':52,'positiv':1716,'negative_Diskriminante':312}
    assert all(Q(b['Kleinste_D_Untergrenze'])>Q(50341813,10**8) for b in both)
    # Zweites Gitter, unabhängige Vollzählung der Wurzeltypen.
    orig,tab=json.loads(model.read_bytes())
    cases=json.loads((root/'Zeugen.json').read_bytes())
    newer=json.loads(z.read_bytes())
    panels={n:klassifikation.ideals(orig,n) for n in (25,26)}
    census=Counter()
    for name,n,t,R in klassifikation.boxes(cases,newer):
        assert all(t[i]+2*R<t[j] for i,j in orig[str(n)]['E'])
        for S,mx,b in panels[n]:
            npos,_=klassifikation.roots(t,R,S,b)
            census[npos]+=1
    assert census=={0:kinds['keine']+kinds['linear_keine'],
                    1:kinds['linear_eine']+kinds['quadratisch_eine'],2:kinds['quadratisch_zwei']}
    assert census[1]+2*census[2]==6000
    print('PASS | 25 268 Einzelfälle, 6 000 strikte Wurzeln, 2 080 verbliebene Paarfälle',flush=True)
    pos=kompensation.run(root)
    fam=erweiterung.familie(root)
    print('PASS | 20 Randzeiten, zusätzlicher Nachfolger von 18, scharfe Grenze von 16 Änderungen',flush=True)
    obj={'Einzel_und_Paare':{'S1':s,'A7':a,'Gesamt':dict(kinds),
                              'Doppelspaet':dict(term),'Wurzelzahlen_ohne_leeres_Ideal':dict(census)},
         'Klassifikation':k,'Rollen':rollen.run(root),'Bloecke':block.run(model),'Randloesung':pos,
         'Nachfolger_18':fam,'Quellentest':{'Kopie':quellen.kopie(root),'Entwurf':quellen.entwurf()}}
    print('PASS | S2-Rollentest, Blockzeugen, 16 644 Apparatefälle, exakter Gegenversuch',flush=True)
    return {key+'.json':(json.dumps(v,sort_keys=True,indent=2,ensure_ascii=False)+'\n').encode('utf8')
            for key,v in obj.items()}
