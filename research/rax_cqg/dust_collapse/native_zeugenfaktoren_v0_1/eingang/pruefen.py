#!/usr/bin/env python3
"""Pin the existing sources, their observed final replays and the two original witnesses.

Only stored evidence is read. No factor, determinant, polynomial interval,
stationary solution or inherited scientific program is recomputed here.
"""
from collections import Counter
from fractions import Fraction
from pathlib import Path
import argparse
import hashlib
import json
import re

HERE = Path(__file__).resolve().parent
WEIGHT = HERE.parent / 'quellen/gewicht'
DELIVERY = WEIGHT.parent / 'Validierung.json'
RANK = WEIGHT / 'quellen/c_rang'
DENSITY = RANK / 'quellen/dichte'
INPUT = DENSITY / 'quellen/delta45/quellen/faktorzeugen/quellen/vorstudie'
MIXED = INPUT / 'quellen/vorstudie'
BLOCK = MIXED / 'quellen/vorstudie'
MANIFEST = '85dd07925ff3554d765a61654214be42e8ba2559e6a23cc923923e91e9d408f1'
CONTRACT = '62e5db9c1f88f96ff1ed0f9f657f5405b951947a8c7f455b8963f1c9d71ab21b'
EVIDENCE = '6c3a131f870886891ea59300139dd4f65ae867327a67fef601eddb9370904f99'
STDOUT = '0227c9b39f61257b87751e5260648eadf59565f0ac52f977c07a3d4597200ef2'
REFS = {'N25': ('9433f4764ea2c8ae4957a116a5d6fb5764f494f3f3f1b88093f9dac5d8df2229', [14,15,16,18,12,17]),
        'N26': ('b2fd9bd52a723e4b40b65dffd4bdcd6d8a23dd5ee2b8dc7ca0bf88c941980280', [15,16,17,19,13,18])}
CASES = [f'{fam}_{side}_{m}' for fam in REFS for side in ('heavy','light') for m in range(20,28)]


def require(ok, label):
    if not ok:
        raise ValueError('NOT_CERTIFIED / ' + label)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def identity(obj):
    return digest(json.dumps(obj, sort_keys=True, ensure_ascii=False, separators=(',', ':')).encode())


def pretty(obj):
    return (json.dumps(obj, sort_keys=True, ensure_ascii=False, indent=2) + '\n').encode()


def read(path):
    return json.loads(path.read_bytes())


def rational(s):
    require(type(s) is str and str(Fraction(s)) == s, 'canonical stored rational')
    q = Fraction(s)
    return f'{q.numerator}/{q.denominator}'


def pair(v):
    require(isinstance(v, list) and len(v) == 2 and Fraction(v[0]) <= Fraction(v[1]), 'ordered interval')
    return [rational(s) for s in v]


def snapshot():
    result = {}
    for p in [WEIGHT, *sorted(WEIGHT.rglob('*')), DELIVERY]:
        require(not p.is_symlink(), 'source symlink')
        if p.is_file():
            st = p.stat()
            result[p.relative_to(WEIGHT.parent).as_posix()] = (
                digest(p.read_bytes()), st.st_size, st.st_mode, st.st_mtime_ns)
    return result


