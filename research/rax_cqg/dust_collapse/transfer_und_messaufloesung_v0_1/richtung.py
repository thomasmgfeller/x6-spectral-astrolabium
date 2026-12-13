"""Directional response at a marked material site, relative to a local N23 calibration band."""
from fractions import Fraction as Q
from itertools import product
import argparse,gzip,json
from vorlauf import ROOT,MASS,EPS,canonical,environment
from lesen import distance,bounds,scalar_test


def design(boxes,side):
    ref=boxes['N23_'+side]
    rows=[]
    for k,(rl,rh) in sorted(ref.items()):
        for low,high in [('N25','N26'),('N26','N25')]:
            left=[box[k][1] for name,box in boxes.items() if name.startswith(low+'_'+side+'_')]
            right=[box[k][0] for name,box in boxes.items() if name.startswith(high+'_'+side+'_')]
            gap=min(rl-max(left),min(right)-rh)
            if gap>0:
                rows.append((gap,k,low,high))
    if not rows:return None
    gap,k,low,high=min(rows,key=lambda v:(-v[0],v[1],v[2]))
    return dict(merkmal=k,unten=low,oben=high,abstand=str(gap),
                band=[str(ref[k][0]-EPS),str(ref[k][1]+EPS)])


def train():
    with environment() as (_,local,_,geos,states,mat,_):
        new=json.loads(gzip.decompress((ROOT/'Neue_Praeparationen.json.gz').read_bytes()))
        states={**states,**{k:v['quelle'] for k,v in new.items()}}
        fit=json.loads(gzip.decompress((ROOT/'Diagnoseregister.json.gz').read_bytes()))['nacheichung']
        control=fit['partitionen'][fit['aufloesung'][str(EPS)]]['steuerung']
        assert len(states)==18 and all(z['erreichbar'] for z in control.values())
        bank={}
        for i in mat['materietest']['maske']:
            boxes={k:local.features(s,i) for k,s in states.items()}
            bank[str(i)]=dict(regeln={s:design(boxes,s) for s in ['heavy','light']},
                referenzen={k:{code:list(map(str,v)) for code,v in b.items()} for k,b in boxes.items()})
        return dict(orte=bank,befehl={k:v['befehle'] for k,v in control.items()})


FAMILY={'N23':26,'N25':28,'N26':29}


class Site:
    def __init__(self,config,observed):
        self.box={n:{k:tuple(map(Q,v)) for k,v in b.items()} for n,b in config['referenzen'].items()}
        self.rules=config['regeln'];self.obs=observed
        self.centre={k:(lo+hi)/2 for k,(lo,hi) in observed.items()}
        self.d={n:bounds(observed,b) for n,b in self.box.items()}
        self.nominal=self.read(self.centre)
        best=min(hi for _,hi in self.d.values())
        possible_templates=[s for s,(lo,_) in self.d.items() if lo<=best]
        self.possible=set()
        for n in possible_templates:
            typ,side=n.split('_')[:2]
            r=self.rules[side]
            if r is None:
                self.possible.add(FAMILY[typ]);continue
            a,b=map(Q,r['band'])
            lo,hi=observed[r['merkmal']]
            if lo-EPS<a:self.possible.add(FAMILY[r['unten']])
            if hi+EPS>b:self.possible.add(FAMILY[r['oben']])
            if lo-EPS<=b and hi+EPS>=a:self.possible.add(26)
        assert self.nominal in self.possible

    def read(self,point):
        near=min(self.box,key=lambda n:(distance(point,self.box[n]),n))
        family,side=near.split('_')[:2]
        r=self.rules[side]
        if r is None:return FAMILY[family]
        x=point[r['merkmal']];lo,hi=map(Q,r['band'])
        return FAMILY[r['unten']] if x<lo else FAMILY[r['oben']] if x>hi else 26

    def alternatives(self):
        if hasattr(self,'witnesses'):return self.witnesses
        witnesses={}
        for side,r in self.rules.items():
            if not r:continue
            k=r['merkmal'];lo,hi=self.obs[k]
            for limit in (hi-EPS,lo+EPS):
                point={**self.centre,k:limit}
                if any(max(abs(point[m]-a),abs(point[m]-b))>EPS for m,(a,b) in self.obs.items()):
                    continue
                n=self.read(point)
                if n!=self.nominal:
                    witnesses[n]=dict(merkmal=k,lesung=str(limit),neue_klasse=n)
        self.witnesses=witnesses
        return witnesses


def evaluate(bank,geo,source,local,solver):
    sites={int(i):Site(cfg,local.features(source,int(i))) for i,cfg in bank['orte'].items()}
    n=geo[0]+1
    centre_allowed=all(all(hi-lo<=2*EPS for lo,hi in s.obs.values()) for s in sites.values())
    assert centre_allowed
    results={}
    for t in MASS:
        action=bank['befehl'][str(t)]
        def cmd(typ,i):
            return tuple(Q(action[str(typ)][k].get(str(i),'0')) for k in ('vorbereitungsquelle','zusatzlast'))
        chosen={i:cmd(s.nominal,i) for i,s in sites.items()}
        phys=scalar_test(geo,t,chosen,solver.solve)
        uncertain=[i for i,s in sites.items() if any(cmd(typ,i)!=cmd(n,i) for typ in s.possible)]
        witness=None
        if not phys['beide']:witness={'typ':'Mitten'}
        elif uncertain:
            for i in uncertain:
                for typ,why in sites[i].alternatives().items():
                    if cmd(typ,i)==chosen[i]:continue
                    alt=dict(chosen);alt[i]=cmd(typ,i)
                    fail=scalar_test(geo,t,alt,solver.solve)
                    if not fail['beide']:
                        witness=dict(typ='Einzelort',ort=i,verschiebung=why,feldgleichung=fail);break
                if witness:break
        status='GARANTIERT' if not uncertain else 'GEGENBEISPIEL' if witness else 'OFFEN'
        assert status!='GARANTIERT' or phys['beide']
        results[str(t)]=dict(nominal=phys,fehlerstatus=status,zeuge=witness,ohne_garantie=uncertain)
    return dict(nennklassen={str(i):s.nominal for i,s in sites.items()},tests=results)


if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--erzeugen',action='store_true');args=parser.parse_args()
    payload=canonical(train());target=ROOT/'Richtungseichung.json.gz'
    if args.erzeugen:target.write_bytes(gzip.compress(payload,compresslevel=9,mtime=0))
    else:assert gzip.decompress(target.read_bytes())==payload
    print('Richtungsleser und Befehle aus den Entwicklungsdaten bestimmt.')
