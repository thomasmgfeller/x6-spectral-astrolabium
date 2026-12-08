"""Recompute the finite-catalogue bounds and the two held-out tests offline."""
import argparse
from fractions import Fraction as Q
from hashlib import sha256
from functools import lru_cache
from pathlib import Path
from math import ceil
from tempfile import TemporaryDirectory
from zipfile import ZipFile
import gzip
import json
import sys

from einschliessen import native_module, root_proposal, tighten

HERE = Path(__file__).resolve().parent
PLAN = json.loads((HERE/'Pruefplan.json').read_bytes())


def check_manifest(root, name):
    for row in (root/name).read_text().splitlines():
        digest, path = row.split(maxsplit=1)
        assert sha256((root/path).read_bytes()).hexdigest() == digest, path


def pair_bounds(first, second):
    """Twice the necessary separating radius and sufficient collision radius per site."""
    assert first.keys() == second.keys()
    out = {}
    for site, a in first.items():
        b = second[site]
        assert a.keys() == b.keys()
        gap,key = max((max(0,a[k][0]-b[k][1],b[k][0]-a[k][1]),k) for k in a)
        hull,dim = max((max(a[k][1],b[k][1])-min(a[k][0],b[k][0]),k) for k in a)
        out[str(site)] = dict(luecke=str(Q(gap)/2),merkmal=key,huelle=str(hull/2),hullenmerkmal=dim)
    return out


def midpoint_witness(a,b,eps):
    point = {}
    for i,box in a.items():
        point[str(i)] = {}
        for k,interval in box.items():
            ends = (*interval,*b[i][k])
            centre = (max(ends)+min(ends))/2
            assert max(abs(centre-v) for v in ends) <= eps
            point[str(i)][k] = str(centre)
    return point


