"""Replay the existing N19 apparatus and audit its coupling to a scalar source.

No matter--scalar interaction is introduced.  The exact symbolic calculation
keeps all six device coordinates independent before varying the original link
action.  Archived reference modules execute in separate processes to avoid
their deliberately short module names colliding.
"""
from hashlib import sha1, sha256
from pathlib import Path
import argparse
import json
import subprocess
import sys

import sympy as sp

ROOT = Path(__file__).resolve().parent
ARCHIVE = ROOT.parent / 'archiv_detektor'
CANONICAL = ARCHIVE / 'n19_sender_detektor_und_gespeicherte_pulsantwort_v0_1'
MATERIAL = ARCHIVE / 'n19_materielle_leeruhrauslese_und_speicher_v0_1'


def provenance():
    data = json.loads((ARCHIVE / 'Herkunft.json').read_text())
    for item in data['files']:
        raw = (ARCHIVE / item['local']).read_bytes()
        assert len(raw) == item['bytes']
        assert sha256(raw).hexdigest() == item['sha256']
        assert sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest() == item['git_blob']
    return {'commit': data['commit'], 'original_files_verified': len(data['files'])}


def child(folder, program):
    result = subprocess.run([sys.executable, '-B', '-c', program], cwd=folder,
                            text=True, capture_output=True, check=True)
    return json.loads(result.stdout)


CANONICAL_PROGRAM = r'''
from vorstudie import inputs
import sonden, feldkraft, gegenrechnung, json
from pathlib import Path
from fractions import Fraction as F
with inputs() as (bg, select, matrices, reference):
    direct = sonden.analyse(bg, select, matrices)
    force = feldkraft.run(bg, select, matrices)
    independent = gegenrechnung.check(bg, select, matrices, reference)
    assert direct == json.loads(Path('Ergebnisse.json').read_text())
    assert force == json.loads(Path('Feldkraft.json').read_text())
    assert independent == json.loads(Path('Gegenrechnung.json').read_text())
    live = sorted(set(bg.nodes)-bg.past)
    kernel = gegenrechnung.local_operators(bg)
    flow = gegenrechnung.transfer(bg, kernel)
    n = len(live)
    A = [[kernel.get((i,j),0)-int(i==j) for i in live] for j in live]
    G = [[-flow[j,i] for i in live] for j in live]
    identity = [[int(i==j) for j in range(n)] for i in range(n)]
    assert gegenrechnung.product(A,G) == identity
    assert gegenrechnung.product(G,A) == identity
    source,receiver = direct['source'],direct['receiver']
    assert direct['arms']['on']['mean'] == str(G[live.index(receiver)][live.index(source)])
    report = {
        'reference_registers_matched': ['Ergebnisse.json','Feldkraft.json','Gegenrechnung.json'],
        'source':source,'receiver':receiver,'developed_field_pairs':len(live),
        'total_canonical_pairs':direct['canonical_modes'],
        'identity_A_G_both_sides_entries':2*n*n,
        'operator':'A=-I+L; L uses open interval coefficients 1,-9,16,-8',
        'transfer_identity':'G=A^-1=-F; F=(I-L)^-1',
        'direct_source_transfer':direct['arms']['on']['mean'],
        'direct_record_row':direct['arms']['on']['record_row'],
        'force_transfer_by_lambda':{k:v['on']['mean'] for k,v in force['kinetic_step'].items()},
        'baseline_position_covariance':force['baseline_position_covariance'],
        'past_four_pairs_covariance_rank_bound':force['four_past_pairs_linear_covariance_rank_at_most'],
        'independent_checks':independent,
        'native_dust_derivation':'NOT_ESTABLISHED',
    }
    print(json.dumps(report,sort_keys=True))
'''


