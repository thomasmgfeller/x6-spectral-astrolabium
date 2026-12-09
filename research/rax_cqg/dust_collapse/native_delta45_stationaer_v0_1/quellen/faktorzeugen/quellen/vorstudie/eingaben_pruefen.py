"""Reproduce all 32 pinned source inputs without any rank or witness evaluation.

Default and --check compare existing Eingabenregister.json byte-for-byte.
--write is assembly-only and is disabled when the study or output is sealed.
No prior scientific implementation is imported and no source is modified.
"""
from __future__ import annotations
import argparse
from pathlib import Path
from hashlib import sha256
from fractions import Fraction
import gzip
import json
import sys

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent
NAME = 'Eingabenregister.json'
PLAN = '3632297809c18425298e7b62fe323fc9e0053bd792a67db58ae183cdb12c59ac'
SOURCE_INVENTORY = 'e4cb6f8f1a069c8ed294375194c954efb66e20bf84ccc06a465d00cd6547703f'
SOURCE_COMMIT = 'c8f708ff55effbe9d1cd186f2aaeb5bee4dc4970'

REL = {
    'contract': 'Anschlussvertrag.md',
    'mixed_register': 'Gemischte_Karte_Register.json',
    'covector_register': 'quellen/vorstudie/'*3+'audit_intervalle/Intervallregister.json',
    'response_register': 'quellen/vorstudie/'*2+'audit_intervalle/Antwortregister.json',
    'original_certificates': 'quellen/vorstudie/'*4+'audit_herkunft/Zertifikatsregister.json',
    'original_states': 'quellen/vorstudie/'*4+'audit_herkunft/source/Stationaritaetsdaten.json.gz',
}
PINS = {
    'contract': '31ee4add196cbae9c900788141a6f5e674711fd00b984fc106ae8a59943bf08f',
    'mixed_register': '56a6e9828a0e5b208a0e50a25f383bc63f0200091f36675586e9c05410880881',
    'covector_register': '98ef196904243e75241da02bb99cae7059c6f8e7be7858b8b96fe8b2e7b02b5e',
    'response_register': 'ded9abfab3e895056fa1b426dabdad7359c6948d59dd148a50570fc89cbcb0f8',
    'original_certificates': 'cb8cb4a56999f28982ce1b84a3993a542c4df9119c644362151b6e21e57f4edc',
    'original_states': 'd81a72a11e5f4cd64af65c9dbf2fde795a2499925ad997ac89fc7c9ec52fbc9f',
}


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def canonical(value):
    return json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(',', ':')).encode()


def digest(value):
    return sha256(value).hexdigest()


def inventory(root):
    result = {}
    for path in root.rglob('*'):
        require(not path.is_symlink(), f'Symlink: {path}')
        if path.is_file():
            result[path.relative_to(root).as_posix()] = (digest(path.read_bytes()), path.stat().st_mtime_ns)
    return result

def encoded(value):
    return (json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2)+'\n').encode()