def run(base):
    from aufloesung import get,classes
    from vorlauf import environment, MASS, EPS
    from lesen import distance, scalar_test
    from richtung import FAMILY
    from diagnose import common_pair
    from auswerten import extension

    model = get('Richtungseichung.json.gz')
    new = {**get('Neue_Praeparationen.json.gz'),**get('Folgepraeparationen.json.gz')}
    sites = sorted(map(int,model['orte']))
    templates = {i:{n:{k:tuple(map(Q,v)) for k,v in b.items()}
                    for n,b in model['orte'][str(i)]['referenzen'].items()} for i in sites}
    model_digest = sha256((base/'Richtungseichung.json.gz').read_bytes()).hexdigest()
    result = dict(leser_sha256=model_digest,stationaere_berechnungen={},tests={},schranken={})
    with environment() as (old,local,solver,geos,archive,material,path):
        native = native_module(path)
        pair, ref = native.archived('N22.json'),native.archived('N23.json')
        states = {**archive,**{n:row['quelle'] for n,row in new.items()}}
        assert len(states)==26
        original = sorted(states)
        critical = 'N26_heavy_25'
        for family,prep in [('N25',native.Preparation((23,),24)),('N26',native.Preparation((23,24),25))]:
            order, edges = native.build_order(pair,ref,prep)
            for side in ('heavy','light'):
                start = new[f'{family}_{side}_25']['zentrum']
                for p in (25,26,27):
                    name = f'{family}_{side}_{p}'
                    if p==25 and name!=critical:continue
                    centre = start if p==25 else root_proposal(native,pair,side,p,start,edges,prep)
                    cert = native.certify(pair,side,p,centre,edges,order,prep)
                    st,limits = tighten(native,pair,side,p,centre,order,edges,prep)
                    if p==25:
                        cached=states[name]
                        assert cert==new[name]['zertifikat']
                        assert all(st[k]==cached[k] for k in ('order','coeff','side'))
                        for tag in ('y','w'):
                            assert all(Q(a)<=Q(c)<=Q(d)<=Q(b) for (a,b),(c,d) in zip(cached[tag],st[tag],strict=True))
                    states[name] = st
                    result['stationaere_berechnungen'][name] = dict(zentrum=centre,kontraktion=limits,stationaer=cert,
                        erweiterte_dichte=extension(old,geos,st),zustand=st)
                    start = centre
        assert len(states)==34
        observed = {n:{i:local.features(st,i) for i in sites} for n,st in states.items()}
        geometry = {n:len(st['y'])+3 for n,st in states.items()}
        def cmd(t,g,i):
            action=model['befehl'][str(t)][str(g)]
            return tuple(Q(action[k].get(str(i),'0')) for k in ('vorbereitungsquelle','zusatzlast'))
        result['feldpruefung']={}
        for g, geo in geos.items():
            result['feldpruefung'][str(g)]={}
            for t in MASS:
                solved=scalar_test(geo[0],t,{i:cmd(t,g,i) for i in sites},solver.solve)
                assert solved['beide']
                result['feldpruefung'][str(g)][str(t)]=solved
        def evaluate(name,e):
            g=geometry[name]
            uncertain={}
            for i in sites:
                allowed=classes(observed[name][i],templates[i],model['orte'][str(i)]['regeln'],e)
                for t in MASS:
                    if any(cmd(t,z,i)!=cmd(t,g,i) for z in allowed):
                        uncertain.setdefault(str(t),[]).append(i)
            return dict(garantiert=[str(t) for t in MASS if str(t) not in uncertain],restorte=uncertain)
        def fixed_point_reader(point):
            # The nearest template selects the calibration side independent of epsilon.
            # There is no true preparation label in this path.
            choices={}
            for i in sites:
                data={k:Q(x) for k,x in point[str(i)].items()}
                near=min(templates[i],key=lambda n:(distance(data,templates[i][n]),n))
                prefix,side=near.split('_')[:2]
                rule=model['orte'][str(i)]['regeln'][side]
                choices[i]=(prefix,rule,data[rule['merkmal']] if rule else None)
            def read_at(e):
                selected=[]
                for i in sites:
                    prefix,rule,value=choices[i]
                    if not rule:
                        selected.append(FAMILY[prefix])
                        continue
                    low,high=map(Q,rule['band'])
                    selected.append(FAMILY[rule['unten']] if value<low+EPS-e else
                                    FAMILY[rule['oben']] if value>high-EPS+e else FAMILY['N23'])
                return tuple(selected)
            return read_at

        @lru_cache(maxsize=None)
        def measured_check(g,t,selected):
            commands={i:cmd(t,z,i) for i,z in zip(sites,selected,strict=True)}
            return scalar_test(geos[g][0],t,commands,solver.solve)['beide']

        def check_reading(name,selected):
            return [str(t) for t in MASS if measured_check(geometry[name],t,selected)]

        def centre_point(name):
            return {str(i):{k:str((a+b)/2) for k,(a,b) in box.items()} for i,box in observed[name].items()}
        equalities={}
        for g in (28,29):
            equalities[str(g)]={}
            for t in MASS:
                cert=common_pair(geos[26][0],geos[g][0],sites,sites,t,solver)
                assert not cert['loesbar'] and cert['widerspruch']
                equalities[str(g)][str(t)]=cert['widerspruch']
        result['widersprueche_bei_gleichen_befehlen']=equalities
        def collision(a,b):
            assert old.dust_input(states[a])['raw']==old.dust_input(states[b])['raw']
            stats=pair_bounds(observed[a],observed[b])
            lo=max(Q(v['luecke']) for v in stats.values())
            hi=max(Q(v['huelle']) for v in stats.values())
            return dict(untere_halbe_distanz=str(lo),obere_halbe_distanz=str(hi),orte=stats,
                        gemeinsamer_messvektor=midpoint_witness(observed[a],observed[b],hi),
                        gleichungszeugnis=str(geometry[b]))
        for p in (25,26,27):
            group=original if p==25 else sorted(n for n in states if n.endswith('_'+str(p)))
            pairs={family+'_'+side:collision('N23_'+side,f'{family}_{side}_{p}')
                   for family in ('N25','N26') for side in ('heavy','light')}
            closest=min(pairs,key=lambda key:Q(pairs[key]['obere_halbe_distanz']))
            lo=Q(pairs[closest]['untere_halbe_distanz']);hi=Q(pairs[closest]['obere_halbe_distanz'])
            # Strictly below the separation bound, since the decision band is closed.
            scale=10**15
            lower=Q(ceil(lo*scale)-1,scale)
            checks=[lower,Q(493,10**6)]
            if p>25:
                checks += [Q(1,4096),Q(1,8192),Q(493,10**6*2**(p-25))]
            readers={key:fixed_point_reader(proof['gemeinsamer_messvektor']) for key,proof in pairs.items()}
            nominal={n:fixed_point_reader(centre_point(n)) for n in group} if p>25 else {}
            for e in sorted(set(checks)):
                table={n:evaluate(n,e) for n in group}
                for n,read in nominal.items():
                    table[n]['mitten_am_nennwert']=check_reading(n,read(e))
                for n,row in table.items():
                    pair_key='_'.join(n.split('_')[:2])
                    if p>25 and e>=Q(pairs[pair_key]['obere_halbe_distanz']):
                        # A joint guarantee with the reference is impossible when all readings agree.
                        refname='N23_'+n.split('_')[1]
                        selected=readers[pair_key](e)
                        ref_ok=check_reading(refname,selected)
                        sample_ok=check_reading(n,selected)
                        assert not set(ref_ok)&set(sample_ok)
                        assert set(row['garantiert'])<=set(sample_ok)
                        assert set(evaluate(refname,e)['garantiert'])<=set(ref_ok)
                        row['gleichlesung']={'referenz_erfolg':ref_ok,'testfall_erfolg':sample_ok}
                result['tests'].setdefault(str(p),{})[str(e)]=table
            result['schranken'][str(p)]=dict(kritisch=closest,leser_test=str(lower),
                kollektiv_garantiert=all(len(row['garantiert'])==len(MASS) for row in result['tests'][str(p)][str(lower)].values()),
                belegte_kollision=str(hi),paare=pairs)
            if p>25:
                cumulative=original+[n for n in states if n not in original and int(n.split('_')[-1])<=p]
                remaining={n:evaluate(n,lower) for n in cumulative if n not in group}
                covered=sum(len(row['garantiert'])==len(MASS) for row in remaining.values())
                covered+=sum(len(row['garantiert'])==len(MASS) for row in result['tests'][str(p)][str(lower)].values())
                result['schranken'][str(p)]['kumulativer_katalog']={'gesamt':len(cumulative),'garantiert':covered}
        assert result['schranken']['25']['kollektiv_garantiert']
        from nullgrenze import prove
        check_manifest(HERE,'NULLGRENZPLAN.sha256')
        result['stetiger_nullgrenztest']=prove(native,pair,ref,states['N23_heavy'],
            result['stationaere_berechnungen']['N26_heavy_27'],sites,old,geos)
    return result