MATERIAL_PROGRAM = r'''
from grunddaten import inputs
import gegenversuch,json
from pathlib import Path
with inputs() as (_, previous, early):
    result=gegenversuch.run(early)
    assert result==json.loads(Path('Kontrollen.json').read_text())
    report={k:v for k,v in result.items() if k not in ['positive_cone_witness_with_memory','common_coarse_readings']}
    report['reference_register_matched']='Kontrollen.json'
    report['known_density_source_arms']=['-1/1000000','0','1/1000000']
    report['scalar_source_is_density_source']=False
    print(json.dumps(report,sort_keys=True))
'''


def symbolic_device():
    u,s,h,t,k = sp.symbols('u s h t k', real=True)
    wz,wr,wk,kappa = sp.symbols('wz wr wk kappa', positive=True)
    gain,delta,pu,ph,pt = sp.symbols('g delta pu ph pt', real=True)
    relay,xu,xh,zu,zh,stamp = coords = sp.symbols('A Xu Xh Zu Zh B', real=True)
    links=[(s-u,relay,gain,wz,delta),
           (t-s,xu-relay,gain,wr,delta),
           (t-h,xh,gain,wr,delta),
           (k-t,zu-xu,0,wk,0),
           (k-t,zh-xh,0,wk,0),
           (k-t,stamp,1,wk,delta)]
    action=sum(weight*(kappa*(dx-g*dy)**2+d*dy**2)
               for dy,dx,g,weight,d in links)-2*(pu*zu+ph*zh+pt*stamp)
    solved={relay:gain*(s-u)+pu/(kappa*wz),
            xu:gain*(t-u)+pu/kappa*(1/wz+1/wr),
            xh:gain*(t-h)+ph/(kappa*wr),
            zu:gain*(t-u)+pu/kappa*(1/wz+1/wr+1/wk),
            zh:gain*(t-h)+ph/kappa*(1/wr+1/wk),
            stamp:k-t+pt/(kappa*wk)}
    def clean(value):
        return sp.factor(sp.simplify(value))
    def zero(value):
        assert clean(value)==0, str(value)
    gradients={str(v):clean(sp.diff(action,v)) for v in coords}
    for v in coords:
        zero(sp.diff(action,v).subs(solved))
    reduced=clean(action.subs(solved))
    expected=-2*gain*(pu*(t-u)+ph*(t-h))-2*pt*(k-t)
    expected-=(pu**2/wz+(pu**2+ph**2)/wr+(pu**2+ph**2+pt**2)/wk)/kappa
    expected+=delta*(wz*(s-u)**2+wr*((t-s)**2+(t-h)**2)+wk*(k-t)**2)
    zero(reduced-expected)
    density={str(v):clean(sp.diff(action,v).subs(solved)) for v in (wz,wr,wk)}
    clock={str(v):clean(-sp.diff(action,v).subs(solved)/2) for v in (u,s,h,t,k)}
    expected_density={wz:delta*(s-u)**2+pu**2/(kappa*wz**2),
                      wr:delta*((t-s)**2+(t-h)**2)+(pu**2+ph**2)/(kappa*wr**2),
                      wk:delta*(k-t)**2+(pu**2+ph**2+pt**2)/(kappa*wk**2)}
    for v,target in expected_density.items():
        zero(density[str(v)]-target)
    for v in (u,s,h,t,k,wz,wr,wk):
        zero(sp.diff(action,v).subs(solved)-sp.diff(reduced,v))
    unloaded={pu:0,ph:0,pt:0,delta:0}
    for v in (u,s,h,t,k,wz,wr,wk):
        zero(sp.diff(action,v).subs(solved).subs(unloaded))

    # Scalar variables have not been introduced into the original matter device.
    # The exact structural statement applies to any size of the separate A block.
    phi,jphi=sp.symbols('phi jphi',real=True)
    variables=(*coords,u,s,h,t,k,wz,wr,wk)
    mixed=[clean(sp.diff(action,v,phi)) for v in variables]
    assert mixed==[0]*len(variables)
    record_source_derivatives={str(q):clean(sp.diff(value,jphi)) for q,value in solved.items()}
    assert all(v==0 for v in record_source_derivatives.values())
    # Nonzero scalar responses coexist with identical matter-record expressions.
    source_arms=(-1,0,1)
    fixed_record=[solved[q] for q in (xu,xh,zu,zh,stamp)]
    records=[[v.subs(jphi,J) for v in fixed_record] for J in source_arms]
    assert records[0]==records[1]==records[2]

    # Positive weights at the empty clock sites would add these omitted equations.
    D15=19+16*(u+5)**2-9*(u+4)**2+(u+3)**2
    D17=19+(h+5)**2
    zero(D15-(8*(u+sp.Rational(47,8))**2+sp.Rational(63,8)))
    assert sp.Rational(63,8)>0 and 19>0
    return {
        'device_action':'sum kappa*w*(DeltaX-g*DeltaY)^2 + delta*w*DeltaY^2 - 2*(pu*Zu+ph*Zh+pt*B)',
        'record_solutions':{str(v):str(value) for v,value in solved.items()},
        'six_free_device_equations':{v:str(value) for v,value in gradients.items()},
        'density_equation_increments':{v:str(value) for v,value in density.items()},
        'clock_equation_increments_G_minus_half_gradient':{v:str(value) for v,value in clock.items()},
        'eliminated_device_action':str(clean(expected)),
        'original_boundary_status':{'w7':'fixed, so its nonzero derivative was not an old free equation',
                                    'Y7':'fixed normalization clock in the reconstructed device family',
                                    'terminal_momenta':'specified source-independent boundary loads'},
        'checks':{'device_equations':6,'explicit_density_derivatives':3,
                  'eliminated_action_identity':1,'all_clock_weight_envelope_derivatives':8,
                  'unloaded_backreaction_zero':8,'mixed_scalar_device_derivatives_zero':len(mixed),
                  'record_scalar_source_derivatives_zero':len(record_source_derivatives),
                  'three_scalar_arms_same_material_record':True},
        'null_transfer_scope':'Fixed matter/device preparation and fixed geometry; same matter solution branch; zero matter-scalar coupling. Changing an independent dust source is a different experiment.',
        'empty_site_density_obstruction':{'D15':str(sp.expand(D15)),
                                          'D15_completed_square':'8*(u+47/8)^2+63/8',
                                          'D17':str(D17),'both_strictly_positive':True},
        'missing_hypothesis':'A specified matter-scalar interaction/generator with all reciprocal field, clock, weight, and apparatus equations, together with one source-independent material initial preparation.',
    }


