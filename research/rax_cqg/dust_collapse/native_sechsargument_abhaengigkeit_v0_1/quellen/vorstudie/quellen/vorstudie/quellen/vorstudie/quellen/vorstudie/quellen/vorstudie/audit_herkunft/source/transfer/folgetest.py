"""Independent Newton proposals using the original interval Jacobian, then exact certificates."""
import argparse,gzip,json,sys
from fractions import Fraction as Q
from hashlib import sha256
from itertools import combinations
import importlib.util
import mpmath as mp
from vorlauf import ROOT,MASS,EPS,canonical,environment
from auswerten import extension,verify_seal
from richtung import evaluate
from diagnose import common_pair


def generate_more(path,saved):
    sys.path.insert(0,str(path))
    spec=importlib.util.spec_from_file_location('originale_folgepruefung',path/'pruefen.py')
    mod=importlib.util.module_from_spec(spec);sys.modules[spec.name]=mod
    spec.loader.exec_module(mod)
    pair,ref=mod.archived('N22.json'),mod.archived('N23.json')
    out={}
    with mp.workdps(62):
        def real(q):
            v=Q(q)
            return mp.mpf(v.numerator)/v.denominator
        for label,prep in [('N25',mod.Preparation((23,),24)),('N26',mod.Preparation((23,24),25))]:
            rel,edges=mod.build_order(pair,ref,prep)
            for side in ('heavy','light'):
                centre=saved[f'{label}_{side}_23']['zentrum']
                for power in (24,25):
                    for step in range(1,5):
                        weight=Q(1,2**(power-1))-Q(step,4*2**power)
                        for iteration in range(24):
                            y,w=mod.fields(pair,side,power,[mod.I(v) for v in centre],prep)
                            y=[mod.I(v.mid()) for v in y];w=[mod.I(v.mid()) for v in w]
                            w[prep.terminal]=mod.I(weight)
                            f,J=mod.rows(y,w,edges,prep)
                            if max(v.mag() for v in f)<Q(1,10**40):break
                            delta=mp.lu_solve(mp.matrix([[real(v.mid()) for v in row] for row in J]),
                                               mp.matrix([-real(v.mid()) for v in f]))
                            centre=[str(Q(mp.nstr(real(v)+d,48))) for v,d in zip(centre,delta)]
                        else:raise ArithmeticError('Kein Newtonzentrum')
                    cert=mod.certify(pair,side,power,centre,edges,rel,prep)
                    radii=[Q(1,10**7)]*len(prep.clocks)+[Q(1,10**10)]*len(prep.weights)
                    y,w=mod.fields(pair,side,power,[mod.I(v)+mod.I(-r,r) for v,r in zip(centre,radii)],prep)
                    assert all(w[i].l>0 for i in set(range(len(w)))-set(mod.ZERO))
                    st=dict(side=side,order=sorted(rel),coeff=[[a,b,str(k)] for (a,b),k in sorted(edges.items())],
                            y=[v.data() for v in y],w=[v.data() for v in w])
                    out[f'{label}_{side}_{power}']=dict(quelle=st,zertifikat=cert,zentrum=centre)
    sys.path.pop(0)
    return out


def run():
    verify_seal()
    for row in (ROOT/'RICHTUNG_VORAB.sha256').read_text().splitlines():
        h,n=row.split(maxsplit=1)
        assert sha256((ROOT/n).read_bytes()).hexdigest()==h
    model=json.loads(gzip.decompress((ROOT/'Richtungseichung.json.gz').read_bytes()))
    saved=json.loads(gzip.decompress((ROOT/'Neue_Praeparationen.json.gz').read_bytes()))
    with environment() as (old,local,solver,geos,states,archive,native):
        fresh=generate_more(native,saved)
        res={}
        for name,rec in fresh.items():
            st=rec['quelle'];n=len(st['y'])+3
            U=[8*old.GAIN*v for v in old.dust_input(st)['j01']]
            assert min(U)>0
            density=extension(old,geos,st)
            res[name]=dict(richtung=evaluate(model,geos[n][0],st,local,solver),
                U=list(map(str,U)),neue_dichte_unten=density)
        mask=list(map(int,sorted(model['orte'],key=int)))
        pairtest={}
        for power in (24,25):
            for side in ('heavy','light'):
                sample={f'N23_{side}':states['N23_'+side],**{k:v['quelle'] for k,v in fresh.items() if k.endswith(f'_{side}_{power}')}}
                seen={name:{i:local.features(st,i) for i in mask} for name,st in sample.items()}
                for a,b in combinations(sorted(sample),2):
                    same=[];apart=[];widths={}
                    for i in mask:
                        x,y=seen[a][i],seen[b][i]
                        hull=max(max(x[k][1],y[k][1])-min(x[k][0],y[k][0]) for k in x)
                        gap=local.distance(x,y)[0]
                        widths[str(i)]=dict(huelldurchmesser=str(hull),boxluecke=str(gap))
                        if hull<=2*EPS:same.append(i)
                        if gap>2*EPS:apart.append(i)
                    n,m=[len(sample[k]['y'])+3 for k in [a,b]]
                    pairtest[a+'|'+b]=dict(gleich=same,trennbar=apart,orte=widths,
                        machbar={str(t):common_pair(geos[n][0],geos[m][0],mask,same,t,solver) for t in MASS})
        return fresh,dict(praeparationen=res,gleichlesung=pairtest)


if __name__=='__main__':
    from auswerten import write_or_compare
    if not __debug__:raise SystemExit('Python ohne -O verwenden.')
    p=argparse.ArgumentParser();p.add_argument('--erzeugen',action='store_true');a=p.parse_args()
    fresh,out=run()
    write_or_compare('Folgepraeparationen.json.gz',fresh,a.erzeugen)
    write_or_compare('Folgeregister.json.gz',out,a.erzeugen)
    print('Richtungsleser, neue Staubzustände und paarweise Feldgleichungen geprüft.')
