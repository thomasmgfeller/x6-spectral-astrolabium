"""Rebuild early-birth geometries and verify exact dust/scalar certificates offline.

Default: independent certificate checks, no linear solve. --solve additionally
repeats all archived linear solves. No free early dust equations are solved.
"""
from pathlib import Path
from fractions import Fraction as Q
from hashlib import sha256
import argparse
import gzip
import json
import sympy as sp

import skalar_kern as kernel
import kragen
from steuerung import LocalControl

ROOT=Path(__file__).resolve().parent
SIZES=(23,25,26)
COEFF=(1,-9,16,-8)


def load(name):
    return json.loads(gzip.decompress((ROOT/name).read_bytes()))


def relations(rows):
    return {tuple(row) for row in rows}


def interval_sizes(order,n):
    return {(a,b):sum((a,x) in order and (x,b) in order for x in range(n)) for a,b in order}


def ordinal(prefix,old,n,pn=7):
    return old|{(n+a,n+b) for a,b in prefix}|{(n+a,b) for a in range(pn) for b in range(n)}


def prefixes(data):
    output={}
    for k in (1,2,3):
        base=relations(data['prefixes'][str(k)])
        for mask in range(64):
            past={i for i in range(6) if mask>>i&1}
            if any(a not in past for a,b in base if b in past):
                continue
            output[k,mask]=base|{(i,6) for i in past}
    assert len(output)==32
    return output


def dust_checks(data,ps):
    output={}
    for (k,mask),prefix in ps.items():
        past={i for i in range(6) if mask>>i&1}
        old_prefix=relations(data['prefixes'][str(k)])
        maxima={i for i in past if not any((i,j) in old_prefix for j in past)}
        for n in SIZES:
            old=relations(data['old_orders'][str(n)])
            joint=ordinal(prefix,old,n)
            sizes=interval_sizes(joint,n+7)
            assert all(sizes[edge]==h for edge,h in interval_sizes(old,n).items())
            cross=[(a-n,b,COEFF[h]) for (a,b),h in sorted(sizes.items()) if a>=n and b<n and h<4]
            targets={b for a,b,c in cross}
            assert all((n+6,i) in joint for i in data['sites'])
            good=[]
            free_affected=set()
            for name,state in data['states'].items():
                if state['n']!=n:continue
                free_w=set(data['free_weight_sites_N23'])|set(range(23,n-1))
                free_T=set(data['free_clock_sites_N23'])|set(range(23,n-1))
                # Delta D_b is identically zero because no new coefficient
                # ends at any old free positive density variable.
                assert not free_w&targets
                # Delta G_b = -w_b sum_a c_ab (T_b-T_a) vanishes identically
                # for every affected free clock, for all early clock values.
                assert all(list(map(Q,state['w'][b]))==[0,0] for b in free_T&targets)
                free_affected|=free_T&targets
                good.append(name)
            output[f'{k}/{mask}/N{n}']={
                'birth_past':sorted(past),
                'two_chain_predecessors':len(past)==2 and len(maxima)==1,
                'new_event_reaches_all_sources':True,'source_count':len(data['sites']),
                'cross_terms':[list(row) for row in cross],
                'affected_old_sites':sorted(targets),
                'affected_free_clock_zero_sites':sorted(free_affected),
                'states':sorted(good),'preserved_state_count':len(good),
            }
    assert sum(row['preserved_state_count'] for row in output.values())==1088
    return output


def scalar_base(base):
    n=base['n']
    rel=relations(base['order'])
    L=kernel.laplace(kernel.weights(rel,n),n)
    assert L==sp.Matrix(base['archived_L']).applyfunc(sp.Rational)
    full={}
    for branch in (11,13):
        rr=relations(base['receiver_orders'][str(branch)])
        full[branch]=kernel.laplace(kernel.weights(rr,n+1),n+1)
        assert full[branch]==sp.Matrix(base['archived_full'][str(branch)]).applyfunc(sp.Rational)
    a,b=[[-full[r][i,n] for i in range(n)] for r in (11,13)]
    assert a==list(map(sp.Rational,base['a0']))
    assert b==list(map(sp.Rational,base['b0']))
    assert (sum(a),sum(b))==(7,32)