def main():
    if not __debug__:raise SystemExit('Python ohne -O starten.')
    parser=argparse.ArgumentParser()
    parser.add_argument('--erzeugen',action='store_true')
    args=parser.parse_args()
    check_manifest(HERE,'VORAB.sha256')
    if not args.erzeugen:check_manifest(HERE,'SHA256SUMS')
    source=HERE/'quellen'/PLAN['quellpaket']
    assert sha256(source.read_bytes()).hexdigest()==PLAN['paket_sha256']
    with TemporaryDirectory() as tmp:
        base=Path(tmp)
        with ZipFile(source) as archive:archive.extractall(base)
        check_manifest(base,'SHA256SUMS')
        sys.path.insert(0,str(base))
        out=run(base)
    payload=json.dumps(out,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode()
    target=HERE/'Grenzregister.json.gz'
    if args.erzeugen:target.write_bytes(gzip.compress(payload,mtime=0))
    else:assert gzip.decompress(target.read_bytes())==payload
    for p,x in out['schranken'].items():
        print(p,x['kritisch'],float(Q(x['leser_test'])),float(Q(x['belegte_kollision'])),x['kollektiv_garantiert'])
        for e,rows in out['tests'][p].items():
            print(' ',e,sum(len(r['garantiert'])==7 for r in rows.values()),'/',len(rows))
    print('Alle Zertifikate und Register kontrolliert.')


if __name__=='__main__':main()