def build(study_root=ROOT):
    study_root = Path(study_root).resolve()
    source = study_root/'quellen/vorstudie'
    require(digest((study_root/'Pruefplan.md').read_bytes()) == PLAN, 'Execution plan pin')
    source_inventory_raw = (study_root/'Quellen.json').read_bytes()
    require(digest(source_inventory_raw) == SOURCE_INVENTORY, 'Source inventory pin')
    source_inventory = json.loads(source_inventory_raw)
    require(source_inventory['schema'] == 'six_argument_source_inventory_v0_1', 'Source inventory schema')
    require(source_inventory['source_commit'] == SOURCE_COMMIT and source_inventory['source_pr'] == 468, 'Published source provenance')
    require(source_inventory['source_files'] == 197, 'Source inventory file count')
    before = inventory(source)
    require(len(before) == 197, 'Previous study file count')
    require(before['SHA256SUMS'][0] == 'cb407034f1f9c19e5a72e283624b2841ca0bb543ff54c67063b7335c27d1ca38', 'Previous study manifest pin')
    manifest = {}
    for line in (source/'SHA256SUMS').read_text().splitlines():
        hashed, name = line.split('  ', 1)
        require(name not in manifest, 'Duplicate manifest path')
        manifest[name] = hashed
    require(len(manifest) == 196 and set(manifest) == set(before)-{'SHA256SUMS'}, 'Previous manifest membership')
    require(all(before[name][0] == hashed for name, hashed in manifest.items()), 'Previous manifest bytes')
    data = {}
    source_pins = {}
    for role, relative in REL.items():
        raw = (source/relative).read_bytes()
        require(digest(raw) == PINS[role], f'Pinned source changed: {role}')
        source_pins[role] = {'relative_to_mixed_study': relative, 'relative_to_study': 'quellen/vorstudie/'+relative, 'sha256': digest(raw), 'bytes': len(raw)}
        if role != 'contract':
            data[role] = json.loads(gzip.decompress(raw) if relative.endswith('.gz') else raw)
    covectors = data['covector_register']
    response = data['response_register']
    mixed = data['mixed_register']
    certificates = data['original_certificates']['replayed_archived_certificates']
    states = data['original_states']['states']
    names = {f'N{n}_{side}_{power}' for n in (25,26) for side in ('heavy','light') for power in range(20,28)}
    require(set(covectors['cases']) == set(response['cases']) == set(certificates) == names, 'Exact 32 source cases')
    require(covectors['schema'] == 'early_boundary_covectors_interval_register_v0_1', 'Covector schema')
    require(response['schema'] == 'boundary_response_interval_register_v0_1', 'Response schema')
    require(response['source_covector_register_sha256'] == PINS['covector_register'], 'Response parent register pin')
    require(response['source_original_certificates_sha256'] == PINS['original_certificates'], 'Response certificate pin')
    q_names = ['w7','w8','w9','w10','tau','W']
    held = [0,1,2,3,7,8,9,10]
    zero = [15,17,20,22]
    case_evidence = {}
    variable_maps = {}
    endpoint_pair_count = 0
    held_pair_count = 0
    free_pair_count = 0
    zero_pair_count = 0

    for name in sorted(names):
        case = covectors['cases'][name]
        answer = response['cases'][name]
        frozen = certificates[name]
        state = case['final_state']
        label, side, power_text = name.split('_')
        n, power = int(label[1:]), int(power_text)
        family = mixed['families'][label]
        terminal = n-1
        require(case['n'] == n and case['power'] == power and case['side'] == side == state['side'], f'{name}: labels')
        require(answer['n'] == n and answer['power'] == power and answer['family'] == side, f'{name}: response labels')
        state_hash = digest(canonical(state))
        require(state_hash == case['final_state_sha256'] == answer['source_final_state_sha256'], f'{name}: final_state hash chain')
        require(digest(canonical(case)) == answer['source_case_sha256'], f'{name}: complete source case pin')
        require(set(state) == {'coeff','order','side','w','y'}, f'{name}: full state schema')
        require(len(state['y']) == len(state['w']) == n, f'{name}: state lengths')
        for field in ('y','w'):
            for i, endpoints in enumerate(state[field]):
                require(isinstance(endpoints,list) and len(endpoints) == 2 and all(isinstance(v,str) for v in endpoints), f'{name}: interval schema')
                lo, hi = map(Fraction,endpoints)
                require(lo <= hi and [str(lo),str(hi)] == endpoints, f'{name}: exact canonical endpoints {field}{i}')
                source_lo, source_hi = map(Fraction, states[name][field][i])
                require(source_lo <= lo <= hi <= source_hi, f'{name}: final state outside original archive box')
                endpoint_pair_count += 1
        require(case['free_clock_sites'] == family['free_clock_sites'] == answer['free_clock_sites'] == frozen['free_clock_sites'], f'{name}: free clock mask')
        require(case['free_weight_sites'] == family['free_weight_sites'] == answer['free_weight_sites'] == frozen['free_weight_sites'], f'{name}: free weight mask')
        require(case['held_clock_sites'] == held and case['fixed_zero_stratum_sites'] == family['fixed_zero_weight_sites'] == zero, f'{name}: held/null masks')
        require(len(case['free_clock_sites']) == n-9 and len(case['free_weight_sites']) == n-13, f'{name}: interior dimensions')
        require(family['terminal_site'] == terminal and family['variables']['c'][4:] == q_names, f'{name}: terminal/q roles')
        require(family['polynomials']['G_c']['shape'] == [2*n-18,10] and family['polynomials']['G_c']['column_labels'] == family['variables']['c'], f'{name}: source G_c schema')
        require(family['polynomials']['G_c']['row_labels'] == family['row_labels'], f'{name}: residual row labels')
        for field in ('y','w'):
            for i in held+[terminal]:
                require(state[field][i] == states[name][field][i], f'{name}: held endpoint changed: {field}{i}')
                held_pair_count += 1
        for i in zero:
            require(state['w'][i] == ['0','0'] and i in case['free_clock_sites'], f'{name}: null stratum')
            zero_pair_count += 1
        require(state['y'][terminal] == ['2','2'], f'{name}: terminal clock')
        require(state['w'][terminal] == [str(Fraction(1,2**power))]*2, f'{name}: terminal weight')
        require(case['stored_centre'] == frozen['stored_centre'] and case['original_radii'] == frozen['original_radii'], f'{name}: original center/radii')
        require(case['rational_preconditioner'] == frozen['rational_preconditioner'], f'{name}: original preconditioner')
        require(case['original_contraction_upper'] == frozen['contraction_upper'] and case['original_image_upper'] == frozen['image_upper'], f'{name}: original bounds')
        require(case['initial_uniform_full_certificate'] == 'PASS', f'{name}: initial certificate')
        require(frozen['snapshot_byte_identity'] is True and states[name]['source_state_sha256'] == frozen['source_state_sha256'], f'{name}: original raw state pin')
        free = [('y',i) for i in case['free_clock_sites']]+[('w',i) for i in case['free_weight_sites']]
        require(answer['free_coordinate_order'] == [list(p) for p in free], f'{name}: response free order')
        require(family['variables']['z'] == [f'{field}{i}' for field,i in free], f'{name}: mixed free order')
        require(family['variables']['unknowns'] == family['variables']['z']+['y7','y8','y9','y10'], f'{name}: mixed unknown order')
        require(len(case['tightening_steps']) == 5 and case['final_radii'] == case['tightening_steps'][-1]['output_radii'], f'{name}: historical last state')
        previous = case['original_radii']
        for index,step in enumerate(case['tightening_steps'],start=1):
            require(step['iteration'] == index and step['input_radii'] == previous and step['root_retention'] == 'PASS_UNIFORM_OVER_HELD_PARAMETER_BOX', f'{name}: stored historical chain')
            require(all(0 < Fraction(new) <= Fraction(old) for old,new in zip(previous,step['output_radii'],strict=True)), f'{name}: archived subset chain')
            previous = step['output_radii']
        for (field,i),center,radius in zip(free,case['stored_centre'],case['final_radii'],strict=True):
            require(state[field][i] == [str(Fraction(center)-Fraction(radius)),str(Fraction(center)+Fraction(radius))], f'{name}: final endpoint/radius consistency')
            free_pair_count += 1
        boundary = [('y',i) for i in held[:4]]+[('w',i) for i in held[:4]]+[('y',i) for i in held[4:]]+[('w',i) for i in held[4:]]+[('y',terminal),('w',terminal)]
        require(answer['boundary_coordinate_order'] == [list(p) for p in boundary], f'{name}: boundary coordinate order')
        mapping = {f'{field}{i}':[field,i] for field in ('y','w') for i in range(n) if i!=terminal and not(field=='w' and i in zero)}
        mapping.update(tau=['y',terminal], W=['w',terminal])
        require(set(mapping) == set(family['variables']['unknowns']+family['variables']['e']+family['variables']['c']), f'{name}: complete active variable mapping')
        variable_maps[label] = {
            'terminal_site': terminal, 'q_order':q_names,
            'q_state_slots':[['w',i] for i in (7,8,9,10)]+[['y',terminal],['w',terminal]],
            'z_order':family['variables']['z'], 'l_order':family['variables']['l'],
            'e_order':family['variables']['e'], 'c_order':family['variables']['c'],
            'u_order':family['variables']['unknowns'], 'active_variable_to_source_slot':mapping,
            'pbar_role':'Formal covector inputs, not independent physical final_state slots; no synthetic pbar midpoint or box is authorized.'}
        case_evidence[name] = {'n':n,'side':side,'power':power,'final_state_sha256':state_hash,'full_source_case_sha256':answer['source_case_sha256'],'original_source_state_sha256':frozen['source_state_sha256'],'source_record':case['source_record'],'free_clock_slots':len(case['free_clock_sites']),'free_weight_slots':len(case['free_weight_sites']),'original_held_intervals_byte_preserved':18,'historical_final_state_selection':'LAST_ARCHIVED_FINAL_STATE; NO_NEW_IMAGE_STEP','terminal_clock':state['y'][terminal],'terminal_weight':state['w'][terminal],'q_singleton_inputs':[q for q,(field,i) in zip(q_names,variable_maps[label]['q_state_slots']) if state[field][i][0]==state[field][i][1]]}
        variable_intervals = {variable:state[field][i] for variable,(field,i) in mapping.items()}
        require(not any(variable.startswith('pbar') for variable in variable_intervals), f'{name}: synthetic pbar inputs forbidden')
        held_intervals = {('tau' if field=='y' else 'W') if i==terminal else f'{field}{i}':state[field][i] for field,i in boundary}
        case_evidence[name].update(final_state=state, source_final_state_sha256=state_hash, variable_intervals=variable_intervals, variable_intervals_sha256=digest(canonical(variable_intervals)), variable_to_state_slot=mapping, original_held_parameter_intervals=held_intervals, fixed_zero_weight_intervals={f'w{i}':state['w'][i] for i in zero}, source_final_state_pointer=f'cases/{name}/final_state', pbar_status='NOT_NEEDED_BY_C_AND_ITS_WITNESS; NO_SYNTHETIC_PBAR_INTERVALS')

    require(endpoint_pair_count==1632 and held_pair_count==576 and free_pair_count==928 and zero_pair_count==128, 'Complete state slot accounting')
    require(inventory(source)==before,'Source study modified during audit')

    require(source_inventory['files'] == {name:hashed for name,(hashed,mtime) in before.items()}, 'Complete source inventory hash map')
    require(source_inventory['source_contract_sha256'] == PINS['contract'] and source_inventory['source_manifest_sha256'] == before['SHA256SUMS'][0], 'Source inventory contract and manifest')
    require(source_inventory['source_path'] == 'research/rax_cqg/dust_collapse/native_gemischte_randkarte_v0_1', 'Source repository path')
    source_q_entries = 0
    for label,family in mixed['families'].items():
        for row in family['polynomials']['G_c']['entries']:
            require(len(row) == 10, 'Source G_c row width')
            for polynomial in row[4:]:
                source_q_entries += 1
                for term in polynomial:
                    require(str(Fraction(term['coefficient'])) == term['coefficient'], 'Canonical source coefficient')
                    for variable,power in term['powers']:
                        require(variable in variable_maps[label]['active_variable_to_source_slot'] and not variable.startswith('pbar'), 'Unsupported source variable or pbar dependence')
                        require(isinstance(power,int) and power>0, 'Source exponent')
    require(source_q_entries == 396, 'Existing G_q-source entry count')
    return {
        'schema':'six_argument_pinned_input_register_v0_1',
        'record_role':'PINNED_SOURCE_INPUTS_BEFORE_WITNESS_INTERVAL_EVALUATION',
        'execution_status':'PASS',
        'source_commit':SOURCE_COMMIT, 'source_pr':468,
        'plan_sha256':PLAN, 'source_inventory_sha256':SOURCE_INVENTORY,
        'implementation_sha256':digest(Path(__file__).read_bytes()),
        'source_file_count':197, 'source_manifest_entries':196,
        'source_manifest_sha256':before['SHA256SUMS'][0],
        'source_pins':source_pins,
        'case_order':sorted(names), 'cases':case_evidence,
        'family_variable_maps':variable_maps,
        'canonical_state_hash_encoding':'json.dumps(state, sort_keys=True, ensure_ascii=False, separators=(",", ":")).encode(); no trailing newline',
        'interval_encoding':'Original canonical rational [lo,hi] strings; no float conversion, midpoint or inward rounding',
        'pbar_note':'G_q differentiates F and Q_e/38-pbar at fixed u,a. The pinned last six G_c columns contain no pbar variables. No pbar source coordinate or artificial pbar interval is introduced. A later witness must have support within variable_intervals.',
        'check_counts':{
            'source_cases':32, 'source_cases_per_order':16,
            'final_state_hash_chains':32, 'complete_source_case_hashes':32,
            'complete_state_interval_pairs':endpoint_pair_count,
            'unchanged_original_held_parameter_pairs':held_pair_count,
            'free_intervals_matching_archived_final_radii':free_pair_count,
            'fixed_zero_weight_interval_pairs':zero_pair_count,
            'active_variable_interval_pairs':sum(len(case['variable_intervals']) for case in case_evidence.values()),
            'existing_G_c_last_six_entries_with_supported_variables':source_q_entries,
        },
        'source_integrity':'PASS_ALL_197_SOURCE_BYTES_AND_MTIMES_UNCHANGED',
        'scope':'Reconstruct and verify only existing final_state inputs and name mappings; no new rank, witness, interval evaluation, image cut or root search.',
        'symbolic_rank_computations':0, 'rank_witness_computations':0,
        'witness_interval_evaluations':0, 'scientific_full_replays':0,
        'new_image_cuts':0, 'new_root_searches':0,
        'P3':'HOLD', 'pilot_radii':'8 NOT_RUN', 'P3_checkpoints':'60 NOT_RUN',
        'physical_boundary_impulse':'NOT_DERIVED', 'physical_material_transfer':'NOT_DERIVED',
        'retarded_dynamics':'NOT_DERIVED', 'common_physical_initial_preparation':'NOT_PROVED',
        'common_image_overlap':'NOT_PROVED',
    }


