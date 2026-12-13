"""Exact transfer of the existing canonical gate family to the future-receiver controls.

The independent geometric inverse is comparison data, never the propagation
algorithm. All input relations and material support are rebuilt from the pinned
old model and snapshot. Field memories and two probe pairs are explicit added
device variables, not native dust degrees of freedom.
"""
from fractions import Fraction as Q
from hashlib import sha256
from pathlib import Path
import argparse
import gzip
import json

ROOT = Path(__file__).resolve().parent
PLAN_SHA = 'ec67a299d1449ab021b8f175098ab6324a9edabf65b4216a31e0b75d8c58ae5f'
INPUT_SHA = {'modell.json':'ebce0531bbfd58f0cec2d41a79c40bf2d2e3a182505a8c4f6d4b23016c6bfb29',
             'Stationaritaetsdaten.json.gz':'d81a72a11e5f4cd64af65c9dbf2fde795a2499925ad997ac89fc7c9ec52fbc9f'}
COEFF = (1,-9,16,-8)

def eye(n):
    return [[int(i==j) for j in range(n)] for i in range(n)]

def order(nodes, relation, reverse=False):
    counts = {x:sum(b==x for a,b in relation) for x in nodes}
    ranks = {x:i for i,x in enumerate(nodes)}
    ordered = sorted(nodes,key=lambda x:(counts[x],-ranks[x] if reverse else ranks[x]))
    index = {x:i for i,x in enumerate(ordered)}
    assert all(index[a]<index[b] for a,b in relation)
    return ordered

def coefficients(nodes, relation):
    predecessor = {x:{a for a,b in relation if b==x} for x in nodes}
    successor = {x:{b for a,b in relation if a==x} for x in nodes}
    c = {}
    for y,x in relation:
        n = len(successor[y]&predecessor[x])
        if n<len(COEFF):
            c[y,x] = COEFF[n]
    return c

def circuit(nodes, relation, source, receiver, *, transmit, listen, reverse=False):
    modes = [*nodes,'probe_A','probe_D']
    index = {x:i for i,x in enumerate(modes)}
    q,p = eye(len(modes)),eye(len(modes))
    c = coefficients(nodes,relation)
    ordered = order(nodes,relation,reverse)
    applied = []
    def gate(control,target,g):
        i,j = index[control],index[target]
        q[j] = [x+g*y for x,y in zip(q[j],q[i])]
        p[i] = [x-g*y for x,y in zip(p[i],p[j])]
        applied.append((control,target,g))
    for target in ordered:
        for control in ordered:
            if (control,target) in c:
                gate(control,target,c[control,target])
        if target==source and transmit:
            gate('probe_A',target,-1)
        if target==receiver:
            if listen:
                gate(target,'probe_D',1)
            saved = q[index['probe_D']].copy()
    assert q[index['probe_D']]==saved
    # No mixed q/p blocks occur for this direct gate family. This verifies the
    # full symplectic identity, not merely the q response.
    n = len(modes)
    for i in range(n):
        for j in range(n):
            assert sum(q[i][k]*p[j][k] for k in range(n))==int(i==j)
    return modes,q,p,applied

def sparse(modes,row):
    return {x:v for x,v in zip(modes,row) if v}

def row_stats(modes,row):
    g = row[modes.index('probe_A')]
    variance = sum(Q(v*v)*(Q(1) if x in ('probe_A','probe_D') else Q(1,2))
                   for x,v in zip(modes,row))
    return {'row':sparse(modes,row),'unit_source_mean':g,'negative_source_mean':-g,
            'active_zero_mean':0,'reference_variance':str(variance),
            'squared_unit_mean_to_variance':str(Q(g*g)/variance)}

