#!/usr/bin/env python3
"""Lightweight exact integration of the three reduced-gluing audits.

Reads pinned audit outputs, reconstructs the source kernels and an independent
old-weight exclusion, and proves finite box inclusions. It imports none of the
three scientific implementations and runs no solver or new subdivision.
Default/--check are read-only; only --write replaces this script's register.
"""
from __future__ import annotations

import argparse
from fractions import Fraction as Q
import gzip
from hashlib import sha256
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE_SHA = 'd81a72a11e5f4cd64af65c9dbf2fde795a2499925ad997ac89fc7c9ec52fbc9f'
PUBLICATION_COMMIT = '5edbfaad828886c1a181a6f34ce89f82b4d56d83'
FREE_Y = (4,5,6,11,12,13,14,15,16,17,18,19,20,21,22)
FREE_W = (4,5,6,11,12,13,14,16,18,19,21)
VARIABLES = tuple('y'+str(i) for i in FREE_Y)+tuple('w'+str(i) for i in FREE_W)
INPUT_PATHS = (
    'audit_theorie/Theorieregister.json',
    'audit_intervalle/Intervallregister.json',
    'audit_intervalle/SUMMARY.json',
    'audit_herkunft/Zertifikatsregister.json',
    'audit_herkunft/Randparameterregister.json',
    'audit_herkunft/SUMMARY.json',
    'quellen/Stationaritaetsdaten.json.gz',
)


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def interval(values):
    require(len(values)==2,'interval must have two endpoints')
    lo,hi=map(Q,values)
    require(lo<=hi,'reversed interval')
    return lo,hi


def encoded_interval(values):
    return list(map(str,interval(values)))


def contains(outer, inner):
    lo,hi=interval(outer);a,b=interval(inner)
    return lo<=a and b<=hi


def subtract(a,b):
    al,ah=interval(a);bl,bh=interval(b)
    return al-bh,ah-bl


def square(a):
    lo,hi=interval(a)
    return (Q(0) if lo<=0<=hi else min(lo*lo,hi*hi),max(lo*lo,hi*hi))


def scaled(c,a):
    lo,hi=interval(a);c=Q(c)
    return (c*lo,c*hi) if c>=0 else (c*hi,c*lo)


def old_weight_row21(coefficients,y):
    """Independent direct polynomial enclosure; no implicit branch involved."""
    lower=upper=Q(19)
    for (i,j),c in sorted(coefficients.items()):
        if j==21:
            lo,hi=scaled(c,square(subtract(y[21],y[i])))
            lower+=lo;upper+=hi
    return lower,upper


def coefficients(rows):
    result={(int(i),int(j)):Q(c) for i,j,c in rows if Q(c)}
    require(len(result)==sum(bool(Q(c)) for i,j,c in rows),'duplicate source coefficient')
    return result


def geometric_coefficients(order,n):
    out={}
    for i,j in sorted(order):
        count=sum((i,k) in order and (k,j) in order for k in range(n))
        c=(1,-9,16,-8)[count] if count<4 else 0
        if c:out[i,j]=Q(c)
    return out


def read_inputs(study_root):
    data={};pins=[]
    for relative in INPUT_PATHS:
        raw=(study_root/relative).read_bytes()
        digest=sha256(raw).hexdigest()
        pins.append({'path':relative,'bytes':len(raw),'sha256':digest})
        if relative.endswith('.gz'):
            require(digest==SOURCE_SHA,'snapshot hash changed')
            raw=gzip.decompress(raw)
        data[relative]=json.loads(raw)
    return data,pins