def ensure_unsealed(study_root, output_root):
    require(not (study_root/'SHA256SUMS').exists(), 'Sealed study: --write is disabled')
    require(not output_root.is_relative_to(study_root/'quellen'), 'Never write into preserved sources')
    for folder in (output_root,*output_root.parents):
        require(not (folder/'SHA256SUMS').exists(), 'Sealed output ancestry: --write is disabled')
    require(not (output_root/NAME).is_symlink(), 'No output symlink')


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    modes=parser.add_mutually_exclusive_group()
    modes.add_argument('--write',action='store_true')
    modes.add_argument('--check',action='store_true')
    parser.add_argument('--study-root',type=Path,default=ROOT)
    parser.add_argument('--output-root',type=Path)
    args=parser.parse_args()
    study_root=args.study_root.resolve()
    output_root=(args.output_root or study_root).resolve()
    if args.write:
        ensure_unsealed(study_root,output_root)
    record=build(study_root)
    raw=encoded(record)
    if args.write:
        ensure_unsealed(study_root,output_root)
        output_root.mkdir(parents=True,exist_ok=True)
        (output_root/NAME).write_bytes(raw)
    else:
        require((output_root/NAME).read_bytes()==raw, 'Eingabenregister.json not reproduced byte-for-byte')
    print(json.dumps({'execution_status':'PASS','mode':'WRITE_INPUT_ASSEMBLY' if args.write else 'READ_ONLY_INPUT_CHECK','cases':32,'state_interval_pairs':1632,'held_parameter_intervals_preserved':576,'witness_evaluations':0,'input_register_sha256':digest(raw)},sort_keys=True))


if __name__=='__main__':
    main()
