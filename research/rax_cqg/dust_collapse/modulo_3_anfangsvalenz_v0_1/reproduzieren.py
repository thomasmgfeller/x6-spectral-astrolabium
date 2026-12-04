"""Verify the archive, reconstruct three independent fixtures and replay the audit."""
from collections import Counter
from fractions import Fraction
import argparse,gzip,json,sys
from hashlib import sha256
from itertools import combinations
from math import comb
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile
from poset_pruefen import analyze,prepare

ROOT=Path(__file__).resolve().parent


def manifest(root,file):
    for row in (root/file).read_text().splitlines():
        h,n=row.split(maxsplit=1)
        assert sha256((root/n).read_bytes()).hexdigest()==h,n


def verify_algorithm(doc):
    answer=analyze(doc)
    labels,sites,order,past,future,links=prepare(doc)
    # Re-read the Hasse diagram and the full binary order matrix.
    hasse=[[labels[i],labels[j]] for i,row in enumerate(links) for j in sorted(row)]
    matrix=[[int(j in f) for j in range(len(labels))] for f in future]
    for rep in [dict(edges=hasse),dict(matrix=matrix)]:
        assert analyze(dict(nodes=labels,sites=doc['sites'],**rep))==answer
    # Change both labels and input order.
    rename={v:'R'+str(2*k+7) for k,v in enumerate(labels)}
    renamed=analyze(dict(nodes=[rename[v] for v in reversed(labels)],sites=[rename[v] for v in doc['sites']],
                    edges=[[rename[a],rename[b]] for a,b in reversed(hasse)]))
    for k in ('phi','breite','valenzsumme','relationen','hasse_links','ueberdeckung_wurzeln','ueberdeckung_wurzellinks'):
        assert answer[k]==renamed[k]
    for a,b in zip(answer['lokale_lesung'],renamed['lokale_lesung'],strict=True):
        for key in ('inklusive','strikt'):
            for tag in ('K_global','K_lokal','sichtbare_wurzellinks'):assert a[key][tag]==b[key][tag]
    # Independent exhaustive width on the small first-five-layer fixtures.
    early=set(i for r in answer['schichten'][:5] for i in r)
    assert len(early)<=12
    early_indices=[labels.index(v) for v in sorted(early)]
    def is_antichain(vertices):
        return all(b not in future[a] and a not in future[b] for a,b in combinations(vertices,2))
    width=max(k for k in range(len(early_indices)+1)
              if any(is_antichain(ss) for ss in combinations(early_indices,k)))
    assert width==answer['breite']
    return answer


def controls():
    def test(n,edges):
        return analyze(dict(nodes=list(range(n)),sites=[n-1],edges=edges))
    a=test(2,[(0,1)])
    # The same site 1 in a growth extension with a spacelike sibling.
    b=analyze(dict(nodes=[0,1,2],sites=[1],edges=[[0,1],[0,2]]))
    assert [v['lokale_lesung'][0]['inklusive']['K_global'] for v in (a,b)]==[1,2]
    assert [v['lokale_lesung'][0]['inklusive']['K_lokal'] for v in (a,b)]==[1,1]
    examples={}
    for k in [1,2,3]:
        lower=list(range(1,k+1));upper=list(range(k+1,5))
        rel=[(0,i) for i in lower]+[(j,5) for j in upper]
        rel+= [(i,j) for i in lower for j in upper if not (k==2 and i==2 and j==4)]
        d=dict(nodes=list(range(6)),edges=rel,sites=[5])
        z=verify_algorithm(d)
        assert z['relationen']==12 and z['hasse_links']==7 and len(z['schichten'])==4
        assert z['lokale_lesung'][0]['inklusive']['K_lokal']==z['phi']==k%3
        # Even a new sibling of the reader cannot change the reader's own ideal.
        ex=analyze(dict(nodes=list(range(7)),sites=[5],edges=[*rel,(0,6)]))
        assert ex['lokale_lesung'][0]['inklusive']['K_lokal']==z['phi']
        examples[str(k)]=dict(eingabe=d,ergebnis=z)
    return examples


