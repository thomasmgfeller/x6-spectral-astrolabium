# SPDX-License-Identifier: Apache-2.0
"""X6-SCALE S3. Isomorphie durch kanonische Vollmatrizen und explizite Zeugen."""
from pathlib import Path
from itertools import product, permutations
from collections import defaultdict, Counter
from fractions import Fraction as Q
from random import Random
import sys, json, csv, io
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'quellen'))
import lokal,versuch
if not __debug__:
    raise RuntimeError("Prüfung erfordert eingeschaltete Assertions.")
TAGS={0:'Start',1:'A1',2:'A2',3:'Steller1',7:'Steller2'}
TYPES={-Q(1,10**11):'klein',-Q(89,8):'Sonde_minus',Q(19969,256):'Sonde_plus',0:'Standard'}
def visible(mask):
    return {j:v for b,(j,v) in enumerate(TAGS.items()) if mask>>b&1}
def edges(E):
    return {(i,j) for i,j in E if not any((k,j) in E for a,k in E if a==i)}
def graph():
    # Einziger Struktureingang ist die strikte Relation E der beiden Instanzen.
    models=json.loads((ROOT/'quellen'/'Modell.json').read_bytes())[0]
    out={}
    for n in [25,26]:
        V=set(range(n))
        E=set(map(tuple,models[str(n)]['E']))
        assert len(E)=={25:190,26:205}[n]
        assert all(i in V and j in V and i!=j for i,j in E)
        assert all((i,k) in E for i,j in E for a,k in E if a==j)
        L=edges(E)
        assert len(L)=={25:40,26:45}[n]
        out[n]=(V,E,L)
    assert {e for e in out[25][1] if max(e)<24}=={e for e in out[26][1] if max(e)<24}
    return out
def targets(G):
    # Ausschliesslich Sollausgaben. Die Klassifikation unten erhält diese nicht.
    gt={'knoten':{},'links':{},'a7':{}}
    for n,(V,E,L) in G.items():
        loc,delta,sam=lokal.receive(V,E,TAGS,None)
        assert sam=={(frozenset([17,20]),18)} and loc[21]=='frei'
        pair={(i,r) for group,r in sam for i in group}
        a7=versuch.rule(E,versuch.A,versuch.P,{17:-1,20:1})
        assert a7=={**delta,(17,18):-Q(1,10**11)}
        assert len(delta)==5 and len(a7)==6 and set(a7)|pair<=L
        for j in V:gt['knoten'][n,j]=loc[j]
        for i,j in L:
            gt['links'][n,i,j]='Paar' if (i,j) in pair else TYPES[delta.get((i,j),0)]
            gt['a7'][n,i,j]=TYPES[a7.get((i,j),0)]
    return gt

def canonical(E,target,source,marks):
    # Nur das Ideal des Zieles, nie die Zahl seiner Nachfolger ausserhalb.
    V={target}|{i for i,j in E if j==target}
    if source is not None:assert source in V
    up={i:set() for i in V}
    dn={i:set() for i in V}
    for a,b in E:
        if b in V:up[a].add(b);dn[b].add(a)
    color={i:(marks.get(i,''),int(i==source),int(i==target),len(dn[i]),len(up[i])) for i in V}
    cells=defaultdict(list)
    for v in V:
        sig=(color[v],tuple(sorted(color[i] for i in dn[v])),tuple(sorted(color[i] for i in up[v])))
        cells[sig].append(v)
    order=sorted(cells)
    flags=tuple(c[0] for c in order for _ in cells[c])
    # Jedes isomorphe Bild muss Zellgrenzen respektieren.
    # Der genaue Code enthält die ganze Relation. Es gibt keine Hashgleichsetzung.
    best=None
    for groups in product(*(permutations(cells[c]) for c in order)):
        seq=sum(groups,())
        rank={x:k for k,x in enumerate(seq)}
        mat=tuple(sum(1<<rank[y] for y in up[x]) for x in seq)
        if best is None or mat<best[0]: best=(mat,seq)
    return (flags,best[0]),best[1]
def verify_map(G,a,b,ma,mb,marks):
    f=dict(zip(ma,mb))
    A,B=G[a[0]][1],G[b[0]][1]
    assert set(f)=={a[-1]}|{i for i,j in A if j==a[-1]}
    assert set(f.values())=={b[-1]}|{i for i,j in B if j==b[-1]}
    assert len(f)==len(set(f.values())) and tuple(f[i] for i in a[1:])==b[1:]
    assert all(marks.get(x)==marks.get(f[x]) for x in f)
    assert all(((x,y) in A)==((f[x],f[y]) in B) for x in f for y in f)
    return sorted(f.items())