def enlarged_scalar(prefix,base):
    n=base['n'];size=n+7
    old=relations(base['order'])
    rel=ordinal(prefix,old,n)
    L=kernel.laplace(kernel.weights(rel,size),size)
    full={}
    for branch in (11,13):
        old_full=relations(base['receiver_orders'][str(branch)])
        assert {(a,b) for a,b in old_full if n not in (a,b)}==old
        assert (0,n) in old_full
        extended=rel|{(a,size) for a,b in old_full if b==n}|{(a,size) for a in range(n,size)}
        full[branch]=kernel.laplace(kernel.weights(extended,size+1),size+1)
    a,b=[[-full[r][i,size] for i in range(size)] for r in (11,13)]
    assert a==list(map(sp.Rational,base['a0']))+[0]*7
    assert b==list(map(sp.Rational,base['b0']))+[0]*7
    for branch,vec in ((11,a),(13,b)):
        assert full[branch][:size,:size]==L+sp.diag(*vec)
    return (size,full,L,rel,a,b,base['c']),{}


def vector(encoded,n):
    assert all(0<=int(i)<n for i in encoded)
    return sp.Matrix([sp.Rational(encoded.get(str(i),'0')) for i in range(n)])


def sparse(v):
    return {str(i):str(x) for i,x in enumerate(v) if x}


def verify_single(geometry,sites,t,key,row):
    """Direct field/source checks; independent of the feasibility solver."""
    assert row['moeglich'] is True
    n,full,L,rel,a,b,c=geometry[0]
    label=str(key)
    field=vector(row['felder'][label],n)
    reachable={1}|{v for u,v in rel if u==1}
    assert all(field[i]==0 for i in set(range(n))-reachable)
    active={i for i in range(n) if a[i] or b[i]}
    assert all(field[i]==1 for i in {6,11,13}|(active-set(sites)))
    source=(L+t*sp.eye(n))*field
    assert all(source[i]==0 for i in set(range(n))-set(sites))
    assert sparse(source)==row['befehle'][label]['quelle']
    loads=[]
    for branch in (11,13):
        total=(full[branch]+t*sp.eye(n+1))*sp.Matrix.vstack(field,sp.ones(1,1))
        assert total[n]==0
        load=total[:n,0]-source
        assert all(load[i]==0 for i in set(range(n))-set(sites))
        loads.append(load)
    assert loads[0]==loads[1]
    assert sparse(loads[0])==row['befehle'][label]['last']
    assert row['regel']=={
        'quelle':{f'Ort_{i}':str(source[i]) for i in sites},
        'last':{f'Ort_{i}':str(loads[0][i]) for i in sites},
    }


def independent_common_system(geos,keys,sites,t):
    """Reassemble shared source/load constraints without LocalControl."""
    offsets={};width=0
    for key in keys:
        offsets[key]=width;width+=geos[key][0][0]
    rows=[];values=[];names=[]
    def push(key,name,local,value):
        row=sp.zeros(1,width)
        start=offsets[key]
        row[:,start:start+len(local)]=sp.Matrix([list(local)])
        rows.append(row);values.append(value);names.append(f'{key}/{name}')
    for key in keys:
        n,full,L,rel,a,b,c=geos[key][0]
        eye=sp.eye(n)
        reachable={1}|{v for u,v in rel if u==1}
        active={i for i in range(n) if a[i] or b[i]}
        for i in sorted(set(range(n))-reachable):
            push(key,f'Feld_{i}',eye.row(i),0)
        for i in sorted(set(range(n))-set(sites)):
            push(key,f'Quelle_{i}',L.row(i)+t*eye.row(i),0)
        for i in sorted({6,11,13}|(active-set(sites))):
            push(key,f'Sollwert_{i}',eye.row(i),1)
        push(key,'Empfaenger',[a[i] if a[i]==b[i] else 0 for i in range(n)],15+t)
    reference=keys[0]
    nr,_,Lr,_,ar,_,_=geos[reference][0]
    start0=offsets[reference]
    for key in keys[1:]:
        n,_,L,_,a,_,_=geos[key][0]
        start=offsets[key]
        for i in sites:
            row=sp.zeros(1,width)
            row[:,start:start+n]=L.row(i)+t*sp.eye(n).row(i)
            row[:,start0:start0+nr]-=Lr.row(i)+t*sp.eye(nr).row(i)
            rows.append(row);values.append(0);names.append(f'Quelle/{key}.{i}={reference}.{i}')
            row=sp.zeros(1,width)
            row[0,start+i]=a[i];row[0,start0+i]-=ar[i]
            rows.append(row);values.append(a[i]-ar[i]);names.append(f'Last/{key}.{i}={reference}.{i}')
    assert len(set(names))==len(names)
    return sp.Matrix.vstack(*rows),sp.Matrix(values),names