def build(study_root):
    data,pins=read_inputs(study_root)
    theory=data[INPUT_PATHS[0]]
    intervals=data[INPUT_PATHS[1]]
    interval_summary=data[INPUT_PATHS[2]]
    provenance=data[INPUT_PATHS[3]]
    boundary=data[INPUT_PATHS[4]]
    provenance_summary=data[INPUT_PATHS[5]]
    snapshot=data[INPUT_PATHS[6]]
    require(theory['source_sha256']==intervals['source_sha256']==provenance['snapshot_sha256']==SOURCE_SHA,'audit source identity mismatch')
    require(theory['status']=='PASS_EXACT_REDUCED_EQUATIONS_AND_SCHUR_IDENTITIES','theory status changed')
    require(intervals['execution_status']=='PASS','interval status changed')
    require(provenance['source_commit']==PUBLICATION_COMMIT,'provenance publication identity changed')
    require(snapshot['density_constant']==19 and tuple(snapshot['kernel_coefficients'])==(1,-9,16,-8),'native normalization changed')
    require(tuple(snapshot['free_clock_sites_N23'])==FREE_Y and tuple(snapshot['free_weight_sites_N23'])==FREE_W,'source variable mask changed')
    require(tuple(theory['variables']['free_old_clocks'])==FREE_Y and tuple(theory['variables']['free_old_weights'])==FREE_W,'theory mask mismatch')
    require(tuple(theory['variables']['free_vector'])==VARIABLES,'theory variable order mismatch')
    require(tuple(intervals['variables'])==VARIABLES and tuple(interval_summary['variables'])==VARIABLES,'interval variable order mismatch')
    require(tuple(intervals['free_clock_sites'])==tuple(boundary['free_clock_sites'])==FREE_Y,'clock masks disagree')
    require(tuple(intervals['free_weight_sites'])==tuple(boundary['free_weight_sites'])==FREE_W,'weight masks disagree')
    require(boundary['old_fixed_zero_weight_sites']==[15,17,20,22],'held null stratum changed')
    for key,value in interval_summary.items():
        require(intervals[key]==value,'interval summary differs: '+key)
    for register in (theory,intervals,provenance,provenance_summary):
        require(register['P3']=='HOLD' and register['pilot_radii']=='8 NOT_RUN' and register['P3_checkpoints']=='60 NOT_RUN','research gate changed')
    require('D_rho' in theory['certificate_transfer']['conditional_full_neumann_certificate'],'weighted original contraction norm not declared')

    orders={n:set(map(tuple,snapshot['old_orders'][str(n)])) for n in (23,25,26)}
    geometric={};archived={}
    for n,order in orders.items():
        require(all(i!=j and 0<=i<n and 0<=j<n for i,j in order),'invalid source order')
        require(all((i,k) in order for i,j in order for jj,k in order if j==jj),'source order not transitive')
        geometric[n]=geometric_coefficients(order,n)
        archived[n]=coefficients(snapshot['old_coefficients'][str(n)])
        require(set(archived[n])<=order,'archived noncausal coefficient')
    require(len(orders[23])==161,'old order size changed')
    source_old={'pure_BD':geometric[23],'archived_pairs':archived[23]}
    for variant,old in source_old.items():
        require(coefficients(theory['old_coefficients'][variant])==old,'theory old coefficients differ')
        require(coefficients(intervals['old_coefficients'][variant])==old,'interval old coefficients differ')
    modifications=[]
    for pair in sorted(set(geometric[23])|set(archived[23])):
        pure=geometric[23].get(pair,Q(0));stored=archived[23].get(pair,Q(0))
        if pure!=stored:modifications.append([*pair,str(pure),str(stored)])
    require(modifications==theory['six_old_kernel_modifications_pure_then_archived'],'six coefficient modifications differ')
    require(len(modifications)==6,'six old modifications expected')
    weight21_difference={i:geometric[23].get((i,21),Q(0))-archived[23].get((i,21),Q(0)) for i in range(23)}
    require({i:c for i,c in weight21_difference.items() if c}=={22:Q(-100)},'weight21 separation identity changed')
    require((22,21) in orders[23],'weight21 strict predecessor relation missing')

    theory_entries=0
    for n in (25,26):
        require({p for p in orders[n] if p[0]<23 and p[1]<23}==orders[23],'old order restriction changed')
        require(not any(i>=23>j for i,j in orders[n]),'old set is not an initial ideal')
        births=list(range(23,n-1))
        c={str(i):str(geometric[n].get((i,23),Q(0))) for i in range(23)}
        d={str(i):str(geometric[n].get((i,n-1),Q(0))) for i in range(23)}
        require(sum(map(Q,c.values()))==18,'inner row sum changed')
        require(all((b,bb) not in orders[n] for b in births for bb in births),'inner births not incomparable')
        for variant,full in [('pure_BD',geometric[n]),('archived_pairs',archived[n])]:
            require({p:v for p,v in full.items() if p[0]<23 and p[1]<23}==source_old[variant],'old kernel restriction changed')
            require({p:v for p,v in full.items() if p[1]>=23}=={p:v for p,v in geometric[n].items() if p[1]>=23},'new block differs by old kernel')
            family=theory['families'][f'N{n}/{variant}']
            require(family['c']==c and family['d']==d,'new coefficient row mismatch')
            require(family['equation_labels']==['dQ_d'+v for v in VARIABLES],'equation ordering mismatch')
            require(len(family['equations'])==26 and family['jacobian_shape']==[26,26],'theory equation count mismatch')
            require(family['jacobian_labels']==list(VARIABLES),'Jacobian labels differ')
            matrix=family['jacobian']
            require(len(matrix)==26 and all(len(row)==26 for row in matrix),'theory Jacobian shape mismatch')
            require(all(matrix[i][j]==matrix[j][i] for i in range(26) for j in range(26)),'theory symbolic matrix not textually symmetric')
            require(all(matrix[i][j]=='0' for i in range(15,26) for j in range(15,26)),'theory weight-weight block not zero')
            require(family['original_full_variable_order']==['y'+str(i) for i in FREE_Y+tuple(births)]+['w'+str(i) for i in FREE_W+tuple(births)],'legacy variable order differs')
            require(family['original_full_row_order']==['density_w'+str(i) for i in FREE_W+tuple(births)]+['flow_y'+str(i) for i in FREE_Y+tuple(births)],'legacy residual order differs')
            require(family['old_free_weight_equations_unchanged'] and family['old_weight_weight_jacobian_zero'],'old weight variation changed')
            theory_entries+=26*26

    names={f'N{n}_{side}_{m}' for n in (25,26) for side in ('heavy','light') for m in range(20,28)}
    require(set(intervals['archive_domains'])==set(provenance['replayed_archived_certificates'])==names,'32 archive names disagree')
    require({k for k,v in snapshot['states'].items() if v['n'] in (25,26)}==names,'source archive case set differs')
    require(set(intervals['cases'])=={name+'__'+v for name in names for v in source_old},'64 interval case names differ')
    require(set(provenance['variant_cases'])=={name+'/'+v for name in names for v in source_old},'64 provenance case names differ')
    counts={'theory_equations':104,'theory_jacobian_entries':theory_entries,
            'gradient_components':0,'interval_jacobian_entries':0,'source_case_hash_comparisons':0,
            'new_component_inclusion_comparisons':0,'old_free_coordinate_subset_comparisons':0,
            'held_parameter_identity_comparisons':0,'independent_weight21_enclosures':0}
    image_records={};witness_records={};final_cases={};fixed_collars={};certificate_bounds={}
    held_y=sorted(set(range(23))-set(FREE_Y));held_w=sorted(set(range(23))-set(FREE_W))
    for side in ('heavy','light'):
        rows=boundary['preparations'][side]['old_held_coordinates']
        expected_coordinates={('y',i) for i in held_y}|{('w',i) for i in held_w}
        require({(r['field'],r['site']) for r in rows}==expected_coordinates,'held collar inventory differs')
        require(len(rows)==20,'held coordinate row count changed')
        nondegenerate=sum(interval(r['archive_bounds'])[0]!=interval(r['archive_bounds'])[1] for r in rows)
        require(nondegenerate==boundary['preparations'][side]['nondegenerate_parameter_intervals'],'held dimension differs')
        fixed_collars[side]={'cases':sorted(name for name in names if '_'+side+'_' in name),
            'old_held_coordinates':[{k:r[k] for k in ('field','site','archive_bounds','current_kind','historical_origin','physical_preparation_status')} for r in rows],
            'case_count':16,'nondegenerate_parameter_intervals':nondegenerate,
            'quantifier':'One fixed old collar parameter tuple p may be chosen throughout all16 N/m cases of this preparation; each case has its own certified free solution and its prescribed terminal W. This does not make their complete old solutions equal.'}
    for name in sorted(names):
        source=snapshot['states'][name]
        n=source['n'];side=name.split('_')[1];m=int(name.rsplit('_',1)[1]);births=list(range(23,n-1))
        domain=intervals['archive_domains'][name]
        cert=provenance['replayed_archived_certificates'][name]
        require(domain['source_state_sha256']==cert['source_state_sha256']==source['source_state_sha256'],'three-way source-state hash differs')
        counts['source_case_hash_comparisons']+=1
        require(domain['uniform_conditional_domain'] is True,'conditional domain not verified')
        require(all(interval(domain[k])[0]>0 for k in ('discriminant','sqrt_discriminant','terminal_minus_new_clock','conditional_new_weight')),'conditional interval positivity missing')
        require(Q(domain['new_predecessor_lower_gap'])>0 and Q(domain['old_order_lower_gap'])>0,'strict old/new order gap missing')
        require(domain['n']==n and domain['preparation']==side and domain['m']==m,'case labels disagree')
        require(cert['archive_case']==name and cert['uniform_parameter_preparation']==side,'certificate name differs')
        require(cert['archive_box_root_retention']=='PASS' and cert['archive_box_subset_of_original_full_box'] is True,'archived root retention unavailable')
        require(cert['proof_status']=='REPLAYED_UNIFORM_FULL_SYSTEM_EXISTENCE_AND_UNIQUENESS_IN_ORIGINAL_CONTRACTION_BOX','full certificate status differs')
        require(cert['snapshot_byte_identity'] is True,'full source box identity unavailable')
        require(cert['free_clock_sites']==list(FREE_Y)+births and cert['free_weight_sites']==list(FREE_W)+births,'full certificate variable mask mismatch')
        variables=[['y',i] for i in FREE_Y+tuple(births)]+[['w',i] for i in FREE_W+tuple(births)]
        require(cert['variable_order']==variables,'certificate variable order changed')
        require(cert['residual_order']==[['D',i] for i in FREE_W+tuple(births)]+[['G',i] for i in FREE_Y+tuple(births)],'certificate residual order changed')
        dim=26+2*len(births)
        radii=list(map(Q,cert['original_radii']));centre=list(map(Q,cert['stored_centre']))
        final_radii=list(map(Q,cert['final_archive_radii']))
        require(len(radii)==len(centre)==len(final_radii)==dim,'full original box size mismatch')
        require(all(Q(0)<f<=r for f,r in zip(final_radii,radii)),'tightening radii not nested')
        sparse_preconditioner=cert['rational_preconditioner']
        require(len(sparse_preconditioner)==dim,'preconditioner row count differs')
        for row in sparse_preconditioner:
            require(len({int(column) for column,value in row})==len(row),'duplicate sparse preconditioner column')
            require(all(0<=int(column)<dim for column,value in row),'invalid sparse preconditioner column')
            for column,value in row:
                Q(value)  # Stored sparsity may include an entry rounded exactly to zero.
        require(len(cert['row_contraction_upper'])==len(cert['row_image_upper'])==dim,'row certificate sizes differ')
        q=max(map(Q,cert['row_contraction_upper']));b=max(map(Q,cert['row_image_upper']))
        require(Q(0)<=q==Q(cert['contraction_upper'])<1,'contraction upper bound invalid')
        require(Q(0)<=b==Q(cert['image_upper'])<1,'image upper bound invalid')
        require(q<=Q(cert['original_printed_contraction_upper'])<1 and b<=Q(cert['original_printed_image_upper'])<1,'original printed bounds inconsistent')
        previous=radii
        for iteration,step in enumerate(cert['replayed_tightening_steps'],start=1):
            current=list(map(Q,step['radii']))
            require(step['iteration']==iteration and len(current)==dim,'historical tightening step differs')
            require(all(Q(0)<a<=z for a,z in zip(current,previous)),'historical tightening is not an intersection')
            previous=current
        require(previous==final_radii,'final historical radii differ')
        certificate_bounds[name]={
            'full_dimension':dim,'contraction_upper':str(q),'image_upper':str(b),
            'original_printed_contraction_upper':cert['original_printed_contraction_upper'],
            'original_printed_image_upper':cert['original_printed_image_upper'],
            'source_group':cert['source_group'],'record_source':cert['record_source'],
            'record_pointer':cert['record_pointer'],'centre_source':cert['centre_source'],
            'centre_pointer':cert['centre_pointer'],
            'historical_tightening_steps':len(cert['replayed_tightening_steps']),
            'weighted_contraction_strictly_less_than_one':True,
            'normalized_full_image_strictly_interior':True,
            'current_archive_root_retention':'PASS',
            'scope':'Original full X times entire held parameter product P; archived_pairs only.'}
        original_boxes={}
        for (field,site),c,radius,final_radius in zip(variables,centre,radii,final_radii):
            box=(c-radius,c+radius);original_boxes[field,site]=box
            require(contains(box,source[field][site]),'current free source box outside original')
            require(interval(source[field][site])==(c-final_radius,c+final_radius),'current free box differs from retained historical radii')
            if site<23:counts['old_free_coordinate_subset_comparisons']+=1
        for row in boundary['preparations'][side]['old_held_coordinates']:
            field,site=row['field'],row['site']
            require(interval(row['archive_bounds'])==interval(source[field][site]),'held collar parameter differs across cases')
            require(interval(domain['held_old_clock_boxes' if field=='y' else 'held_old_weight_boxes'][str(site)])==interval(source[field][site]),'interval audit held parameter mismatch')
            counts['held_parameter_identity_comparisons']+=1
        terminal=boundary['terminal_by_case'][name]
        require(terminal['site']==n-1 and terminal['old_preparation_reference']==side,'terminal label differs')
        require(interval(terminal['y'])==interval(source['y'][-1])==interval(domain['terminal_clock'])==(Q(2),Q(2)),'terminal clock differs')
        require(interval(terminal['w'])==interval(source['w'][-1])==interval(domain['terminal_weight'])==(Q(1,2**m),Q(1,2**m)),'terminal weight differs')
        components=[]
        for kind,field,key in [('clock','y','conditional_new_clock'),('weight','w','conditional_new_weight')]:
            stored=cert['original_inner_'+kind+'_boxes']
            require(set(stored)==set(map(str,births)),'inner box component inventory changed')
            for site in births:
                original=original_boxes[field,site]
                require(interval(stored[str(site)])==original,'original inner box not reconstructed from center/radius')
                image=domain[key]
                components.append({'field':kind,'site':str(site),'image':image,
                    'original_box':encoded_interval(original),'contained':contains(original,image)})
                counts['new_component_inclusion_comparisons']+=1
        included=all(c['contained'] for c in components)
        image_records[name]={'uniform_image_inclusion_certified':included,
            'status':'CERTIFIED_UNIFORM_IMAGE_INCLUSION' if included else 'NOT_CERTIFIED_BY_THIS_ENCLOSURE',
            'current_old_projection_subset_of_original_old_box':True,
            'components':components,'held_parameter_scope':'Entire unchanged held Cartesian product P',
            'failure_meaning':'A failed outer interval inclusion proves no nonuniqueness and no actual escape of the true image.'}
        direct_pure=old_weight_row21(geometric[23],source['y'])
        direct_archived=old_weight_row21(archived[23],source['y'])
        recorded_pure=intervals['cases'][name+'__pure_BD']['gradient_enclosures'][25]
        recorded_archived=intervals['cases'][name+'__archived_pairs']['gradient_enclosures'][25]
        require(contains(recorded_pure,direct_pure) and contains(recorded_archived,direct_archived),'recorded w21 interval does not enclose independent polynomial arithmetic')
        require(direct_pure[1]<0 and interval(recorded_pure)[1]<0,'pure w21 exclusion failed')
        counts['independent_weight21_enclosures']+=1
        witness_records[name]={'independent_pure_w21':encoded_interval(direct_pure),
            'independent_archived_w21':encoded_interval(direct_archived),
            'registered_pure_w21':recorded_pure,'registered_archived_w21':recorded_archived,
            'independent_intervals_contained_by_registered_outward_bounds':True,
            'strict_negative_pure_upper_bound':str(direct_pure[1])}
        for variant in source_old:
            result=intervals['cases'][name+'__'+variant]
            mapped=provenance['variant_cases'][name+'/'+variant]
            require(result['archive_state']==name and result['kernel']==variant,'interval case identity differs')
            require(mapped['archive_case']==name and mapped['old_kernel']==variant,'provenance case identity differs')
            grad=[interval(v) for v in result['gradient_enclosures']]
            matrix=result['reduced_jacobian_enclosures']
            require(len(grad)==26 and len(matrix)==26 and all(len(row)==26 for row in matrix),'full interval gradient/Jacobian missing')
            require(all(interval(matrix[i][j])==interval(matrix[j][i]) for i in range(26) for j in range(26)),'interval Hessian not symmetric')
            require(all(interval(matrix[i][j])==(Q(0),Q(0)) for i in range(15,26) for j in range(15,26)),'interval weight-weight block not zero')
            counts['gradient_components']+=26;counts['interval_jacobian_entries']+=26*26
            excluded=[VARIABLES[k] for k,(lo,hi) in enumerate(grad) if lo>0 or hi<0]
            require(excluded==[w['variable'] for w in result['exclusion_witnesses']],'exclusion witness inventory differs')
            for witness in result['exclusion_witnesses']:
                require(VARIABLES[witness['row']]==witness['variable'],'witness row differs')
                lo,hi=grad[witness['row']]
                require(interval(witness['interval'])==(lo,hi),'witness interval differs')
                require(Q(witness['absolute_separation_lower'])==(lo if lo>0 else -hi),'witness separation differs')
            pure=variant=='pure_BD'
            require(bool(excluded)==pure and mapped['prior_certificate_applicable']==(not pure),'residual/certificate classification changed')
            require(result['residual_status']==('EXCLUDED_BY_ZERO_FREE_COMPONENT' if pure else 'NOT_EXCLUDED'),'residual label disagrees with component arithmetic')
            summary_case=intervals['case_statuses'][name+'__'+variant]
            require(summary_case=={'archive_state':name,'kernel':variant,'residual_status':result['residual_status'],'zero_excluding_variables':excluded},'interval case summary disagrees')
            if pure:
                require(grad[25][1]<0 and 'w21' in excluded,'common pure witness absent')
                status='EXCLUDED_IN_CURRENT_OLD_ARCHIVE_BOX'
                existence='EXCLUDED';uniqueness='NOT_APPLICABLE_NO_ROOT';regularity='NOT_CLAIMED_FROM_ARCHIVED_KERNEL_CERTIFICATE'
            elif included:
                status='UNIFORM_REDUCED_EXISTENCE_UNIQUENESS_AND_REGULARITY_ON_CURRENT_OLD_BOX'
                existence='FOR_EVERY_HELD_PARAMETER_TUPLE_IN_P'
                uniqueness='EXACTLY_ONE_ON_ENTIRE_CURRENT_OLD_PROJECTION_FOR_EACH_P'
                regularity='NONSINGULAR_ON_ENTIRE_CURRENT_OLD_PROJECTION_TIMES_P'
            else:
                status='UNIFORM_REDUCED_EXISTENCE_WITH_COMPATIBLE_LIFT_UNIQUENESS_AND_REGULARITY'
                existence='FOR_EVERY_HELD_PARAMETER_TUPLE_IN_P'
                uniqueness='UNIQUE_ON_COMPATIBLE_LIFT_SUBSET; WHOLE_CURRENT_OLD_PROJECTION_NOT_PROVED_BY_THIS_ENCLOSURE'
                regularity='NONSINGULAR_ON_ADMISSIBLE_LIFTS_IN_ORIGINAL_FULL_BOX; IN_PARTICULAR_CERTIFIED_ROOTS'
            final_cases[name+'/'+variant]={
                'archive_case':name,'kernel':variant,'n':n,'preparation':side,'m':m,
                'final_status':status,'residual_status':result['residual_status'],
                'prior_certificate_applicable':not pure,
                'reduced_existence':existence,'reduced_uniqueness':uniqueness,'reduced_regularity':regularity,
                'whole_current_old_projection_image_inclusion':included,
                'proof_references':{
                    'theory':{'file':INPUT_PATHS[0],'family':f'N{n}/{variant}','sections':['families','certificate_transfer']},
                    'residuals':{'file':INPUT_PATHS[1],'case':name+'__'+variant},
                    'full_certificate':{'file':INPUT_PATHS[3],'case':name,'applicable_to_this_kernel':not pure},
                    'integration_image_inclusion':name,
                    'independent_pure_exclusion':name if pure else None},
                'physical_initial_value_preparation':'NOT_DERIVED'}
    passing=sorted(name for name,row in image_records.items() if row['uniform_image_inclusion_certified'])
    expected={f'N{n}_{side}_{m}' for n in (25,26) for side in ('heavy','light') for m in (26,27)}|{'N26_heavy_25'}
    require(set(passing)==expected and len(passing)==9,'nine whole-projection inclusions expected')
    require(len(final_cases)==64,'final 64-case inventory incomplete')
    require(counts['gradient_components']==1664 and counts['interval_jacobian_entries']==43264,'interval component count changed')
    require(counts['new_component_inclusion_comparisons']==96 and counts['old_free_coordinate_subset_comparisons']==832 and counts['held_parameter_identity_comparisons']==640,'inclusion comparison count changed')
    collar=set(held_y)
    missing=sorted([i,j] for i,j in orders[23] if j in collar and i not in collar)
    require(missing and boundary['held_collar_order_role']['missing_predecessor_pairs']==missing,'held clock collar order role differs')
    require(boundary['held_collar_order_role']['all_held_sites_form_initial_ideal'] is False,'held clock collar falsely initial')
    require(all(not(j in {0,1,2,3} and i not in {0,1,2,3}) for i,j in orders[23]),'early four sites not initial ideal')
    common=intervals['common_pure_BD_w21_witness']
    require(Q(common['global_strict_separation_lower'])==Q('0.66489095'),'reported common strict separation changed')
    require(all(contains(common['global']['outer_rational_grid'],w['independent_pure_w21']) for w in witness_records.values()),'common pure outer hull invalid')
    require(Q(common['global']['outer_rational_grid'][1])==-Q(common['global_strict_separation_lower']),'common negative bound inconsistent')
    max_q=max(Q(c['contraction_upper']) for c in provenance['replayed_archived_certificates'].values())
    max_b=max(Q(c['image_upper']) for c in provenance['replayed_archived_certificates'].values())
    require(max_q==Q(provenance_summary['maximum_contraction_upper']) and max_b==Q(provenance_summary['maximum_image_upper']),'global full-certificate bounds disagree')
    source_groups={group:sum(c['source_group']==group for c in certificate_bounds.values()) for group in sorted({c['source_group'] for c in certificate_bounds.values()})}
    require(source_groups==provenance_summary['source_groups'],'full certificate source group counts differ')
    require({name for name,c in certificate_bounds.items() if c['historical_tightening_steps']}==expected,'historically tightened case set differs')
    require(all(c['historical_tightening_steps'] in (0,5) for c in certificate_bounds.values()),'historical tightening count differs')
    summary={'archive_cases':32,'kernel_cases':64,'pure_BD_excluded':32,
        'archived_pairs_uniform_reduced_existence':32,
        'archived_pairs_compatible_lift_uniqueness_and_regularity':32,
        'whole_current_old_projection_unique_and_regular':9,
        'whole_current_old_projection_inclusion_not_certified':23,
        'passing_whole_projection_cases':passing,
        'common_pure_w21_outer_bound':common['global']['outer_rational_grid'],
        'common_pure_w21_decimal_outer_bound':common['global']['outer_decimal_grid'],
        'common_pure_w21_strict_separation':common['global_strict_separation_lower'],
        'maximum_full_contraction_upper':str(max_q),'maximum_full_image_upper':str(max_b),
        'full_certificate_source_groups':source_groups,'historical_five_step_tightening_cases':9,
        'common_old_collar_case_counts':{side:16 for side in fixed_collars},
        'nondegenerate_held_parameters':{side:c['nondegenerate_parameter_intervals'] for side,c in fixed_collars.items()},
        'held_clock_collar_is_initial_ideal':False,
        'new_root_search':'NOT_RUN','new_interval_subdivision':'NOT_RUN','new_parameter_choice':'NONE'}
    return {
        'schema':'native_reduced_gluing_integration_v0_1','execution_status':'PASS',
        'source_publication_commit':PUBLICATION_COMMIT,'source_snapshot_sha256':SOURCE_SHA,
        'input_files':pins,'variables':list(VARIABLES),'counts':counts,'summary':summary,
        'coefficient_crosschecks':{'old_coefficients_match_source_theory_intervals':True,
            'old_nonzero_counts':{v:len(c) for v,c in source_old.items()},
            'six_old_modifications_pure_then_archived':modifications,
            'cross_kernel_identity':'F_pure_w21-F_archived_w21=-100*(y21-y22)^2',
            'new_coefficients_equal_in_both_kernel_variants':True},
        'independent_weight21_witnesses':witness_records,
        'full_certificate_bounds':certificate_bounds,
        'inner_image_comparisons':image_records,
        'fixed_old_collars':fixed_collars,
        'held_clock_collar':{'sites':held_y,'early_initial_ideal':[0,1,2,3],
            'late_held_clock_sites':[7,8,9,10],'is_initial_ideal':False,
            'missing_predecessor_pairs':missing,
            'scope':'A stationary future-boundary collar, not a derived causal initial-value preparation.'},
        'all_64_cases':final_cases,
        'proof_contract':{
            'dependencies':'The three scientific audits are reproduced separately. This integration imports no audit code and performs only source reconstruction, exact independent polynomial intervals, output cross-checks and finite inclusions.',
            'full_proof_norm':'D_rho=diag(original positive variable radii); ||D_rho^(-1)*(I-R_prec*J_source_full)*D_rho||_infinity<1 on original X times P.',
            'compatible_lift':'U_red(p)={z in current old projection: branch admissible and reconstructed inner variables lie in original X_new}.',
            'whole_projection_corollary':'Current old box subset original X_old, uniform inner image subset original X_new, and original full uniqueness imply reduced uniqueness on the entire current old box. Historical root retention supplies existence there.',
            'regularity_corollary':'Weighted full contraction bound implies full Jacobian invertibility. Invertible legacy row/variable transforms and actual invertible inner block imply nonsingularity of the reduced Schur complement at every compatible lift. All current old points are compatible in the nine inclusion cases.',
            'failed_inclusion_scope':'Failure of an outer-enclosure inclusion is NOT evidence of nonuniqueness or of actual image escape.',
            'kernel_scope':'Full certificates apply only to archived_pairs; pure_BD is separately excluded on these original old archive boxes by an independently enclosed free weight21 equation.',
            'common_collar_scope':'The same held old parameter tuple within one preparation family may serve all16 cases, but the corresponding complete old free solutions differ; a common held collar is not a common complete old state or a physical initial-value theorem.'},
        'P3':'HOLD','pilot_radii':'8 NOT_RUN','P3_checkpoints':'60 NOT_RUN',
        'physical_boundary_impulse':'NOT_DERIVED','physical_material_transfer':'NOT_DERIVED',
        'physical_common_initial_preparation':'NOT_DERIVED',
    }


def encode(value):
    return (json.dumps(value,sort_keys=True,ensure_ascii=False,indent=2)+'\n').encode()


def main():
    if not __debug__:
        raise SystemExit('Assertions must be enabled; do not use Python -O/-OO.')
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--study-root',type=Path,default=HERE)
    mode=parser.add_mutually_exclusive_group()
    mode.add_argument('--write',action='store_true')
    mode.add_argument('--check',action='store_true')
    args=parser.parse_args()
    result=build(args.study_root)
    output=HERE/'Integrationsregister.json'
    expected=encode(result)
    if args.write:output.write_bytes(expected)
    else:require(output.read_bytes()==expected,'integration register does not reproduce byte-for-byte')
    print(json.dumps({'execution_status':'PASS','kernel_cases':64,'pure_BD_excluded':32,
        'uniform_archived_reduced_existence':32,'whole_old_projection_unique_and_regular':9,
        'remaining_whole_projection_inclusion_not_certified':23,
        'input_files_pinned':len(result['input_files']),'sha256':sha256(expected).hexdigest()},sort_keys=True))


if __name__=='__main__':
    main()