def compute_report():
    assert sha256((ROOT/'Kanonischer_Pruefvertrag.md').read_bytes()).hexdigest()==PLAN_SHA
    inputs=ROOT/'audit_geometrie/eingaben'
    for name,h in INPUT_SHA.items():
        assert sha256((inputs/name).read_bytes()).hexdigest()==h
    model=json.loads((inputs/'modell.json').read_text())
    snapshot=json.loads(gzip.decompress((inputs/'Stationaritaetsdaten.json.gz').read_bytes()))
    reference=json.loads((ROOT/'audit_geometrie/Geometrie_Ergebnisse.json').read_text())
    assert reference['status']=='PASS'
    results={}
    counts={'geometries':0,'independent_position_coefficients':0,
            'independent_momentum_coefficients':0,'primary_source_cases':0,
            'symplectic_circuits':0,'alternative_linear_extensions':0,
            'true_late_source_controls':0}
    for name,base in model['bases'].items():
        n=base['dust_n']
        states=[v for v in snapshot['states'].values() if v['n']==n]
        supports=[{f'v{i}' for i,(lo,hi) in enumerate(s['w']) if Q(lo)>0} for s in states]
        assert supports and all(s==supports[0] for s in supports)
        M=supports[0]
        late=sorted(M-set(model['common_stem']))
        for variant,edges in base['receivers'].items():
            key=name+'/r'+variant
            original=set(map(tuple,edges))
            P=M|{a for a,b in original if b in M}
            assert P=={f'v{i}' for i in range(n)}
            nodes=[*base['nodes'],'r','r_star']
            relation=original|{(a,'r_star') for a in P}
            ref=reference['cases'][key]
            assert ref['nodes']==nodes
            c=coefficients(nodes,relation)
            A=[[-int(i==j)+c.get((y,x),0) for j,y in enumerate(nodes)]
               for i,x in enumerate(nodes)]
            assert A==ref['A']
            modes,q,p,gates=circuit(nodes,relation,None,'r_star',transmit=False,listen=False)
            for i in range(len(nodes)):
                for j in range(len(nodes)):
                    assert q[i][j]==-ref['G'][i][j]
                    assert p[i][j]==-A[j][i]
            counts['independent_position_coefficients']+=len(nodes)**2
            counts['independent_momentum_coefficients']+=len(nodes)**2
            counts['symplectic_circuits']+=1
            cases={}
            for source in ['v21',*late]:
                arms={}
                specifications={'on':(source,'r_star',True,True),
                                'off':(source,'r_star',False,True),
                                'disconnected':(source,'r_star',True,False),
                                'reversed':('r_star',source,True,True),
                                'reversed_off':('r_star',source,False,True)}
                for arm,(src,rec,tx,rx) in specifications.items():
                    ids,qq,pp,gg=circuit(nodes,relation,src,rec,transmit=tx,listen=rx)
                    other=circuit(nodes,relation,src,rec,transmit=tx,listen=rx,reverse=True)
                    assert (ids,qq,pp)==other[:3]
                    counts['symplectic_circuits']+=2
                    counts['alternative_linear_extensions']+=1
                    row=qq[ids.index('probe_D')]
                    arms[arm]=row_stats(ids,row)
                    expected=ref['G'][nodes.index(rec)][nodes.index(src)] if tx and rx else 0
                    assert row[ids.index('probe_A')]==expected
                    if arm=='on':
                        # Preserve explicit reciprocal probe kicks in the result.
                        arms[arm]['sender_final_momentum']=sparse(ids,pp[ids.index('probe_A')])
                        arms[arm]['receiver_final_momentum']=sparse(ids,pp[ids.index(rec)])
                        assert pp[ids.index(rec)][ids.index('probe_D')]==-1
                assert arms['reversed']==arms['reversed_off']
                assert arms['disconnected']['row']=={'probe_D':1}
                assert arms['on']['unit_source_mean']==-arms['on']['negative_source_mean']
                assert arms['on']['reference_variance']==str(Q(arms['off']['reference_variance'])+
                                                              arms['on']['unit_source_mean']**2)
                cases[source]=arms
                counts['primary_source_cases']+=1
            # A genuine future pulse occurs at a newly appended control event
            # after the saved read. It has no assigned material weight or clock.
            tail='control_after_read'
            tail_nodes=[*nodes,tail]
            tail_relation=relation|{(x,tail) for x in P|{'r_star'}}
            tail_records={}
            for tx in (False,True):
                ids,qq,pp,gg=circuit(tail_nodes,tail_relation,tail,'r_star',transmit=tx,listen=True)
                other=circuit(tail_nodes,tail_relation,tail,'r_star',transmit=tx,listen=True,reverse=True)
                assert (ids,qq,pp)==other[:3]
                counts['symplectic_circuits']+=2
                counts['alternative_linear_extensions']+=1
                tail_records[str(tx)]=row_stats(ids,qq[ids.index('probe_D')])
            assert tail_records['True']==tail_records['False']
            counts['true_late_source_controls']+=1
            results[key]={'field_pairs':len(nodes),'total_canonical_pairs':len(nodes)+2,
                          'phase_dimension':2*(len(nodes)+2),
                          'positive_material_support':sorted(M),'receiver_past':sorted(P),
                          'pure_field_position_matrix':q[:len(nodes)],
                          'pure_field_momentum_matrix':p[:len(nodes)],
                          'gates_without_probes':gates,'cases':cases,
                          'late_source_after_saved_read':tail_records['True']}
            counts['geometries']+=1
    return {'status':'PASS','source_commit':'6989647968c1ba7aa244e3f6a40b1adf58f6e8c6',
            'contract_sha256':PLAN_SHA,'input_sha256':INPUT_SHA,
            'geometric_reference_sha256':sha256((ROOT/'audit_geometrie/Geometrie_Ergebnisse.json').read_bytes()).hexdigest(),
            'device_model':'Existing N19 direct canonical gates, extended in size; no new native matter coupling.',
            'meanings':{'q':'Additional field-memory coordinates; not dust clocks or weights.',
                        'native_scalar_to_material_transfer':'ZERO under fixed preparation and zero coupling',
                        'positive_native_receiver':'EXCLUDED for the checked append-only unchanged-past contract',
                        'record':'Stored position of additional probe D; material derivation NOT_ESTABLISHED'},
            'counts':counts,'cases':results,'P3':'HOLD','pilot_radii':'8 NOT_RUN','P3_checkpoints':'60 NOT_RUN'}

if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Run without -O; assertions are part of this exact audit.')
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check',action='store_true')
    args=parser.parse_args()
    result=compute_report()
    content=json.dumps(result,ensure_ascii=False,sort_keys=True,indent=2)+'\n'
    path=ROOT/'Kanonische_Ergebnisse.json'
    if args.check:
        assert path.read_text()==content
    else:
        path.write_text(content)
    print(json.dumps({'status':result['status'],'counts':result['counts']},ensure_ascii=False,indent=2))
