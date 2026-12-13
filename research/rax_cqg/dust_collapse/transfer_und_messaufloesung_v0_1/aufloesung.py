"""Post-test engineering bounds with fixed flow features, unit gain and a resolution-dependent dead band."""
import argparse,gzip,json
from fractions import Fraction as Q
from hashlib import sha256
from vorlauf import ROOT,EPS,MASS,canonical,environment
from lesen import distance,scalar_test
from richtung import FAMILY


def get(file):
    return json.loads(gzip.decompress((ROOT/file).read_bytes()))


def scores(obs,ref,e):
    assert obs.keys()==ref.keys()
    low=Q(0);high=Q(0)
    for k,(a,b) in obs.items():
        l,h=ref[k]
        low=max(low,l-b-e,a-h-e)
        high=max(high,l-a+e,b+e-h)
    return low,high


def classes(sample,templates,rules,e):
    d={key:scores(sample,box,e) for key,box in templates.items()}
    upper=min(i[1] for i in d.values())
    # Each true nearest template is in this superset for all allowed readings.
    options=set()
    for name,(lo,hi) in d.items():
        if lo>upper:continue
        typ,side=name.split('_')[:2]
        rule=rules[side]
        if not rule:options.add(FAMILY[typ]);continue
        l,h=map(Q,rule['band'])
        l+=EPS-e;h+=e-EPS
        a,b=sample[rule['merkmal']]
        if a-e<l:options.add(FAMILY[rule['unten']])
        if b+e>h:options.add(FAMILY[rule['oben']])
        if a-e<=h and b+e>=l:options.add(26)
    assert options
    return options


def run():
    direction=get('Richtungseichung.json.gz')
    folge=get('Folgeregister.json.gz')
    fresh={k:v['quelle'] for fn in ('Neue_Praeparationen.json.gz','Folgepraeparationen.json.gz') for k,v in get(fn).items()}
    with environment() as (old,local,solver,geos,states,archive,_):
        all_states={**states,**fresh}
        assert len(all_states)==26
        boxes={int(i):{n:{k:tuple(map(Q,v)) for k,v in b.items()} for n,b in c['referenzen'].items()} for i,c in direction['orte'].items()}
        observations={n:{i:local.features(st,i) for i in boxes} for n,st in all_states.items()}
        answers={}
        for e in (EPS,Q(1,2048),Q(493,10**6)):
            table={}
            for name,st in sorted(all_states.items()):
                geo=len(st['y'])+3
                possible={i:classes(observations[name][i],boxes[i],direction['orte'][str(i)]['regeln'],e) for i in boxes}
                result=[]
                for t in MASS:
                    controls=direction['befehl'][str(t)]
                    def cmd(n,i):
                        return tuple(Q(controls[str(n)][k].get(str(i),'0')) for k in ('vorbereitungsquelle','zusatzlast'))
                    if all(all(cmd(n,i)==cmd(geo,i) for n in vals) for i,vals in possible.items()):
                        assert scalar_test(geos[geo][0],t,{i:cmd(geo,i) for i in boxes},solver.solve)['beide']
                        result.append(str(t))
                if e==EPS and name in folge['praeparationen']:
                    assert set(result)=={t for t,v in folge['praeparationen'][name]['richtung']['tests'].items() if v['fehlerstatus']=='GARANTIERT'}
                table[name]=result
            answers[str(e)]=table
        pair='N23_heavy|N26_heavy_25'
        proof=folge['gleichlesung'][pair]
        minimum=max(Q(d['huelldurchmesser']) for d in proof['orte'].values())/2
        upper=Q(494,10**6)
        assert minimum<upper
        assert all(not rec['loesbar'] for rec in proof['machbar'].values())
        assert set(proof['gleich'])==set(boxes)
        u,v=pair.split('|')
        assert old.dust_input(all_states[u])['raw']==old.dust_input(all_states[v])['raw']
        # Explicit joint reading at every site. It is reachable for all values in either certified box.
        common={}
        for i in boxes:
            a,b=observations[u][i],observations[v][i];point={}
            for k in a:
                l=min(a[k][0],b[k][0]);h=max(a[k][1],b[k][1]);m=(h+l)/2
                assert h-m<=minimum and m-l<=minimum
                point[k]=str(m)
            common[str(i)]=point
        return dict(garantierte_parameter_je_fall=answers,kollisionspaar=pair,
                    gemeinsame_lesung_ab=str(minimum),gemeinsame_lesung=common,
                    obere_schranke=str(upper),positive_steuerbefehle=18)


if __name__=='__main__':
    from auswerten import write_or_compare
    if not __debug__:raise SystemExit('Python ohne -O verwenden.')
    p=argparse.ArgumentParser();p.add_argument('--erzeugen',action='store_true');args=p.parse_args()
    write_or_compare('Aufloesungsregister.json.gz',run(),args.erzeugen)
    print('Auflösungsschranken auf dem abgeschlossenen Katalog geprüft.')