def classify(G,gt,marks):
    allclasses={}
    report={}
    for typ in ('knoten','links'):
        grouped=defaultdict(list);seqs={}
        for a in sorted(gt[typ]):
            key,seq=canonical(G[a[0]][1],a[-1],a[1] if typ=='links' else None,marks)
            grouped[key].append(a);seqs[a]=seq
        cs=sorted(grouped.values())
        for group in cs:
            for b in group[1:]:verify_map(G,group[0],b,seqs[group[0]],seqs[b],marks)
        for name in (('knoten',) if typ=='knoten' else ('links','a7')):
            conflicts=[];records=[]
            for group in cs:
                a=group[0]
                b=next((x for x in group if gt[name][x]!=gt[name][a]),None)
                if b:
                    conflicts.append(group)
                    records.append(dict(objects=group,roles=[gt[name][x] for x in group],
                                        witness=[a,b],bijection=verify_map(G,a,b,seqs[a],seqs[b],marks)))
            allclasses[name]={'klassen':cs,'konflikte':conflicts}
            report[name]={'classes':len(cs),'conflicts':len(conflicts),'ambiguous_objects':sum(map(len,conflicts)),
                          'witnesses':records}
    return allclasses,report

def decoder(V,L,marked,all_roles):
    """Konstruktiver Test. marked ist eine blosse Menge, ohne Namens- oder Typinformation.
    Elternzustände sind aus der Ordnung berechnete Prädikate. Keine Zeit oder Dichte."""
    pred={v:set() for v in V}
    for i,j in L:pred[j].add(i)
    loc={};links={}
    while len(loc)<len(V):
        current=[j for j in V if j not in loc and pred[j]<=loc.keys()]
        assert current
        for j in current:
            P=pred[j]
            a=sorted(loc[x] for x in P)
            typ='frei'
            if not a:typ='Start'
            elif a==['Start']:
                typ=('A1' if j in marked else 'Zwilling') if all_roles else 'B'
            elif a==(['A1'] if all_roles else ['B']):typ='A2'
            elif a==['A2']:typ='Steller1' if j in marked else 'U'
            elif a==['U']:typ='Träger'
            elif a==(['A1','Zwilling','Zwilling'] if all_roles else ['B']*3):typ='Q'
            elif a==sorted(['Träger']+(['Zwilling'] if all_roles else ['B'])*2):typ='Leser'
            elif 'Leser' in a and 'Q' in a:typ='Steller2'
            loc[j]=typ
            for i in P:
                src=loc[i]
                if (src,typ) in [('U','Träger'),('Träger','Leser'),('Leser','Steller2')]:
                    meaning='klein'
                elif typ=='Leser' and src in ('B','Zwilling'):meaning='Paar'
                elif src=='Q':meaning='Sonde_minus' if typ=='Steller2' else 'Sonde_plus'
                else:meaning='Standard'
                links[i,j]=meaning
    return loc,links
def ideals(V,E):
    past={j:{i for i,v in E if v==j} for j in V}
    ret={frozenset()}
    for j in sorted(V,key=lambda x:len(past[x])):
        ret|={I|{j} for I in ret if past[j]<=I}
    return ret
def constructive(G,gt):
    info={}
    for n,(V,E,L) in G.items():
        I=ideals(V,E)
        assert len(I)=={25:470,26:506}[n]
        assert {(20 if i==17 else 17 if i==20 else i,20 if j==17 else 17 if j==20 else j) for i,j in E}==E
        for mode,marked in ((True,{1,3}),(False,{3})):
            def check(V0,L0,p):
                names={p[x] for x in V0}
                pairs={(p[i],p[j]) for i,j in L0}
                loc,lout=decoder(names,pairs,{p[v] for v in V0&marked},mode)
                if mode: assert loc=={p[j]:gt['knoten'][n,j] for j in V0}
                assert lout=={(p[i],p[j]):gt['links'][n,i,j] for i,j in L0}
            for X in I:
                assert all(i in X for i,j in E if j in X)
                check(X,{(i,j) for i,j in L if j in X},{x:x for x in X})
            rng=Random(3100+n)
            for _ in range(32):
                perm=rng.sample(range(1000,5000),n)
                check(V,L,dict(enumerate(perm)))
        info[n]={'relations':len(E),'links':len(L),'ideals':len(I),'renamings_per_decoder':32,
              'node_checks':sum(map(len,I)),'edge_checks_per_decoder':sum(sum(j in X for i,j in L) for X in I),
              'structural_counts':dict(Counter(x for a,x in gt['links'].items() if a[0]==n))}
    return info
