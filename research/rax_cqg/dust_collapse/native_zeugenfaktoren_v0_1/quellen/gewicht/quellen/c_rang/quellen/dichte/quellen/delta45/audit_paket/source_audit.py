#!/usr/bin/env python3
"""Read-only source audit. Does not construct H, A or R or evaluate new polynomials."""
from __future__ import annotations
import argparse
from fractions import Fraction
import gzip
import hashlib
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
PINS = {
    'quellen/vorstudie/quellen/vorstudie/Gemischte_Karte_Register.json': '56a6e9828a0e5b208a0e50a25f383bc63f0200091f36675586e9c05410880881',
    'quellen/vorstudie/Eingabenregister.json': '7b3c5df7f596e95a16cc545642a8396a288c7615b3fd8a3579705fcb0d29b5a5',
    'quellen/vorstudie/Abhaengigkeitsregister.json': '6cb60bd92b85f24e5f489f3f6665b2010592bf21f762155bd43b2dc9db6a8938',
    'Faktorisierungsregister.json': 'de1c6d06d315f4da40a1c7ac035cd530096261c31ed0a604d2fb6257356e491a',
    'audit_unabhaengig/Produktregister.json': 'a277ed0391c74af1008c361623bf9fa5cc7238847b7fa9e2a2b1576ed5d9b5be',
    'Faktor_Intervallregister.json': 'c6f298a7201ebc7fb5114b319e25096a1394edf09b7b39d7248547c6cc6245f6',
    'audit_theorie/Theorieregister.json': '70442b8ef05e26c289b97673ccfd3c86dc91bd2e7ea051d4e8b452199c433866',
}
MANIFEST = 'd1537338399b4e288ce75379c1471ec39eec3940020530d5e85e06ccbb5d047e'
CONTRACT = '8cfa440aa877caf1815cb5dfdf6264431af2f73d63aab59964d55818762c353d'
CASE_ORDER = [f'N{n}_{side}_{m}' for n in (25,26) for side in ('heavy','light') for m in range(20,28)]

def require(ok, message):
    if not ok:
        raise RuntimeError(message)

def sha(data):
    return hashlib.sha256(data).hexdigest()

def canonical(value):
    return json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(',',':')).encode()

def rendered(value):
    return (json.dumps(value, sort_keys=True, ensure_ascii=False, indent=2)+'\n').encode()

def read_json(path):
    return json.loads(path.read_bytes())

def snapshot(root):
    result = {}
    for path in sorted(root.rglob('*')):
        require(not path.is_symlink(), f'Symlink not allowed: {path}')
        if path.is_file():
            st = path.stat()
            result[path.relative_to(root).as_posix()] = [sha(path.read_bytes()), st.st_size, st.st_mtime_ns]
    return result

def manifest_check(path):
    root = path.parent
    rows = {}
    for line in path.read_text().splitlines():
        digest, rel = line.split('  ',1)
        require(len(digest)==64 and all(c in '0123456789abcdef' for c in digest), 'Invalid manifest digest')
        require(rel not in rows and not Path(rel).is_absolute() and '..' not in Path(rel).parts, 'Invalid/duplicate manifest path')
        p = root/rel
        require(p.is_file() and sha(p.read_bytes())==digest, f'Manifest mismatch: {p}')
        rows[rel] = digest
    actual = {p.relative_to(root).as_posix() for p in root.rglob('*') if p.is_file()}
    require(actual == set(rows)|{'SHA256SUMS'}, f'Manifest membership mismatch: {root}')
    return {'entries':len(rows), 'files_including_manifest':len(actual), 'sha256':sha(path.read_bytes())}

def pair_check(pair, label):
    require(isinstance(pair,list) and len(pair)==2 and all(isinstance(x,str) for x in pair), f'Interval schema: {label}')
    a,b=map(Fraction,pair)
    require(a<=b and [str(a),str(b)]==pair, f'Noncanonical interval: {label}')
    return a,b