def compute():
    if not __debug__:
        raise SystemExit('Run without -O; assertions are part of the audit.')
    origins=provenance()
    canonical=child(CANONICAL,CANONICAL_PROGRAM)
    material=child(MATERIAL,MATERIAL_PROGRAM)
    symbolic=symbolic_device()
    return {'status':'PASS','scope':'Existing apparatus audit; no new physical coupling',
            'provenance':origins,'canonical_scalar_apparatus':canonical,
            'material_clock_apparatus':material,'full_device_variation_and_null_transfer':symbolic,
            'physical_scalar_to_native_matter_transfer':'NOT_DERIVED',
            'P3':'HOLD','P3_checkpoints':'60 NOT_RUN','pilot_radii':'8 NOT_RUN'}


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check',action='store_true')
    args=parser.parse_args()
    report=compute()
    path=ROOT/'Ergebnisse.json'
    if args.check:
        assert report==json.loads(path.read_text())
    else:
        path.write_text(json.dumps(report,indent=2,ensure_ascii=False)+'\n')
    print(json.dumps({'status':report['status'],'original_files':report['provenance']['original_files_verified'],
                      'canonical_transfer':report['canonical_scalar_apparatus']['transfer_identity'],
                      'original_material_derivatives':report['material_clock_apparatus']['action'],
                      'new_symbolic_checks':report['full_device_variation_and_null_transfer']['checks'],
                      'physical_scalar_to_native_matter_transfer':report['physical_scalar_to_native_matter_transfer']},indent=2))