def original_s2(G,gt):
    """Gegenprobe. Blosse Löschung von Marken im alten S2-Empfänger ohne Neuzuordnung."""
    ok={'knoten':[],'links':[]}
    for mask in range(32):
        good_node=good_link=True
        for n,(V,E,L) in G.items():
            loc,delta,sam=lokal.receive(V,E,visible(mask),None)
            pair={(i,r) for group,r in sam for i in group}
            good_node &= all(loc[j]==gt['knoten'][n,j] for j in V)
            good_link &= all(('Paar' if (i,j) in pair else TYPES[delta.get((i,j),0)])==gt['links'][n,i,j] for i,j in L)
        if good_node:ok['knoten'].append(mask)
        if good_link:ok['links'].append(mask)
    assert ok=={'knoten':[31],'links':[31]}
    return ok
def comp(G,gt,independent=None):
    rows=[];classes=[];conf={}; valid=defaultdict(list)
    for mask in range(32):
        marks=visible(mask)
        cs,info=classify(G,gt,marks)
        if independent is not None:
            for task in gt:
                for sub in ('klassen','konflikte'):
                    assert sorted(sorted(map(tuple,g)) for g in independent[mask][task][sub])==cs[task][sub],(mask,task,sub)
        rec=[mask,' '.join(map(str,marks)) or '-']
        for task in gt:
            t=info[task]
            ok=t['conflicts']==0
            if ok:valid[task].append(mask)
            rec.extend([t['classes'],t['conflicts'],t['ambiguous_objects'],int(ok)])
            for id,group in enumerate(cs[task]['klassen']):
                for obj in group:
                    classes.append([mask,task,id,*[obj[0],obj[1] if len(obj)==3 else '',obj[-1]],gt[task][obj],int(group in cs[task]['konflikte'])])
        rows.append(rec)
        conf[mask]={k:info[k]['witnesses'] for k in gt}

        # Die Zuordnung mit minimalem Markensatz funktioniert auch, wenn
        # überzählige typisierte Markierungen vor der Auswertung entfallen.
        for n,(V,E,L) in G.items():
            if 3 in marks:
                _,labels=decoder(V,L,{v for v,x in marks.items() if x=='Steller1'},False)
                assert all(labels[i,j]==gt['links'][n,i,j] for i,j in L)
            if 3 in marks and 1 in marks:
                role,labels=decoder(V,L,{v for v,x in marks.items() if x in ('Steller1','A1')},True)
                assert all(role[j]==gt['knoten'][n,j] for j in V)
                assert all(labels[i,j]==gt['links'][n,i,j] for i,j in L)
    assert valid['knoten']==[m for m in range(32) if (m&10)==10]
    assert valid['links']==[m for m in range(32) if (m&8)==8]
    assert valid['a7']==[]
    mini={task:[sorted(visible(m)) for m in valid[task] if not any(t!=m and t&m==t for t in valid[task])] for task in gt}
    return rows, classes,conf,dict(valid),mini
def csv_bytes(rows):
    f=io.StringIO();csv.writer(f,lineterminator='\n').writerows(rows);return f.getvalue().encode()
def js(x):return (json.dumps(x,indent=2,ensure_ascii=False)+'\n').encode()
def evaluate(independent=None):
    G=graph()
    gt=targets(G)
    ref=lokal.test(json.loads((ROOT/'quellen/Modell.json').read_bytes())[0])
    info=constructive(G,gt)
    rows,classes,conf,valid,mini=comp(G,gt,independent)
    cols=['Maske','Markierungen']+[k+'_'+a for k in gt for a in ('Klassen','Konfliktklassen','betroffene_Faelle','OK')]
    return {'Daten.json':(json.dumps({str(n):sorted(L) for n,(V,E,L) in G.items()},indent=1)+'\n').encode(),
            'Masken.csv':csv_bytes([cols]+rows),'Klassen.csv':csv_bytes([['Maske','Aufgabe','Klasse','N','Eingang','Ziel','Soll','Konflikt']]+classes),
            'Zeugen.json':js(conf),'Ergebnisse.json':js(dict(modelle=info,S2=ref,S2_unveraendert=original_s2(G,gt),erfolgreich=valid,minimale_Mengen=mini))}
if __name__=="__main__":
    print(evaluate()['Masken.csv'].decode())
