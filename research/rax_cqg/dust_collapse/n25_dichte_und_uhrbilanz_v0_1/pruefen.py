"""Verify all witnesses. Standard library only, with optional full PR 437 replay."""
import argparse
from hashlib import sha256
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile

from ausgangsstrom import downstream
from einengung import tighten
from restfaelle import labelled_cases
from system_n25 import (ROOT,A,B,FREE,FREE25,POS,POS25,ZERO,COLLAR,LAYERS,I,F,
                        inputs,extended,kernel,clock_box,json,square)
from zeugnisse import density_combination,current_lower,grouped_current
from quellen.n23_modell import make

WIDTH=F(1,10**7)
PHI={
    'heavy': {
        (9,10):{15:1,16:3,18:13,19:12,20:4,22:1,A:-1},
        (8,9,10):{A:1},
        (7,8,9,10):{15:1,16:1,18:14,19:13,20:6},
        (7,8,9,10,18):{18:-1}},
    'light': {
        (9,10):{15:-1,16:2,19:-4,20:-14,22:1,A:1},
        (8,9,10):{A:1},
        (7,8,9,10):{18:1,20:-2,22:1}}
}


def file_checks(replay):
    assert sha256((ROOT/'Pruefvertrag.md').read_bytes()).hexdigest()=='8c6820292bcde8b07f8b3d87f5398c84b8d6428ad055db14f7cc04465e691cda'
    assert sha256((ROOT/'Zusatzpruefung.md').read_bytes()).hexdigest()=='189f78f97f411f9f836b337eb188d5102ec33b382de907449f0e4fff940b22d3'
    assert sha256((ROOT/'Fortsetzungsfrage.md').read_bytes()).hexdigest()=='3a0b1a9e37ee383f5f5f04ed67e86f9df8e3d7df96ad9de02994ff0dbe9caa71'
    manifest=json.loads((ROOT/'Herkunft.json').read_text())
    for name,row in manifest['Quellen'].items():
        assert sha256((ROOT/'quellen'/name).read_bytes()).hexdigest()==row['sha256']
    archived=ROOT/'quellen'/'PR437.zip'
    assert sha256(archived.read_bytes()).hexdigest()=='2e9bcf2af30c7b598e0d0fa33641e7eabe33282ec5bd168ebd6d3085ec0a8383'
    with ZipFile(archived) as z:
        assert z.testzip() is None
        for old,new in [('Nachpruefung.json','PR437_Restfaelle.json'),
                        ('zusatz_128.json','PR437_1_128.json'),('zusatz_1024.json','PR437_1_1024.json')]:
            assert z.read(old)==(ROOT/'quellen'/new).read_bytes()
        for name in ['zusatz_128.json','zusatz_1024.json']:
            data=json.loads(z.read(name))
            assert data['Anbindungen']['alle']==42114
            for side,block in data['Zweige'].items():
                assert sum(row['Anbindungen'] for row in block['Kreuzkontrolle'])==42114
        for name in ['N22.json','N23.json','brueche.py']:
            assert z.read('quellen/'+name)==(ROOT/'quellen'/name).read_bytes()
        if replay:
            with TemporaryDirectory() as tmp:
                z.extractall(tmp)
                subprocess.run([sys.executable,'-B','reproduzieren.py'],cwd=tmp,check=True)


def layer(h):
    return LAYERS[h] if h<len(LAYERS) else 0


def independent_layers(graph,case,edges,old):
    """Update only P×U in the original N23 kernel and count new layers separately."""
    P,Q,U=map(set,(case['P'],case['Q'],case['U']))
    expected=dict(old)
    for i in P:
        for j in U:
            h=sum((i,k) in graph and (k,j) in graph for k in range(23))
            expected[i,j]=expected.get((i,j),I())+layer(h+1)-layer(h)
    for i in P:
        expected[i,A]=I(layer(sum((i,k) in graph for k in P)))
    for j in U:
        expected[A,j]=I(layer(sum((k,j) in graph for k in U)))
    for i in Q:
        expected[i,B]=I(layer(sum((i,k) in graph for k in Q)+int(i in P)))
    expected[A,B]=I(layer(len(U&Q)))
    assert all(expected.get(pair,I()).data()==edges.get(pair,I()).data()
               for pair in set(expected)|set(edges))


def old_control(graph,n22,n23):
    rel,old=make(n22,n23['Vergangenheit_22'],n23['Zukunft_22'])
    assert rel==graph
    old={k:I(v) for k,v in old.items()}
    old[22,7]+=I(-F(89,8)-WIDTH,-F(89,8)+WIDTH)
    old[22,21]+=I(100-WIDTH,100+WIDTH)
    full=kernel(graph,WIDTH)
    assert {e:k.data() for e,k in full.items()}=={e:k.data() for e,k in old.items()}
    for side in PHI:
        row=n23['Randpraeparationen'][side]['Zwei_Links_Parameterrechteck']
        assert F(row['Gebiet_plus_minus'])==WIDTH
        y=list(I(*z) for z in row['rohe_Uhren'])
        w=list(I(*z) for z in row['Gewichte'])
        assert all(w[i].l>0 for i in POS) and all(w[i].l==w[i].h==0 for i in ZERO)
        assert all(y[i].h<y[j].l for i,j in graph)
        G=[I() for _ in y];D=[I(19) for _ in y]
        for (i,j),k in old.items():
            current=k*w[j]*(y[j]-y[i])
            G[i]+=current;G[j]-=current;D[j]+=k*square(y[j]-y[i])
        assert all(x.l<=0<=x.h for x in [G[i] for i in FREE]+[D[i] for i in POS])
    return old


