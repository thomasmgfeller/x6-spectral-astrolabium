"""Replay archived controls and apply the frozen readers to the independently generated series."""
import argparse
from fractions import Fraction as Q
import gzip,json
from hashlib import sha256
from vorlauf import ROOT,PLAN,MASS,EPS,canonical,environment
from lesen import predictions,scalar_test
from generieren import generate


def verify_seal():
    for line in (ROOT/'VORAB.sha256').read_text().splitlines():
        h,name=line.split(maxsplit=1)
        assert sha256((ROOT/name).read_bytes()).hexdigest()==h,name


def old_controls(old,local,solver,geos,states,archive,bank):
    count=0
    for key in ['20','21']:
        expected=archive['transfer'][key]['tests']
        for name,checks in expected.items():
            st=states[name];n=len(st['y'])+3
            audit=predictions(bank,bank['eichungen'][key],local,st,False,n,MASS,
                lambda t,cmd:scalar_test(geos[n][0],t,cmd,solver.solve))
            for t,v in checks.items():
                run=audit[t]
                assert run['abweichende_orte']==v['nominal_falsche_orte']
                assert run['ohne_abstandsgarantie']==v['ohne_garantie']
                assert run['nominal']['beide']==v['nominale_feldgleichung']['beide']
                count+=1
    assert count==56
    return count


def extension(old,geos,st):
    from itertools import product
    n0=len(st['y'])
    n=n0+3
    b,c,r=n0,n0+1,n0+2
    assert set(map(tuple,st['order']))=={(i,j) for i,j in geos[n][0][3] if max(i,j)<n0}
    def sub(a,b):return a[0]-b[1],a[1]-b[0]
    Y=[tuple(map(Q,row)) for row in st['y']]
    span=sub(Y[7],Y[3])
    Y.extend([Y[21],Y[7],tuple(x+y/16 for x,y in zip(Y[7],span))])
    ranges={}
    for branch,row in geos[n][1].items():
        rel=set(map(tuple,row['ordnung']))
        assert all(Y[i][1]<Y[j][0] for i,j in rel)
        k=old.weights(rel,n)
        low={}
        for p in (b,c,r):
            z=Q(19)
            for (i,j),gain in k.items():
                if j==p:
                    lo,hi=sub(Y[j],Y[i])
                    assert lo>0
                    z+=min(gain*lo*lo,gain*hi*hi)
            assert z>0
            low[str(p)]=str(z)
        ranges[str(branch)]=low
    return ranges


def run(controls_only):
    verify_seal()
    bank=json.loads(gzip.decompress((ROOT/'Eichung.json.gz').read_bytes()))
    with environment() as (old,local,solver,geos,states,archive,native):
        controls=old_controls(old,local,solver,geos,states,archive,bank)
        if controls_only:return controls
        fresh=generate(native)
        out={}
        for name,record in sorted(fresh.items()):
            st=record['quelle'];n=len(st['y'])+3
            u=[8*old.GAIN*i for i in old.dust_input(st)['j01']]
            assert 0<u[0]<=u[1]
            measure=extension(old,geos,st)
            fits={}
            for key,fit in bank['eichungen'].items():
                fits[key]=predictions(bank,fit,local,st,True,n,MASS,lambda t,cmd:scalar_test(geos[n][0],t,cmd,solver.solve))
            out[name]=dict(leser=fits,U=list(map(str,u)),neue_dichte_unten=measure)
        return dict(archivkontrollen=controls,neue_rechnungen=out),fresh


def write_or_compare(name,data,produce):
    target=ROOT/name
    payload=canonical(data)
    if produce:target.write_bytes(gzip.compress(payload,compresslevel=9,mtime=0))
    else:assert gzip.decompress(target.read_bytes())==payload,name


if __name__=='__main__':
    if not __debug__:raise SystemExit('Python ohne -O verwenden.')
    parser=argparse.ArgumentParser()
    parser.add_argument('--erzeugen',action='store_true')
    parser.add_argument('--nur-kontrolle',action='store_true')
    opt=parser.parse_args()
    result=run(opt.nur_kontrolle)
    if opt.nur_kontrolle:
        print('Archivvergleich bestanden:',result)
    else:
        report,sources=result
        write_or_compare('Transferregister.json.gz',report,opt.erzeugen)
        write_or_compare('Neue_Praeparationen.json.gz',sources,opt.erzeugen)
        print('PASS – Quellen, Archivvergleich und Transferregister reproduzierbar berechnet.')
