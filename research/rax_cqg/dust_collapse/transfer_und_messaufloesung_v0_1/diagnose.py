"""After unblinding, distinguish a bad calibration from a local information obstruction."""
import argparse
from fractions import Fraction as Q
from functools import lru_cache
from hashlib import sha256
from itertools import combinations
import gzip,json
import sympy as sp
from vorlauf import ROOT,EPS,MASS,canonical,environment


def common_pair(geo,other,mask,same,mass,solver):
    n,m=geo[0],other[0]
    first,r1,names1,_=solver.conditions(geo,mask,mass)
    second,r2,names2,_=solver.conditions(other,mask,mass)
    A=sp.diag(first,second)
    b=sp.Matrix.vstack(r1,r2)
    names=[f'A/{s}' for s in names1]+[f'B/{s}' for s in names2]
    for i in same:
        A=A.col_join((geo[2]+mass*sp.eye(n)).row(i).row_join(-(other[2]+mass*sp.eye(m)).row(i)))
        row=sp.zeros(1,n+m)
        row[i]=geo[4][i];row[n+i]=-other[4][i]
        A=A.col_join(row)
        b=b.col_join(sp.Matrix([0,geo[4][i]-other[4][i]]))
        names.extend((f'gleiche_Quelle_{i}',f'gleiche_Last_{i}'))
    x=solver.solve(A,b)
    if x is not None:
        return {'loesbar':True}
    y=solver.solve(A.row_join(b).T,sp.Matrix([0]*A.cols+[1]))
    assert (y.T*A).is_zero_matrix and (y.T*b)[0]==1
    return dict(loesbar=False,widerspruch={n:str(a) for n,a in zip(names,y) if a})


def run():
    h=(ROOT/'DIAGNOSEPLAN.sha256').read_text().split()[0]
    assert h==sha256((ROOT/'Diagnoseplan.json').read_bytes()).hexdigest()
    new=json.loads(gzip.decompress((ROOT/'Neue_Praeparationen.json.gz').read_bytes()))
    with environment() as (_,local,solver,geos,states,previous,native):
        all_states={**states,**{k:v['quelle'] for k,v in new.items()}}
        mat=previous['materietest'];sites=mat['maske']
        obs={i:{k:local.features(s,i) for k,s in all_states.items()} for i in sites}
        labels={k:len(s['y'])+3 for k,s in all_states.items()}
        @lru_cache(maxsize=None)
        def joint(n,m,same,t):
            return common_pair(geos[n][0],geos[m][0],sites,same,t,solver)
        pairs={}
        for series in (22,23):
            for side in ('heavy','light'):
                group=[f'N23_{side}',f'N25_{side}_{series}',f'N26_{side}_{series}']
                for s1,s2 in combinations(group,2):
                    equality=[];separated=[];widths={}
                    for i in sites:
                        a,b=obs[i][s1],obs[i][s2]
                        assert a.keys()==b.keys()
                        width=max(max(a[k][1],b[k][1])-min(a[k][0],b[k][0]) for k in a)
                        gap=local.distance(a,b)[0]
                        if width<=2*EPS:
                            equality.append(i)
                            for k in a:
                                lo=min(a[k][0],b[k][0]);hi=max(a[k][1],b[k][1])
                                y=(lo+hi)/2
                                assert max(y-lo,hi-y)<=EPS
                        if gap>2*EPS:separated.append(i)
                        widths[str(i)]={'huelldurchmesser':str(width),'boxluecke':str(gap)}
                    pairs[f'{s1}|{s2}']=dict(gleiche_ablesung=equality,sicher_trennbar=separated,
                        orte=widths,steuerung={str(t):joint(labels[s1],labels[s2],tuple(equality),t) for t in MASS})
        fit=local.tests(geos,all_states,mat,[Q(0),EPS/2,EPS,2*EPS],MASS)
        return dict(paarzeuge=pairs,nacheichung=fit)


if __name__=='__main__':
    if not __debug__:raise SystemExit('Python ohne -O verwenden.')
    p=argparse.ArgumentParser();p.add_argument('--erzeugen',action='store_true');a=p.parse_args()
    data=canonical(run());f=ROOT/'Diagnoseregister.json.gz'
    if a.erzeugen:f.write_bytes(gzip.compress(data,compresslevel=9,mtime=0))
    else:assert gzip.decompress(f.read_bytes())==data
    print('Lokale Gleichlesungen und lineare Steuerbarkeit rechnerisch geprüft.')