def audit_evidence(files):
    require(len(files) == 573 and files['Validierung.json'][0] == EVIDENCE, 'actual final evidence')
    book = {k.removeprefix('gewicht/'): val for k,val in files.items() if k.startswith('gewicht/')}
    require(len(book) == 572 and book['SHA256SUMS'][0] == MANIFEST
            and book['Anschlussvertrag.md'][0] == CONTRACT, 'fixed source and contract')
    rows = {}
    for line in (WEIGHT/'SHA256SUMS').read_text(encoding='utf-8').splitlines():
        h, name = line.split('  ',1)
        require(name not in rows and name != 'SHA256SUMS' and book[name][0] == h, 'manifest member ' + name)
        rows[name] = h
    require(len(rows) == 571 and set(rows) | {'SHA256SUMS'} == set(book), 'complete manifest membership')
    named = re.findall(r'^\| `([^`]+)` \| `([a-f0-9]{64})` \|$',
                       (WEIGHT/'Anschlussvertrag.md').read_text(encoding='utf-8'), re.M)
    require(len(named) == len(dict(named)) == 14 and all(rows[p] == h for p,h in named), '14 original pins')
    delivered = read(DELIVERY)
    require(delivered['execution_status'] == 'PASS' and delivered['is_actual_final_execution_evidence'] is True
            and delivered['record_role'] == 'ACTUAL_OBSERVED_FINAL_EXECUTION_EVIDENCE'
            and delivered['package_files'] == 572 and delivered['source_files_preserved'] == 498
            and delivered['final_manifest_sha256'] == MANIFEST and delivered['next_contract']['sha256'] == CONTRACT
            and delivered['final_replay_stdout_sha256'] == STDOUT, 'actual replay role and source')
    require(delivered['final_observer_source'].encode() == (WEIGHT/'abschluss_beobachten.py').read_bytes()
            and delivered['final_observer_sha256'] == rows['abschluss_beobachten.py'], 'replay observer')
    require(len(delivered['phase_seals']) == 4 and len(delivered['observed_first_processes']) == 6, 'prior counts')
    for name, seal in delivered['phase_seals'].items():
        require(read(WEIGHT/name) == seal and seal['file_count'] == len(seal['files'])
                and all(rows[n] == h for n,h in seal['files'].items()), 'stored seal ' + name)
    for name, p in delivered['observed_first_processes'].items():
        require(p == read(WEIGHT/name) and p['execution_status'] == 'PASS' and p['exit_code'] == 0
                and not p['timed_out'] and not p['stderr'] and digest(p['stdout'].encode()) == p['stdout_sha256'],
                'stored first process ' + name)
    observed = delivered['actual_final_replays']
    require(set(observed) == {'Original','ZIP'} and observed['Original']['stdout'] == observed['ZIP']['stdout'],
            'two observed outputs')
    records = {}
    for name, replay in observed.items():
        h = digest(pretty(replay))
        require(h == delivered['raw_final_replay_record_sha256'][name] and replay['execution_status'] == 'PASS'
                and replay['exit_code'] == 0 and not replay['timed_out'] and replay['stderr'] == ''
                and replay['observer_sha256'] == delivered['final_observer_sha256']
                and replay['command'][1:] == ['-B','alles_pruefen.py']
                and replay['stdout_sha256'] == digest(replay['stdout'].encode()) == STDOUT
                and replay['stderr_sha256'] == digest(b''), 'final execution ' + name)
        s = replay['snapshot_after']
        require(s == replay['snapshot_before'] and set(s) == set(book)
                and replay['package_membership_bytes_mtimes_modes_unchanged'] is True
                and all((row['sha256'], row['bytes']) == book[n][:2] for n,row in s.items()), 'replay members ' + name)
        report = replay['replay_summary']
        require(report == json.loads(replay['stdout']) and report['execution_status'] == 'PASS'
                and report['stages_passed'] == len(report['stages']) == len({r['stage'] for r in report['stages']}) == 12
                and report['files_unchanged'] == 572 and report['manifest_sha256'] == MANIFEST
                and report['copied_source_files_preserved'] == 498
                and all(r['exit_code'] == 0 and not r['stderr'] and digest(r['stdout'].encode()) == r['stdout_sha256']
                        for r in report['stages']), 'recorded stages ' + name)
        records[name] = {'sha256':h, 'exit_code':0, 'stages_passed':12, 'members':572,
                         'elapsed_seconds_recorded':str(replay['elapsed_seconds']), 'stdout_sha256':STDOUT}
    return delivered, {'weight_manifest_sha256':MANIFEST, 'contract_sha256':CONTRACT, 'pins':dict(named),
                       'delivery_sha256':EVIDENCE, 'actual_prior_replays':records, 'weight_members_verified':572,
                       'prior_phase_seals_verified':4, 'prior_first_processes_verified':6,
                       'recorded_delivery_files':delivered['deliverable_files']}


def matched_sources(root):
    a,b = [read(root/f) for f in ('Symbolregister.json','audit_unabhaengig/Symbolregister.json')]
    c,d = [read(root/f) for f in ('Intervallregister.json','audit_unabhaengig/Intervallregister.json')]
    sc = read(root/'Symbolvergleich.json')
    ic = read(root/'Integrationsregister.json')
    require(all(f['execution_status']=='PASS' for f in (a,b,c,d,sc,ic))
            and sc['differences'] == ic['differences'] == 0, 'stored comparison')
    require(a['families'] == b['families'] and set(a['families']) == set(REFS)
            and c['cases'] == d['cases'], 'complete family and interval payload equality')
    require(all(obj['case_order'] == CASES and set(obj['cases']) == set(CASES) for obj in (c,d,ic)),
            'case membership and order')
    return a['families'],c['cases'],ic['cases']


