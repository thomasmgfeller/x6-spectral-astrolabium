"""Test intrinsic site records and compare them to explicit preparation messages."""
import argparse
from contextlib import contextmanager
from fractions import Fraction as Q
import gzip
from hashlib import sha256
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile
import sys

from steuerung import LocalControl

ROOT=Path(__file__).resolve().parent
PLAN=json.loads((ROOT/'Pruefplan.json').read_bytes())


def manifest(root,name):
    for row in (root/name).read_text().splitlines():
        digest,filename=row.split(maxsplit=1)
        assert sha256((root/filename).read_bytes()).hexdigest()==digest,filename


@contextmanager
def sources(with_native=False):
    pack=ROOT/'quellen'/PLAN['paket']
    assert sha256(pack.read_bytes()).hexdigest()==PLAN['sha256']
    with TemporaryDirectory() as td:
        previous=Path(td)/'grenze'
        with ZipFile(pack) as z:z.extractall(previous)
        manifest(previous,'SHA256SUMS')
        earlier=Path(td)/'transfer'
        with ZipFile(next((previous/'quellen').glob('*.zip'))) as z:z.extractall(earlier)
        manifest(earlier,'SHA256SUMS')
        sys.path.insert(0,str(earlier))
        from vorlauf import environment,MASS
        from aufloesung import get
        last=json.loads(gzip.decompress((previous/'Grenzregister.json.gz').read_bytes()))
        with environment() as (old,local,solver,geos,archive,material,native):
            states={**archive,**{k:v['quelle'] for fn in ('Neue_Praeparationen.json.gz','Folgepraeparationen.json.gz') for k,v in get(fn).items()},
                     **{k:v['zustand'] for k,v in last['stationaere_berechnungen'].items()}}
            assert len(states)==34
            data=geos,states,solver,material['materietest']['maske'],MASS,last
            if with_native:
                sys.path.insert(0,str(previous))
                from einschliessen import native_module
                yield (*data, old, native_module(native))
            else:
                yield data


def signature(rel,i):
    past={a for a,b in rel if b==i}
    maximal={a for a in past if not any((a,b) in rel for b in past)}
    return len(past),len(maximal)


def audit_sites(geos,states,old):
    signatures={(14,4):'zwischen',(15,1):'ende_eins',(16,2):'ende_zwei'}
    tags={};table={}
    for key,(data,fullrecords) in geos.items():
        n,_,L,rel,_,_,c=data
        fullrels={b:{tuple(edge) for edge in fullrecords[b]['ordnung']} for b in (11,13)}
        assert all({(a,b) for a,b in rr if a<n and b<n}==rel for rr in fullrels.values())
        assert all((1,i) in rel or i==1 for i in old)
        matches={i:signatures[signature(rel,i)] for i in range(n) if signature(rel,i) in signatures}
        dust_size=key-3
        assert set(matches)==set(range(23,dust_size))
        # The same classifier at a new site only sees its own causal past.
        assert all(signature(rr,i)==signature(rel,i) for rr in fullrels.values() for i in range(n))
        # Relabel all events, transporting the marked old sites with them.
        perm={i:n-i for i in range(n+1)}
        relabeled={(perm[a],perm[b]) for a,b in rel}
        assert all(signature(rel,i)==signature(relabeled,perm[i]) for i in range(n))
        orig={(a,b) for a,b in rel if a<23 and b<23}
        if key==26:base=orig
        assert orig==base
        past_maps={}
        for i in old:
            past={i}|{a for a,b in rel if b==i}
            assert past=={i}|{a for a,b in base if b==i}
            past_maps[str(i)]=dict(ereignisse=sorted(past),relationen=[list(edge) for edge in sorted(rel) if set(edge)<=past])
        for name,state in states.items():
            if len(state['w'])!=dust_size:continue
            assert set(map(tuple,state['order']))=={(a,b) for a,b in rel if max(a,b)<dust_size}
            assert all(Q(state['w'][i][0])>0 for i in set(old)|matches.keys())
        records={}
        for i,role in matches.items():
            affected=sorted(j for j in old if (i,j) in rel)
            final=[b for b,r in fullrels.items() if (i,n) in r]
            assert not affected and not final
            assert (1,i) in rel
            records[str(i)]=dict(rolle=role,lesung=list(signature(rel,i)),alte_ziele=affected,empfaengeranschluesse=final)
        new=set(matches)
        seen_final={}
        for b,rr in fullrels.items():
            past={i for i,j in rr if j==n}|{n}
            assert not new&past
            # Align the common added interface events by role, not by global birth number.
            def aligned(i):
                return str(i) if i<23 else 'b' if i==n-2 else 'c' if i==n-1 else 'r' if i==n else 'ungeklaert'
            seen_final[str(b)]=sorted([aligned(i),aligned(j)] for i,j in rr if i in past and j in past)
        tags[key]=matches
        table[str(key)]=dict(neu=records,alte_vergangenheiten=past_maps,empfaengervergangenheiten=seen_final)
    assert all(v['alte_vergangenheiten']==table['26']['alte_vergangenheiten'] for v in table.values())
    assert all(v['empfaengervergangenheiten']==table['26']['empfaengervergangenheiten'] for v in table.values())
    return tags,table


