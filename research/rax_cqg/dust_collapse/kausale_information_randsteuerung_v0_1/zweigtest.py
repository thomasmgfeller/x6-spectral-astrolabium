"""Joint smooth-data obstruction for a common binary preparation signal."""
import argparse,gzip,json
from fractions import Fraction as Q
from pruefen_kausal import ROOT,sources,manifest,audit_sites
from steuerung import LocalControl
from zweigbox import prove


def run():
    manifest(ROOT,'ZWEIGPLAN.sha256')
    with sources(with_native=True) as (geos,states,solver,old,masses,last,archived,native):
        pair,ref=native.archived('N22.json'),native.archived('N23.json')
        out={'zweige':{},'paare':{}}
        tags,_=audit_sites(geos,states,old)
        for side in ('heavy','light'):
            for size,receivers in [('N25',1),('N26',2)]:
                name=size+'_'+side
                rec=last['stationaere_berechnungen'][name+'_27']
                proof=prove(native,pair,ref,states['N23_'+side],rec,old,archived,geos,side,receivers)
                out['zweige'][name]=proof
                if name=='N26_heavy':
                    orig=last['stetiger_nullgrenztest']
                    assert all(proof['teilintervalle'][0][k]==v for k,v in orig.items())
                print(name,proof['einfacher_faktor'],float(Q(proof['kontraktion'])),flush=True)
        allmask={g:sorted(set(old)|set(extra)) for g,extra in tags.items()}
        for a,b in [(26,28),(26,29),(28,29)]:
            roles={(g,i):f'alt_{i}' if i in old else f'frei_{g}_{i}' for g in (a,b) for i in allmask[g]}
            for t in masses:
                model=LocalControl(geos,solver,(a,b),allmask,t)
                trial=model.run(roles)
                out['paare'].setdefault(f'{a}/{b}',{})[str(t)]=trial
            print('Freie Zusatzbefehle',a,b,'Erfolge',sum(row['moeglich'] for row in out['paare'][f'{a}/{b}'].values()),flush=True)
        return out


if __name__=='__main__':
    if not __debug__:raise SystemExit('Ohne -O starten')
    p=argparse.ArgumentParser();p.add_argument('--erzeugen',action='store_true');a=p.parse_args()
    if not a.erzeugen:manifest(ROOT,'SHA256SUMS')
    payload=json.dumps(run(),sort_keys=True,ensure_ascii=False,separators=(',',':')).encode()
    target=ROOT/'Zweigregister.json.gz'
    if a.erzeugen:target.write_bytes(gzip.compress(payload,mtime=0))
    else:assert gzip.decompress(target.read_bytes())==payload
    print('Zweigregister geprüft.')