def check_record(rule,y,case,edges,boundary):
    kind=rule['Art']
    if rule.get('Durchgaenge'):
        y,why=tighten(y,edges,rule['Durchgaenge'],rule.get('Ordnung',False))
        if kind=='Einengung':
            assert y is None and why
            return dict(Art=kind,Zeuge=why)
        assert y is not None
    if kind=='Teilung':
        i=rule['Index']; cut=y[i].mid();proofs=[]
        for half,child in zip((I(y[i].l,cut),I(cut,y[i].h)),rule['Teilbaeume'],strict=True):
            child_y=list(y);child_y[i]=half
            proofs.append(check_record(child,child_y,case,edges,boundary))
        return dict(Art=kind,Index=i,Schnitt=str(cut),Beide=proofs)
    factors={int(i):F(v) for i,v in rule.get('Faktoren',{}).items()}
    if kind=='density':
        assert set(factors)<=set(POS25)
        v=density_combination(y,edges,factors)
        assert v and (v.l>0 or v.h<0)
        return dict(Art=kind,Intervall=v.data())
    if kind=='current':
        c,m,cols=current_lower(y,edges,factors,boundary)
        assert c>=0 and m>=0 and (c>0 or any(cols[j].l>0 for j in POS25))
        return dict(Art=kind,Kragen_unten=str(c),Koeffizienten_unten=[str(cols[j].l) for j in POS25])
    if kind=='Gruppierte_Uhrbilanz':
        low=grouped_current(y,edges,factors,boundary)
        assert min(low)>=0 and max(low)>0
        return dict(Art=kind,Kragen_unten=str(low[-1]),Koeffizienten_unten=list(map(str,low[:-1])))
    if kind=='Kausales_Vorzeichen_G_a':
        v=sum((k*(y[A]-y[i]) for (i,j),k in edges.items() if j==A),I())
        assert v.h<0 and not case['U'] and edges[A,B].l>0
        return dict(Art=kind,erstes_Moment=v.data(),k_ab=edges[A,B].data())
    raise ValueError(kind)


def run(replay):
    file_checks(replay)
    graph,n22,n23,small=inputs()
    old=old_control(graph,n22,n23)
    rules=json.loads((ROOT/'Koeffizienten_1_128.json').read_text())
    result={}
    for side in ('heavy','light'):
        bounded={i:I(*n22[side]['weight_box'][i]) for i in COLLAR}
        seven=[]
        for case in small[side]:
            edges=kernel(extended(graph,case),WIDTH)
            independent_layers(graph,case,edges,old)
            boxes=clock_box(n22,n23,side,case,edges,F(1,1024))
            assert len(boxes)==1
            y=boxes[0]
            coeff={B:1} if side=='heavy' else {B:1,19:-4,21:-F(9,5)}
            d=density_combination(y,edges,coeff)
            assert (d.h < -F(3224,100000) if side=='heavy' else d.l > F(3793,100000))
            phi=PHI[side][tuple(case['U'])]
            lo,mincol,cols=current_lower(y,edges,phi,bounded)
            assert lo>0 and mincol>=0
            seven.append(dict(P=case['P'],Q=case['Q'],U=case['U'],Dichtezeugnis=d.data(),
                              Dichtefaktoren={str(i):str(c) for i,c in coeff.items()},
                              Uhrfaktoren=phi,Kragen_unten=str(lo),
                              Koeffizienten_unten=[str(cols[i].l) for i in POS25]))
        cases=labelled_cases(graph,side,'PR437_1_128.json')
        assert len(cases)==(128 if side=='heavy' else 86)
        wide=[]
        for case,stored in zip(cases,rules[side],strict=True):
            edges=kernel(extended(graph,case),WIDTH)
            independent_layers(graph,case,edges,old)
            boxes=clock_box(n22,n23,side,case,edges,F(1,128))
            assert boxes is not None and stored is not None
            checks=[check_record(rec,y,case,edges,bounded)
                    for rec,y in zip(stored,boxes,strict=True)]
            wide.append(dict(**case,Status='AUSGESCHLOSSEN',Wurzelboxen=len(boxes),Zertifikate=checks))
        result[side]=dict(Restfaelle_1_1024=seven,Restfaelle_1_128=wide,
                          Gesamt_je_Zusatzradius=42114,Offen_1_1024=0,Offen_1_128=0)
    later=downstream()
    heavy=[q for row in later['heavy'] for q in row['Ein_Nachfolger']]
    assert len(heavy)==48 and all(q['Zeuge']!='OFFEN' for q in heavy)
    assert all(row['Urteil']=='ALLE_REIN_ZUKUENFTIGEN_FORTSETZUNGEN_AUSGESCHLOSSEN' for row in later['light'])
    return dict(Zweige=result,Nach_b_bei_1_1024=later,P3='HOLD',Pilotradien_NOT_RUN=8,Pruefpunkte_NOT_RUN=60)


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Ohne -O starten')
    p=argparse.ArgumentParser()
    p.add_argument('--mit-vorlauf',action='store_true')
    p.add_argument('--erzeugen',action='store_true')
    args=p.parse_args()
    blob=(json.dumps(run(args.mit_vorlauf),ensure_ascii=False,sort_keys=True,indent=2)+'\n').encode()
    path=ROOT/'Ergebnisse.json'
    if args.erzeugen:
        path.write_bytes(blob)
    elif path.read_bytes()!=blob:
        raise SystemExit('Ergebnisregister weicht ab')
    print('PASS · 7 doppelte Ausschlüsse bei 1/1024 und 214 Restfälle bei 1/128, drei Dichtezeugnisse für spätere Erweiterungen und 48 N26-Ausschlüsse.')