def run(produce):
    plan=json.loads((ROOT/'Pruefplan.json').read_bytes())
    manifest(ROOT,'VORAB.sha256')
    pack=ROOT/'quellen'/plan['paket']
    assert sha256(pack.read_bytes()).hexdigest()==plan['sha256']
    out={'ordnungen':{},'kontrollideale':controls()}
    ref_pasts={}
    with TemporaryDirectory() as temp:
        p=Path(temp)
        with ZipFile(pack) as z:z.extractall(p)
        manifest(p,'SHA256SUMS')
        sys.path.insert(0,str(p))
        from pruefen_kausal import sources
        from registerorte import LocalControl,FastControl
        archived_result=json.loads(gzip.decompress((p/'Registerorte.json.gz').read_bytes()))
        with sources() as (geos,states,solver,sites,masses,previous):
            sites=sorted(sites)
            for size in (23,25,26):
                cases=[st for st in states.values() if len(st['w'])==size]
                relations={tuple(sorted(map(tuple,st['order']))) for st in cases}
                assert len(relations)==1
                relation=relations.pop()
                assert set(relation)=={(a,b) for a,b in geos[size+3][0][3] if max(a,b)<size}
                doc={'nodes':list(range(size)),'sites':sites,'edges':[list(pair) for pair in relation]}
                fixture=ROOT/'daten'/f'N{size}.json'
                if produce:fixture.write_text(json.dumps(doc,indent=2)+'\n')
                else:assert json.loads(fixture.read_bytes())==doc
                z=verify_algorithm(doc)
                labels,indexed,order,past,future,links=prepare(doc)
                visible={i:(past[i]|{i}) for i in sites}
                if not ref_pasts:ref_pasts=visible
                for i,domain in visible.items():
                    assert domain==ref_pasts[i]
                    local_relation=[list(edge) for edge in relation if set(edge)<=domain]
                    if size!=23:
                        assert local_relation==out['ordnungen']['N23']['relationen_je_ort'][str(i)]
                z['relationen_je_ort']={str(i):[list(e) for e in relation if set(e)<=domain] for i,domain in visible.items()}
                z['praeparationen']=len(cases)
                # Sensitivity check for the alternative interpretation as occupied sites only.
                support_results=[]
                for st in cases:
                    positive=[i for i,(lo,hi) in enumerate(st['w']) if Fraction(lo)>0]
                    assert all(Fraction(lo)>0 or Fraction(lo)==Fraction(hi)==0 for lo,hi in st['w'])
                    restricted={'nodes':positive,'sites':sites,'edges':[[a,b] for a,b in relation if a in positive and b in positive]}
                    w=analyze(restricted)
                    support_results.append({k:w[k] for k in ('n','wurzeln','ausgehende_wurzellinks','phi','breite')})
                assert all(v==support_results[0] for v in support_results)
                z['nur_positive_gewichte']=support_results[0]
                z['zusatzorte']={str(e):dict(davor=[i for i in sites if i in past[e]],danach=[i for i in sites if i in future[e]],
                                            unvergleichbar=[i for i in sites if i not in past[e]|future[e]])
                                   for e in range(23,size)}
                out['ordnungen']['N'+str(size)]=z
            z=out['ordnungen']['N23']
            counts0=Counter();countsL=Counter()
            for k in range(len(sites)+1):
                for S in combinations(sites,k):
                    mask=set().union(*(ref_pasts[i] for i in S))
                    counts0[k]+=set(z['wurzeln'])<=mask
                    countsL[k]+=all({u,v}<=mask for u,v in z['ausgehende_wurzellinks'])
            for k in range(len(sites)+1):
                assert counts0[k]==z['ueberdeckung_wurzeln'][k]['guenstig']
                assert countsL[k]==z['ueberdeckung_wurzellinks'][k]['guenstig']
            trials={}
            for mode,good,bad in [
                ('minimale_empfaenger',[1,2,3,4,5,18,19,21],[1,2,3,4,5,6,18,19]),
                ('minimale_nur_quelle',[3,6,7,8,9,10,11,12,18],[1,3,6,7,8,9,10,11,12])]:
                rec=archived_result['drei'][mode];assert len(good)==len(bad)==rec['minimum']
                k=len(good);assert good in rec['alle_minimalen'] and bad not in rec['alle_minimalen']
                entry={'k':k,'anzahl':comb(18,k),'steuerbar':len(rec['alle_minimalen']),'zeugen':{}}
                for mask in (good,bad):
                    points=set().union(*(ref_pasts[i] for i in mask))
                    assert all({u,v}<=points for u,v in z['ausgehende_wurzellinks'])
                    checks={}
                    for t in masses:
                        model=FastControl(LocalControl(geos,solver,(26,28,29),{g:sites for g in geos},t),sites)
                        selected=frozenset(mask)
                        checks[str(t)]=model.evidence(selected,selected if mode=='minimale_empfaenger' else frozenset())
                        assert checks[str(t)]['moeglich']==(mask==good)
                    entry['zeugen'][','.join(map(str,mask))]=checks
                trials[mode]=entry
            out['steuerung']=trials
    crossed={}
    for k,small in out['kontrollideale'].items():
        motif=small['eingabe']
        reader='p5'
        for size in (23,25,26):
            doc=json.loads((ROOT/'daten'/f'N{size}.json').read_text())
            prefix=lambda v:'p'+str(v)
            nodes=[prefix(v) for v in motif['nodes']]+doc['nodes']
            edges=[[prefix(a),prefix(b)] for a,b in motif['edges']]+doc['edges']
            roots=out['ordnungen'][f'N{size}']['wurzeln']
            edges.extend([reader,r] for r in roots)
            joined=dict(nodes=nodes,edges=edges,sites=[reader,*doc['sites']])
            a=analyze(joined)
            assert a['phi']==int(k)%3
            assert all(row['inklusive']['K_lokal']==a['phi'] for row in a['lokale_lesung'])
            crossed[f'{k}/N{size}']=dict(knoten=a['n'],wurzelrest=a['phi'],
                am_leseereignis=a['lokale_lesung'][0]['inklusive']['K_lokal'],
                orte_mit_richtigem_rest=sum(row['inklusive']['K_lokal']==a['phi'] for row in a['lokale_lesung'][1:]))
    out['kreuzkontrolle']=crossed
    return out


if __name__=='__main__':
    if not __debug__:raise SystemExit('Python ohne -O starten')
    parser=argparse.ArgumentParser();parser.add_argument('--erzeugen',action='store_true');args=parser.parse_args()
    if not args.erzeugen:manifest(ROOT,'SHA256SUMS')
    data=run(args.erzeugen)
    payload=json.dumps(data,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode()
    path=ROOT/'Pruefregister.json.gz'
    if args.erzeugen:path.write_bytes(gzip.compress(payload,mtime=0))
    else:assert gzip.decompress(path.read_bytes())==payload
    for n,z in data['ordnungen'].items():print(n,z['praeparationen'],z['ausgehende_wurzellinks'],z['phi'],z['breite'],z['hasse_links'])
    print('Vollständiger Vergleich der Überdeckungen und der vier Steuerungsmasken bestätigt.')