def extract():
    before = snapshot()
    delivery, evidence = audit_evidence(before)
    ws, wi, wr = matched_sources(WEIGHT)
    rs, ri, rr = matched_sources(RANK)
    require(delivery['stationary_conclusions'] == wr, 'observed final case conclusions')
    src = read(INPUT/'Eingabenregister.json')
    prior = read(WEIGHT/'audit_quellen/Quellenaudit.json')
    density = read(DENSITY/'Integrationsregister.json')
    require(all(d['execution_status']=='PASS' and d['case_order']==CASES and set(d['cases'])==set(CASES)
                for d in (src, prior, density)), 'original inputs, source audit and density')
    originals = {}
    for role,pin in src['source_pins'].items():
        path = INPUT/pin['relative_to_study']
        require(path.is_relative_to(WEIGHT) and '..' not in path.parts and digest(path.read_bytes()) == pin['sha256']
                and path.stat().st_size == pin['bytes'], 'original certificate pin ' + role)
        if role in ('covector_register','response_register','original_certificates'):
            originals[role] = read(path)
    mixed = read(MIXED/'Integrationsregister.json')
    theory = read(MIXED/'audit_theorie/Theorieregister.json')
    block = read(BLOCK/'Integrationsregister.json')
    norm = read(BLOCK/'Blocknormregister.json')
    require(all(d['execution_status']=='PASS' for d in (mixed,theory,block,norm))
            and mixed['identities']['determinant']=='det(G_u)=det(J)*det(B)'
            and mixed['locally_regular_mixed_charts']==32, 'M regularity records')
    for path,h in mixed['input_sha256'].items():
        require(digest((MIXED/path).read_bytes()) == h, 'original M input pin ' + path)
    families = {}
    split = Counter()
    for family,(ref,rows) in REFS.items():
        n = int(family[1:])
        f = rs[family]
        w = f['witness']
        names = f['variable_order']
        slots = src['family_variable_maps'][family]['active_variable_to_source_slot']
        require(names == sorted(slots) == ws[family]['variable_order'] == prior['families'][family]['variable_order']
                and len(names) == 2*n-4 and f['N'] == n and f['shape'] == [2*n-18,6], 'full variable and matrix order')
        require(w['polynomial_ref'] == ref and w['nonzero'] is True and w['row_indices'] == rows
                and w['row_labels'] == [f['row_labels'][r] for r in rows]
                == ['flow_y6','flow_y11','flow_y12','flow_y14','flow_y4','flow_y13']
                and w['column_indices'] == list(range(6)) and w['column_labels'] == f['column_labels']
                == ['w7','w8','w9','w10','tau','W']
                and w['matrix_refs'] == [f['restricted_C_refs'][r] for r in rows], 'fixed witness source')
        old_terms = f['polynomial_table'][ref]
        require(identity(old_terms) == ref and len(old_terms) == 48, 'unmodified 48-term witness')
        terms = []
        for t in old_terms:
            x = t['exponents']
            require(len(x)==len(names) and all(type(i) is int and i>=0 for i in x)
                    and Fraction(t['coefficient']) != 0, 'witness term')
            terms.append([x, rational(t['coefficient'])])
        require(len({tuple(t[0]) for t in terms}) == 48, 'unique witness monomials')
        require(all(ws[family]['identities'].values()) and not ws[family]['polynomials']['E']
                and ws[family]['polynomials']['B'], 'stored weight identity')
        cases = []
        for cid in (s for s in CASES if s.startswith(family + '_')):
            _,side,m = cid.split('_')
            old = src['cases'][cid]
            a = prior['cases'][cid]
            y = density['cases'][cid]
            z,r = wr[cid],rr[cid]
            cov = originals['covector_register']['cases'][cid]
            response = originals['response_register']['cases'][cid]
            exist = originals['original_certificates']['replayed_archived_certificates'][cid]
            regularity = mixed['case_register'][cid]
            state = old['final_state']
            state_hash = identity(state)
            box = old['variable_intervals']
            box_hash = identity(box)
            require(old['n']==n and old['power']==int(m) and old['side']==side and state==cov['final_state']
                    and state_hash==old['final_state_sha256']==cov['final_state_sha256']
                    and all(v['source_final_state_sha256']==state_hash for v in (old,response,a,y,r,z,wi[cid],ri[cid]))
                    and identity(cov)==old['full_source_case_sha256']==response['source_case_sha256']==a['source_case_sha256'],
                    'state and full case ' + cid)
            require(all(v['variable_intervals_sha256']==box_hash for v in (old,a,r,z,wi[cid],ri[cid]))
                    and wi[cid]['variable_order']==names and old['variable_to_state_slot']==slots
                    and sorted(box)==names and all(box[v]==state[field][slot] for v,(field,slot) in slots.items())
                    and all(box[v]==value for v,value in old['original_held_parameter_intervals'].items())
                    and all(state['w'][j]==old['fixed_zero_weight_intervals'][f'w{j}']==['0','0']
                            for j in prior['families'][family]['fixed_zero_weight_sites'])
                    and old['terminal_clock']==box['tau']==state['y'][n-1]
                    and old['terminal_weight']==box['W']==state['w'][n-1], 'original box ' + cid)
            require(identity(exist)==a['existence_record_sha256'] and exist['archive_case']==cid
                    and exist['archive_box_subset_of_original_full_box'] is True
                    and exist['archive_box_root_retention']==a['existence_status']=='PASS'
                    and exist['contraction_upper']==response['original_q']==cov['original_contraction_upper']
                    and 0<=Fraction(response['original_q'])<1, 'inherited existence ' + cid)
            prem = theory['inherited_regularity_premises'][cid]
            comb = block['combined_cases'][cid]
            status = regularity['mixed_Jacobian']
            cert = regularity['response_B']
            require(identity(regularity)==a['M_regularity_record_sha256']
                    and status==a['M_regularity_status']=='REGULAR_BY_EXACT_SCHUR_FACTORIZATION'
                    and prem['inner_J']==regularity['interior_J']=='INHERITED_REGULAR'
                    and prem['response_B']=='INHERITED_REGULAR' and prem['rank']==comb['rank']==4
                    and cert==prem['source']==comb['certificate']==a['M_response_certificate']
                    and all(v['inherited_existence_status']=='PASS' and v['inherited_M_regularity_status']==status
                            for v in (y,r,z)), 'inherited M chain ' + cid)
            if cid in norm['cases']:
                b = norm['cases'][cid]
                require(b['status']==cert=='UNIFORM_RANK_FOUR_VIA_FIXED_BLOCK_NORM'
                        and 0<=Fraction(b['r4'])<1, 'M block certificate ' + cid)
            else:
                lo,hi = map(Fraction,pair(response['minor_bounds']))
                require((lo>0 or hi<0) and response['minor_status']=='UNIFORM_RANK_FOUR'
                        and cert=='ORIGINAL_FIXED_LEIBNIZ_INTERVAL', 'M response certificate ' + cid)
            split[cert] += 1
            require(identity(y)==a['equality_record_sha256'] and y['delta_conclusion']==r['inherited_stationary_equality']
                    ==a['stationary_equality_status']=='DELTA_ZERO_ON_STATIONARY_SET' and y['K_zero_free'] is True
                    and Fraction(y['K_interval'][1])<0 and y['E_interval']==['0','0'] and z['inherited_y4_equals_y5'] is True,
                    'inherited y4=y5 ' + cid)
            require(z['weight_conclusion']=='WEIGHTS_EQUAL_ON_STATIONARY_SET' and z['B_zero_free'] is True
                    and z['E_identically_zero'] is True and z['E_interval']==wi[cid]['polynomials']['E']['interval']==['0','0']
                    and z['B_interval']==wi[cid]['polynomials']['B']['interval'] and Fraction(z['B_interval'][0])>0,
                    'inherited w4=w5 ' + cid)
            old_interval = pair(r['witness_interval'])
            require(ri[cid]['witness_ref']==ref and ri[cid]['witness_interval']==r['witness_interval']
                    and Fraction(old_interval[0])<0<Fraction(old_interval[1])
                    and r['rank_status']=='UPPER_BOUND_ONLY_EXACT_RANK_OPEN' and r['certified_exact_C_rank'] is None
                    and z['rank_status']=='OPEN' and z['C_rank'] is None, 'stored expanded interval and exact rank ' + cid)
            cases.append({'id':f'{family}/{side}/m{m}', 'source_id':cid, 'state_hash':state_hash,
                          'source_box_hash':box_hash, 'box':[pair(box[v]) for v in names], 'old':old_interval,
                          'existence':'PASS','M_regularity':status,'M_certificate':cert,'y4_equals_y5':True,'w4_equals_w5':True,
                          'records_sha256':{'existence':identity(exist),'M':identity(regularity),'density':identity(y),
                                            'weight':identity(z),'rank':identity(r),'old_trace':identity(ri[cid])}})
        require(len(cases)==16, 'sixteen archived cases per family')
        families[family] = {'names':names,'ref':ref,'terms':sorted(terms),'cases':cases,
                            'rows':rows,'columns':w['column_indices'],'row_labels':w['row_labels'],
                            'column_labels':w['column_labels'],'complete_historical_family_sha256':identity(f)}
    require(snapshot()==before, 'immutable input sources')
    return {'schema':'fixed-witness-source-register-v1','execution_status':'PASS','families':families,
            'M_certificates':dict(split),'prior':evidence,'source_case_order':CASES,
            'source_records_verified':len(before),'source_executions_repeated':0,
            'new_factor_calls':0,'new_polynomial_evaluations':0,'new_rank_computations':0}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write', action='store_true', help='create the input register once, exclusively')
    opt = parser.parse_args()
    data = pretty(extract())
    path = HERE/'Daten.json'
    if opt.write:
        with path.open('xb') as output:
            output.write(data)
    require(path.read_bytes()==data, 'canonical input register differs')
    print(json.dumps({'execution_status':'PASS','cases':32,'source_files':573,'contract_pins':14,
                      'prior_replays_verified':2,'witnesses':2,'sha256':digest(data)},sort_keys=True))