def verify_failure(geos,keys,sites,t,row):
    assert row['moeglich'] is False
    A,b,names=independent_common_system(geos,keys,sites,t)
    evidence=row['zeugnis']
    assert set(evidence)<=set(names)
    dual=sp.Matrix([sp.Rational(evidence.get(name,'0')) for name in names])
    assert (dual.T*A).is_zero_matrix
    assert (dual.T*b)[0]==1


def verify_manifest():
    manifest=ROOT/'STATIONARITAET.sha256'
    for line in manifest.read_text().splitlines():
        digest,name=line.split(maxsplit=1)
        assert sha256((ROOT/name).read_bytes()).hexdigest()==digest,name


def main():
    if not __debug__:raise SystemExit('Python ohne -O starten.')
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--solve',action='store_true',help='Also repeat all exact linear solves')
    parser.add_argument('--dust-only',action='store_true',help='Only verify old dust residual deltas')
    args=parser.parse_args()
    verify_manifest()
    data=load('Stationaritaetsdaten.json.gz')
    result=load('Stationaritaetsregister.json.gz')
    ps=prefixes(data)
    assert dust_checks(data,ps)==result['cases']
    print('96 Geometrien; 1088 exakte Erhaltungsprüfungen der alten Staubresiduen: PASS.',flush=True)
    if args.dust_only:return
    for base in data['scalar_geometries'].values():scalar_base(base)
    geos={(k,mask,n):enlarged_scalar(p,data['scalar_geometries'][str(n)]) for (k,mask),p in ps.items() for n in SIZES}
    sites=data['sites'];ts=list(map(sp.Rational,data['scalar_parameters']))
    masks={key:sites for key in geos}
    single=0;common=0
    for key,geo in geos.items():
        for t in ts:
            row=result['scalar'][str(key)][str(t)]
            verify_single(geo,sites,t,key,row)
            if args.solve:
                roles={(key,i):f'Ort_{i}' for i in sites}
                assert LocalControl(geos,kragen,[key],masks,t).run(roles)==row
            single+=1
    print(f'{single} stationäre Skalarfelder für bekannte Fortsetzung und beide Empfänger: PASS.',flush=True)
    for k,mask in ps:
        keys=[(k,mask,n) for n in SIZES]
        for t in ts:
            row=result['scalar_common_unknown_continuation'][f'{k}/{mask}'][str(t)]
            verify_failure(geos,keys,sites,t,row)
            if args.solve:
                roles={(key,i):f'Ort_{i}_Prefix_{k}_{mask}' for key in keys for i in sites}
                assert LocalControl(geos,kragen,keys,masks,t).run(roles)==row
            common+=1
    print(f'{common} Nullzeugen schließen gemeinsame Regeln bei unbekannter Fortsetzung aus: PASS.',flush=True)
    assert (single,common)==(672,224)
    print('Feste Frühpräparation. Keine neuen freien Staubgleichungen, keine P3-Radien gelöst.')


if __name__=='__main__':main()
