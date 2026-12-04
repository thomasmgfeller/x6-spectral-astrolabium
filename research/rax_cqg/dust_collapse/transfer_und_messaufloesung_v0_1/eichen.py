"""Build the three calibration records with archived cases only."""
import argparse
from fractions import Fraction as Q
import gzip
from vorlauf import ROOT,MASS,EPS,canonical,environment


def calculate():
    with environment() as (_,local,_,geos,states,results,native):
        material=results['materietest']
        sites=material['maske']
        bank={}
        for i in sites:
            bank[str(i)]={name:{f:[str(lo),str(hi)] for f,(lo,hi) in local.features(s,i).items()} for name,s in sorted(states.items())}
        fits={}
        for key in ('20','21','20+21'):
            train={k:s for k,s in states.items() if k.startswith('N23_') or k.endswith('_'+key) or key=='20+21'}
            assert len(train)==(10 if key=='20+21' else 6)
            record=local.tests(geos,train,material,[EPS],MASS)
            tab=record['partitionen'][record['aufloesung'][str(EPS)]]['steuerung']
            assert all(fit['erreichbar'] for fit in tab.values())
            fits[key]=dict(referenzen=sorted(train),befehle={m:fit['befehle'] for m,fit in sorted(tab.items())})
        return dict(orte=sites,referenz_grundordnung={k:len(v['y'])+3 for k,v in states.items()},merkmale=bank,eichungen=fits)


if __name__=='__main__':
    pa=argparse.ArgumentParser()
    pa.add_argument('--erzeugen',action='store_true')
    args=pa.parse_args()
    output=canonical(calculate())
    p=ROOT/'Eichung.json.gz'
    if args.erzeugen:
        p.write_bytes(gzip.compress(output,compresslevel=9,mtime=0))
    else:
        assert gzip.decompress(p.read_bytes())==output
    print('Drei Eichungen aus den zehn Archivpräparationen reproduziert.')