def run():
    manifest(ROOT,'VORAB.sha256')
    with sources() as (geos,states,solver,old,masses,last):
        tags,places=audit_sites(geos,states,old)
        out=dict(orte=places,zahl_praeparationen=len(states),stationaere_tests={},vorgegebenes_register={})
        modes={'alt':set(),'zwischen':{'zwischen'},'ende':{'ende_eins','ende_zwei'},
               'alle':{'zwischen','ende_eins','ende_zwei'}}
        for title,newroles in modes.items():
            masks={g:sorted(set(old)|{i for i,role in m.items() if role in newroles}) for g,m in tags.items()}
            for keysname,keys in [('kritisch',(26,29)),('drei',(26,28,29))]:
                runs={}
                for t in masses:
                    model=LocalControl(geos,solver,keys,masks,t)
                    intrinsic={(g,i):(f'alt_{i}' if i in old else tags[g][i]) for g in keys for i in masks[g]}
                    local=model.run(intrinsic)
                    entry={'lokal':local}
                    if title=='alle':
                        relaxed={k:v if k[1] in old else f'frei_{k[0]}_{k[1]}' for k,v in intrinsic.items()}
                        entry['neue_orte_frei']=model.run(relaxed)
                    runs[str(t)]=entry
                out['stationaere_tests'][title+'_'+keysname]=runs
        # Complete partitions into one, two or three constant upstream symbols.
        keys=(26,28,29)
        masks={g:old for g in keys}
        parts={'alle_gleich':(0,0,0),'N23_einzeln':(0,1,1),'N25_einzeln':(1,0,1),
               'N26_einzeln':(1,1,0),'drei_symbole':(0,1,2)}
        for t in masses:
            model=LocalControl(geos,solver,keys,masks,t)
            trials={}
            for name,p in parts.items():
                roles={(g,i):f'alt_{i}/symbol_{v}' for g,v in zip(keys,p,strict=True) for i in old}
                trials[name]=model.run(roles)
            out['vorgegebenes_register'][str(t)]=trials
        tube=last['stetiger_nullgrenztest']
        assert tube['materialorte']==sorted(old) and Q(tube['lipschitz_gesamt'])<60212
        assert all(min(map(Q,r['gewicht_durch_q']))>0 for r in tube['empfaenger'].values())
        out['nullgrenze']=dict(q_max=tube['q_max'],lipschitz=tube['lipschitz_gesamt'],durch_q=tube['empfaenger'])
        return out


def main():
    if not __debug__:raise SystemExit('Python ohne -O starten')
    p=argparse.ArgumentParser();p.add_argument('--erzeugen',action='store_true');a=p.parse_args()
    if not a.erzeugen:manifest(ROOT,'SHA256SUMS')
    out=run()
    data=json.dumps(out,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode()
    reg=ROOT/'Kanalregister.json.gz'
    if a.erzeugen:reg.write_bytes(gzip.compress(data,mtime=0))
    else:assert gzip.decompress(reg.read_bytes())==data
    for tag,entries in out['stationaere_tests'].items():
        print(tag,{k:sum(v[k]['moeglich'] for v in entries.values()) for k in next(iter(entries.values()))})
    print('Symboltest', {k:sum(row[k]['moeglich'] for row in out['vorgegebenes_register'].values()) for k in next(iter(out['vorgegebenes_register'].values()))})
    print('Kanalregister vollständig geprüft.')


if __name__=='__main__':main()