def run(source):
    before=snapshot(source)
    require(len(before)==310, 'Expected exactly 310 inherited files')
    require(before['SHA256SUMS'][0]==MANIFEST, 'Source manifest pin')
    require(before['Anschlussvertrag.md'][0]==CONTRACT, 'Source contract pin')
    manifests={p.relative_to(source).as_posix():manifest_check(p) for p in sorted(source.rglob('SHA256SUMS'))}
    for rel,digest in PINS.items():
        require(before[rel][0]==digest, f'Contract source pin: {rel}')
        require(f'`{rel}` | `{digest}`' in (source/'Anschlussvertrag.md').read_text(), f'Pin missing from contract: {rel}')
    inventory_checks=[]
    for folder in (source,source/'quellen/vorstudie'):
        inv=read_json(folder/'Quellen.json')
        src=folder/'quellen/vorstudie'
        require(inv.get('source_directory','quellen/vorstudie')=='quellen/vorstudie','Unexpected inventory source directory')
        actual={p.relative_to(src).as_posix():sha(p.read_bytes()) for p in src.rglob('*') if p.is_file()}
        require(actual==inv['files'], f'Source inventory mismatch: {folder}')
        require(len(actual)==inv['source_files'], 'Inventory count mismatch')
        inventory_checks.append({'path':(folder/'Quellen.json').relative_to(source).as_posix(),'files':len(actual),'sha256':sha((folder/'Quellen.json').read_bytes())})
    inputs=read_json(source/'quellen/vorstudie/Eingabenregister.json')
    mixed=read_json(source/'quellen/vorstudie/quellen/vorstudie/Gemischte_Karte_Register.json')
    factors=read_json(source/'Faktor_Intervallregister.json')
    source_files={}
    data={}
    for role,pin in inputs['source_pins'].items():
        path=source/'quellen/vorstudie'/pin['relative_to_study']
        raw=path.read_bytes()
        require(sha(raw)==pin['sha256'] and len(raw)==pin['bytes'], f'Input source pin: {role}')
        source_files[role]={'path':path.relative_to(source).as_posix(),'sha256':sha(raw),'bytes':len(raw)}
        if role!='contract':
            data[role]=json.loads(gzip.decompress(raw) if path.suffix=='.gz' else raw)
    require(inputs['case_order']==factors['case_order']==CASE_ORDER,'Case order')
    require(set(inputs['cases'])==set(factors['cases'])==set(CASE_ORDER),'Case membership')
    require(set(data['covector_register']['cases'])==set(data['response_register']['cases'])==set(CASE_ORDER),'Source case membership')
    family_rows={}
    for name,indices in [('N25',(12,13)),('N26',(13,14))]:
        family=mixed['families'][name]
        g=family['polynomials']['G']; f=family['polynomials']['F']
        require(g['shape']==[2*family['N']-18,1],'G shape')
        require(g['row_labels']==family['row_labels'],'G row labels')
        row_records=[]
        support=set()
        for index,label in zip(indices,('flow_y4','flow_y5')):
            require(g['row_labels'][index]==label==f['row_labels'][index],'Fixed row index/label')
            require(len(g['entries'][index])==1 and g['entries'][index]==f['entries'][index],'Original F-to-G row identity')
            row=g['entries'][index][0]
            for term in row:
                require(str(Fraction(term['coefficient']))==term['coefficient'],'Canonical source coefficient')
                names=[v for v,e in term['powers']]
                require(names==sorted(names) and len(names)==len(set(names)),'Source sparse variable order')
                require(all(isinstance(e,int) and e>0 for v,e in term['powers']),'Source exponent schema')
                support.update(names)
            row_records.append({'index':index,'label':label,'terms':len(row),'canonical_source_polynomial_sha256':sha(canonical(row))})
        require(not any(v.startswith('pbar') for v in support),'pbar in selected source rows')
        allowed=set(inputs['family_variable_maps'][name]['active_variable_to_source_slot'])
        require(support<=allowed,'Unmapped source-row variable')
        family_rows[name]={'rows':row_records,'selected_rows_free_of_pbar':True,'source_support':sorted(support),'active_variable_count':len(allowed)}
    counts={'complete_final_state_hash_chains':0,'complete_source_case_hashes':0,'state_interval_pairs':0,'active_variable_interval_pairs':0,'held_parameter_pairs':0,'zero_weight_pairs':0,'archived_image_steps_read_only':0,'existing_factor_records_read_only':0}
    cases={}
    held=[0,1,2,3,7,8,9,10]
    zero=[15,17,20,22]
    for name in CASE_ORDER:
        item=inputs['cases'][name]; fc=factors['cases'][name]
        original=data['original_states']['states'][name]
        cov=data['covector_register']['cases'][name]
        response=data['response_register']['cases'][name]
        cert=data['original_certificates']['replayed_archived_certificates'][name]
        variant=data['original_certificates']['variant_cases'][name+'/archived_pairs']
        order,side,m=name.split('_'); n=int(order[1:]); power=int(m); terminal=n-1
        family=mixed['families'][order]
        state=item['final_state']
        require(state==cov['final_state'],'Full final_state source equality')
        final_hash=sha(canonical(state))
        require(final_hash==item['final_state_sha256']==item['source_final_state_sha256']==cov['final_state_sha256']==response['source_final_state_sha256']==fc['source_final_state_sha256'],'Full final_state hash chain')
        counts['complete_final_state_hash_chains']+=1
        source_case_hash=sha(canonical(cov))
        require(source_case_hash==item['full_source_case_sha256']==response['source_case_sha256'],'Complete historical case hash')
        counts['complete_source_case_hashes']+=1
        require(item['n']==cov['n']==response['n']==original['n']==n and item['side']==cov['side']==state['side']==response['family']==side,'Case labels')
        require(item['power']==cov['power']==response['power']==power,'Case powers')
        require(set(state)=={'coeff','order','side','w','y'} and len(state['w'])==len(state['y'])==n,'Complete state schema')
        mapping={}
        for field in ('y','w'):
            for i,interval in enumerate(state[field]):
                lo,hi=pair_check(interval,f'{name}/{field}{i}')
                olo,ohi=pair_check(original[field][i],f'{name}/original/{field}{i}')
                require(olo<=lo<=hi<=ohi,'Final state outside original box')
                counts['state_interval_pairs']+=1
                if i!=terminal and not(field=='w' and i in zero):
                    mapping[f'{field}{i}']=[field,i]
        mapping.update(tau=['y',terminal],W=['w',terminal])
        require(mapping==item['variable_to_state_slot']==inputs['family_variable_maps'][order]['active_variable_to_source_slot'],'Slot map')
        require(len(set(tuple(s) for s in mapping.values()))==len(mapping),'Alias collision')
        require(set(mapping)==set(family['variables']['unknowns']+family['variables']['e']+family['variables']['c']),'Complete active variable set')
        intervals={var:state[field][index] for var,(field,index) in mapping.items()}
        require(intervals==item['variable_intervals'],'All variable intervals preserve source bytes')
        require(sha(canonical(intervals))==item['variable_intervals_sha256']==fc['variable_intervals_sha256'],'Variable interval hash chain')
        counts['active_variable_interval_pairs']+=len(intervals)
        require(not any(var.startswith('pbar') for var in intervals),'Synthetic pbar interval')
        for var,pair in item['original_held_parameter_intervals'].items():
            field,index=mapping[var]
            require(pair==state[field][index]==original[field][index],'Held parameter interval changed')
            counts['held_parameter_pairs']+=1
        require(len(item['original_held_parameter_intervals'])==18,'Held parameter count')
        for i in zero:
            require(state['w'][i]==item['fixed_zero_weight_intervals'][f'w{i}']==['0','0'],'Fixed zero weight')
            counts['zero_weight_pairs']+=1
        require(state['y'][terminal]==['2','2'] and state['w'][terminal]==[str(Fraction(1,2**power))]*2,'Terminal slots')
        require(cov['free_clock_sites']==family['free_clock_sites']==cert['free_clock_sites']==response['free_clock_sites'],'Free clock slots')
        require(cov['free_weight_sites']==family['free_weight_sites']==cert['free_weight_sites']==response['free_weight_sites'],'Free weight slots')
        require(cov['held_clock_sites']==held and cov['fixed_zero_stratum_sites']==family['fixed_zero_weight_sites']==zero,'Held/zero masks')
        require(cov['initial_uniform_full_certificate']=='PASS' and cert['archive_box_root_retention']=='PASS' and cert['snapshot_byte_identity'] is True,'Inherited existence evidence')
        require(variant['prior_certificate_applicable'] is True and variant['status']=='CERTIFIED_UNIFORM_REDUCED_EXISTENCE_BY_PROJECTION','Archived-pairs applicability')
        require(original['source_state_sha256']==cert['source_state_sha256']==item['original_source_state_sha256'],'Original raw state hash')
        require(cov['stored_centre']==cert['stored_centre'] and cov['original_radii']==cert['original_radii'] and cov['rational_preconditioner']==cert['rational_preconditioner'],'Original certificate inputs')
        require(cov['original_contraction_upper']==cert['contraction_upper'] and cov['original_image_upper']==cert['image_upper'],'Original certificate scalar records')
        previous=cov['original_radii']
        require(len(cov['tightening_steps'])==5,'Five historical steps')
        for i,step in enumerate(cov['tightening_steps'],1):
            require(step['iteration']==i and step['input_radii']==previous and step['root_retention']=='PASS_UNIFORM_OVER_HELD_PARAMETER_BOX','Historical root-retention chain')
            require(len(previous)==len(step['output_radii']) and all(0<Fraction(v)<=Fraction(u) for u,v in zip(previous,step['output_radii'])),'Historical subset chain')
            previous=step['output_radii']; counts['archived_image_steps_read_only']+=1
        require(previous==cov['final_radii'],'Last historical radii')
        free=[('y',i) for i in cov['free_clock_sites']]+[('w',i) for i in cov['free_weight_sites']]
        require(len(free)==len(cov['stored_centre'])==len(cov['final_radii']),'Free coordinate dimensions')
        for (field,i),centre,radius in zip(free,cov['stored_centre'],cov['final_radii']):
            require(state[field][i]==[str(Fraction(centre)-Fraction(radius)),str(Fraction(centre)+Fraction(radius))],'Historical endpoint/radius identity')
        require([r['id'] for r in fc['factor_intervals']]==['f1','f2','f3','f4','f5','f6'],'Existing factor order')
        zero_ids=[]
        for record in fc['factor_intervals']:
            lo,hi=pair_check(record['factor_interval'],f'{name}/factor/{record["id"]}')
            if lo<=0<=hi: zero_ids.append(record['id'])
            counts['existing_factor_records_read_only']+=1
        require(zero_ids==['f4'],'Existing sole null-containing factor')
        cases[name]={'source_final_state_sha256':final_hash,'source_case_sha256':source_case_hash,'variable_intervals_sha256':item['variable_intervals_sha256'],'slots':len(mapping),'terminal_slot':terminal,'delta_slots':[mapping['y4'],mapping['y5']],'source_delta_interval':fc['factor_intervals'][3]['factor_interval'],'inherited_existence_status':cov['initial_uniform_full_certificate'],'source_box_and_masks':'PASS_UNCHANGED'}
    remote=read_json(HERE/'GITHUB_QUELLEN_LESENACHWEIS.json')
    remote_docs=[]
    for record in remote['source_file_blobs']:
        raw=(source/record['path']).read_bytes()
        actual=hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()
        require(actual==record['git_blob_sha'],'Remote documentation blob mismatch')
        remote_docs.append({'path':record['path'],'git_blob_sha':actual,'status':'PASS_BYTE_IDENTICAL_TO_FETCHED_GIT_BLOB'})
    require(snapshot(source)==before,'Source files/mtimes changed during audit')
    return {'schema':'delta45_source_audit_v0_1','execution_status':'PASS','source_files':len(before),'source_manifest_sha256':MANIFEST,'contract_sha256':CONTRACT,'seven_pinned_source_hashes':PINS,'all_source_manifests':manifests,'inventory_checks':inventory_checks,'input_source_files':source_files,'family_row_identity_checks':family_rows,'case_order':CASE_ORDER,'cases':cases,'counts':counts,'remote_documentation_blob_checks':remote_docs,'remote_coverage_limit':'Only the three named directly retrieved Git blobs; no full remote source-tree equality claim by this audit.','source_mutations':0,'new_symbolic_constructions':0,'new_polynomial_interval_evaluations':0,'new_roots':0,'new_contractions':0,'new_minor_selections':0,'claim_scope':'Byte, hash, schema, original-slot and inherited-record consistency only. No new stationary solve or rederivation of inherited existence certificates.','P3':'HOLD','pilot_radii':'8 NOT_RUN','P3_checkpoints':'60 NOT_RUN'}

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--source',type=Path,default=HERE.parent/'quellen/faktorzeugen')
    modes=parser.add_mutually_exclusive_group()
    modes.add_argument('--write',action='store_true')
    modes.add_argument('--check',action='store_true')
    args=parser.parse_args()
    target=HERE/'QUELLEN_AUDIT.json'
    result=run(args.source.resolve()); raw=rendered(result)
    if args.write:
        require(not target.exists(),'Refusing to overwrite existing source audit')
        target.write_bytes(raw)
    else:
        require(target.read_bytes()==raw,'Stored source audit differs')
    print(json.dumps({'execution_status':'PASS','source_files':result['source_files'],'case_count':len(result['cases']),'new_symbolic_constructions':0,'new_polynomial_interval_evaluations':0,'source_audit_sha256':sha(raw),'mode':'WRITE_SOURCE_AUDIT' if args.write else 'READ_ONLY_CHECK'},sort_keys=True))

if __name__=='__main__':
    try:
        main()
    except Exception as exc:
        print(json.dumps({'execution_status':'NOT_CERTIFIED','error':str(exc)},sort_keys=True),file=sys.stderr)
        raise SystemExit(1)
