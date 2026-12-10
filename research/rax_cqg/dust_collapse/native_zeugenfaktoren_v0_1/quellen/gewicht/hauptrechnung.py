#!/usr/bin/env python3
"""Fixed flow/weight difference contract; primary exact sparse arithmetic.

Arithmetic primitives derive from the archived primary density implementation.
No independent engine or source calculator is imported. Scientific phases require
sealed inputs and code; only B and E are evaluated on the unchanged boxes.
"""
from __future__ import annotations
import argparse
from fractions import Fraction as Q
import hashlib
import json
from pathlib import Path
import signal
import time

ROOT=Path(__file__).resolve().parent
SRC=ROOT/'quellen/c_rang'
MIX='quellen/dichte/quellen/delta45/quellen/faktorzeugen/quellen/vorstudie/quellen/vorstudie/Gemischte_Karte_Register.json'
INPUT='quellen/dichte/quellen/delta45/quellen/faktorzeugen/quellen/vorstudie/Eingabenregister.json'
CASE_ORDER=[f'N{n}_{s}_{m}' for n in (25,26) for s in ('heavy','light') for m in range(20,28)]

def encode(obj):
    return (json.dumps(obj,ensure_ascii=False,sort_keys=True,indent=2)+'\n').encode()

def read(path):
    return json.loads(Path(path).read_text(encoding='utf-8'))

def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()

def compact_hash(value):
    return hashlib.sha256(json.dumps(value,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()).hexdigest()

def verify_seal(name):
    data=read(ROOT/name)
    assert data['file_count']==len(data['files'])
    for rel,expected in data['files'].items():
        assert not Path(rel).is_absolute() and '..' not in Path(rel).parts
        assert digest(ROOT/rel)==expected, (name,rel)
    return digest(ROOT/name)

def sources():
    assert digest(SRC/'Anschlussvertrag.md')=='6dce3b5ad00608d735e934bad04f9936c376be6ae83d83295bd8db600f74ff1e'
    assert digest(SRC/'SHA256SUMS')=='6161c67e829966b89c3b29713b8d59b642d90b20d70961f77fab0a1ed0aabd0a'
    entries={}
    for line in (SRC/'SHA256SUMS').read_text().splitlines():
        h,rel=line.split('  ',1)
        assert rel not in entries and not Path(rel).is_absolute() and '..' not in Path(rel).parts
        entries[rel]=h
    actual={p.relative_to(SRC).as_posix() for p in SRC.rglob('*') if p.is_file()}
    assert len(actual)==493 and actual==set(entries)|{'SHA256SUMS'}
    for rel,h in entries.items():
        assert digest(SRC/rel)==h,('source manifest',rel)
    assert digest(SRC/MIX)=='56a6e9828a0e5b208a0e50a25f383bc63f0200091f36675586e9c05410880881'
    assert digest(SRC/INPUT)=='7b3c5df7f596e95a16cc545642a8396a288c7615b3fd8a3579705fcb0d29b5a5'
    return read(SRC/MIX),read(SRC/INPUT)


class Budget:
    """Every dictionary mutation producing a polynomial is monitored."""
    def __init__(self):
        self.maximum = 0
        self.observations = 0
        self.start = time.monotonic()

    def observe(self, p):
        self.observations += 1
        self.maximum = max(self.maximum, len(p))
        if len(p) > 200000:
            raise RuntimeError('NOT_CERTIFIED: explicit polynomial exceeds 200000 monomials')
        if time.monotonic() - self.start > 240:
            raise RuntimeError('NOT_CERTIFIED: construction exceeds 240 seconds')

    def add(self, p, exponents, coefficient):
        if not coefficient:
            self.observe(p)
            return
        value = p.get(exponents, Q(0)) + coefficient
        if value:
            p[exponents] = value
        else:
            p.pop(exponents, None)
        self.observe(p)

def load_poly(terms, names, budget):
    index = {v: i for i, v in enumerate(names)}
    result = {}
    for term in terms:
        exp = [0] * len(names)
        seen = set()
        for variable, power in term['powers']:
            assert variable in index and not variable.startswith('pbar')
            assert variable not in seen and isinstance(power, int) and power > 0
            seen.add(variable)
            exp[index[variable]] = power
        budget.add(result, tuple(exp), Q(term['coefficient']))
    return result

def scaled_sum(parts, budget):
    result = {}
    for scalar, poly in parts:
        for exp in sorted(poly):
            budget.add(result, exp, scalar * poly[exp])
    return result

def multiply(p, q, budget):
    result = {}
    for e in sorted(p):
        for f in sorted(q):
            budget.add(result, tuple(x+y for x, y in zip(e, f)), p[e]*q[f])
    return result

def terms(p):
    return [{'coefficient': str(p[e]), 'exponents': list(e)} for e in sorted(p)]

def timeout_handler(*_):
    raise RuntimeError('NOT_CERTIFIED: per-order 240 second wall limit')

def fmt(interval):
    return [str(v) for v in interval]

def mul(x, y):
    ps = [a*b for a in x for b in y]
    return min(ps), max(ps)

def power(interval, e):
    a, b = interval
    assert e >= 0 and a <= b
    if e == 0:
        return Q(1), Q(1)
    if e % 2:
        return a**e, b**e
    return (Q(0) if a <= 0 <= b else min(a**e, b**e)), max(a**e, b**e)

def evaluate(poly, names, box):
    total = (Q(0), Q(0))
    records = []
    assert [t['exponents'] for t in poly] == sorted(t['exponents'] for t in poly)
    for term in poly:
        c, exp = Q(term['coefficient']), term['exponents']
        assert len(exp) == len(names)
        product = c, c
        steps = []
        for v, e in zip(names, exp):
            if not e:
                continue
            pw = power(box[v], e)
            after = mul(product, pw)
            steps.append({'variable': v, 'exponent': e, 'source_interval': fmt(box[v]),
                          'power_interval': fmt(pw), 'product_before': fmt(product),
                          'product_after': fmt(after)})
            product = after
        after_sum = (total[0]+product[0], total[1]+product[1])
        records.append({'coefficient': str(c), 'exponents': exp,
                        'power_steps': steps, 'sum_before': fmt(total),
                        'term_interval': fmt(product), 'sum_after': fmt(after_sum)})
        total = after_sum
    return {'interval': fmt(total), 'term_records': records}


def transport(poly, names, old, new, budget):
    i,j=names.index(old),names.index(new)
    out={}
    for e in sorted(poly):
        f=list(e); f[j]+=f[i]; f[i]=0
        budget.add(out,tuple(f),poly[e])
    return out


def divide_monic(poly, names, budget):
    i,j=names.index('w4'),names.index('w5')
    quotient,remainder={},{}
    for ex in sorted(poly):
        e=ex[i]; c=poly[ex]
        f=list(ex); f[j]+=e; f[i]=0
        budget.add(remainder,tuple(f),c)
        for k in range(e):
            f=list(ex); f[i]=e-1-k; f[j]+=k
            budget.add(quotient,tuple(f),c)
    return quotient,remainder


def from_canonical(records,names,budget):
    out={}; previous=None
    for term in records:
        exp=term['exponents']; c=Q(term['coefficient'])
        assert len(exp)==len(names) and all(type(e) is int and e>=0 for e in exp)
        assert c and str(c)==term['coefficient']
        assert previous is None or previous<exp
        previous=exp
        budget.add(out,tuple(exp),c)
    return out


def monitor(b,passed):
    return {'maximum_explicit_dictionary_monomials':b.maximum,
            'dictionary_observations':b.observations,'limit_monomials':200000,
            'limit_seconds':240,'per_order_wall_limit_pass':passed,
            'scope':'Every explicit polynomial dictionary update; not process memory.'}


def construct():
    plan=verify_seal('Planversiegelung.json')
    mixed,inputs=sources()
    old=read(SRC/'quellen/dichte/Symbolregister.json')
    old_other=read(SRC/'quellen/dichte/audit_unabhaengig/Symbolregister.json')
    families={}; failures={}; monitors={}
    for n in (25,26):
        key=f'N{n}'; partial={}; b=Budget()
        signal.signal(signal.SIGALRM,timeout_handler)
        signal.setitimer(signal.ITIMER_REAL,240)
        try:
            source=mixed['families'][key]; G=source['polynomials']['G']
            names=sorted(inputs['family_variable_maps'][key]['active_variable_to_source_slot'])
            assert len(names)=={25:46,26:48}[n]
            assert all(not x.startswith('pbar') for x in names)
            indices={25:[12,13],26:[13,14]}[n]
            labels=['flow_y4','flow_y5']
            for i,label in zip(indices,labels):
                assert G['row_labels'][i]==source['row_labels'][i]==label
                assert len(G['entries'][i])==1
            F4,F5=[load_poly(G['entries'][i][0],names,b) for i in indices]
            partial.update(F4=F4,F5=F5)
            H=scaled_sum([(Q(1),F4),(Q(-1),F5)],b);partial['H']=H
            T=transport(H,names,'y4','y5',b);partial['T']=T
            B,E=divide_monic(T,names,b);partial.update(B=B,E=E)
            delta={}
            for v,c in [('w4',Q(1)),('w5',Q(-1))]:
                ex=[0]*len(names);ex[names.index(v)]=1;b.add(delta,tuple(ex),c)
            partial['delta_w']=delta
            f1,f2=old['families'][key],old_other['families'][key]
            assert f1['variable_order']==f2['variable_order']==names
            K=from_canonical(f1['polynomials']['K'],names,b)
            K_other=from_canonical(f2['polynomials']['K'],names,b)
            partial['K']=K
            checks={
                'H_equals_F4_minus_F5':H==scaled_sum([(Q(1),F4),(Q(-1),F5)],b),
                'T_equals_phi_H':T==transport(H,names,'y4','y5',b),
                'T_equals_B_delta_w_plus_E':T==scaled_sum([(Q(1),multiply(B,delta,b)),(Q(1),E)],b),
                'E_equals_weight_substitution':E==transport(T,names,'w4','w5',b),
                'T_y4_free':all(e[names.index('y4')]==0 for e in T),
                'B_y4_free':all(e[names.index('y4')]==0 for e in B),
                'E_y4_free':all(e[names.index('y4')]==0 for e in E),
                'E_w4_free':all(e[names.index('w4')]==0 for e in E),
                'K_sources_equal':K==K_other,
                'source_pbar_free':all(not x.startswith('pbar') for x in names),
            }
            assert all(checks.values()),checks
            comparisons={'B_equals_K':B==K,'B_equals_negative_K':B==scaled_sum([(Q(-1),K)],b)}
            families[key]={'N':n,'variable_order':names,'row_indices':indices,'row_labels':labels,
                           'polynomials':{label:terms(partial[label]) for label in ('F4','F5','H','T','delta_w','B','E','K')},
                           'identities':checks,'fixed_comparisons':comparisons}
            b.observe({})
            monitors[key]=monitor(b,True)
        except Exception as exc:
            failures[key]={'error_type':type(exc).__name__,'error':str(exc),
                           'partial_polynomials':{k:terms(v) for k,v in partial.items()}}
            monitors[key]=monitor(b,False)
        finally:
            signal.setitimer(signal.ITIMER_REAL,0)
    return {'schema':'native_weight_difference_primary_symbolic_v0_1',
            'execution_status':'PASS' if not failures and len(families)==2 else 'NOT_CERTIFIED',
            'plan_sha256':plan,'implementation_sha256':digest(__file__),
            'families':families,'failures':failures,'monitors':monitors,'symbolic_constructions':2}


def intervals():
    plan=verify_seal('Planversiegelung.json')
    symbol_seal=verify_seal('Symbolversiegelung.json')
    _,inputs=sources()
    symbolic=read(ROOT/'Symbolregister.json')
    assert symbolic['execution_status']=='PASS' and not symbolic['failures']
    counterpart=read(ROOT/'audit_unabhaengig/Symbolregister.json')
    comparison=read(ROOT/'Symbolvergleich.json')
    assert counterpart['execution_status']=='PASS' and not counterpart['failures']
    assert counterpart['plan_sha256']==symbolic['plan_sha256']==comparison['plan_sha256']==plan
    assert counterpart['symbolic_constructions']==symbolic['symbolic_constructions']==2
    assert set(symbolic['families'])==set(counterpart['families'])=={'N25','N26'}
    assert comparison['execution_status']=='PASS' and comparison['differences']==0
    assert comparison['entire_family_payloads_equal'] is True
    assert comparison['first_symbol_seal_sha256']==verify_seal('Symbol_Erstversiegelung.json')
    assert inputs['case_order']==CASE_ORDER
    cases={}
    for key in CASE_ORDER:
        case=inputs['cases'][key];family='N'+str(case['n'])
        data=symbolic['families'][family]; names=data['variable_order']
        state=case['final_state']; h=compact_hash(state)
        assert h==case['source_final_state_sha256']==case['final_state_sha256']
        mapping=inputs['family_variable_maps'][family]['active_variable_to_source_slot']
        assert mapping==case['variable_to_state_slot']
        box={}
        for name in names:
            kind,index=mapping[name]; raw=state[kind][index]
            assert raw==case['variable_intervals'][name]
            box[name]=tuple(Q(v) for v in raw)
            assert len(box[name])==2 and box[name][0]<=box[name][1]
        for i in (15,17,20,22):
            assert list(map(Q,state['w'][i]))==[Q(0),Q(0)]
        cases[key]={'N':case['n'],'source_final_state_sha256':h,
                    'variable_intervals_sha256':compact_hash(case['variable_intervals']),
                    'variable_order':names,
                    'polynomials':{label:evaluate(data['polynomials'][label],names,box) for label in ('B','E')}}
    return {'schema':'native_weight_difference_primary_intervals_v0_1','execution_status':'PASS',
            'plan_sha256':plan,'symbol_seal_sha256':symbol_seal,'implementation_sha256':digest(__file__),
            'case_order':CASE_ORDER,'cases':cases,'polynomial_interval_evaluations':64,
            'term_interval_evaluations':sum(len(p['term_records']) for c in cases.values() for p in c['polynomials'].values()),
            'new_boxes':0,'new_roots':0,'new_witnesses':0}


def controls():
    assert power((Q(-3),Q(2)),2)==(0,9)
    assert power((Q(-3),Q(2)),3)==(-27,8)
    assert mul((Q(-2),Q(1)),(Q(-4),Q(3)))==(-6,8)
    assert evaluate([],['x'],{'x':(Q(-1),Q(1))})=={'interval':['0','0'],'term_records':[]}
    b=Budget();p={};b.add(p,(1,),Q(2));b.add(p,(1,),Q(-2));assert p=={}
    names=['w4','w5','y4','y5']
    q,r=divide_monic({(3,0,0,0):Q(1),(0,3,0,0):Q(-1)},names,Budget())
    assert q=={(2,0,0,0):Q(1),(1,1,0,0):Q(1),(0,2,0,0):Q(1)} and r=={}
    q,r=divide_monic({(0,0,0,0):Q(3,7)},names,Budget())
    assert q=={} and r=={(0,0,0,0):Q(3,7)}
    assert transport({(1,0,1,0):Q(2),(1,0,0,1):Q(-2)},names,'y4','y5',Budget())=={}
    assert evaluate([{'coefficient':'-1/2','exponents':[2]}],['x'],{'x':(Q(-3),Q(2))})['interval']==['-9/2','0']
    return {'execution_status':'PASS','synthetic_controls':9,'scientific_evaluations':0}


def main():
    assert __debug__,'python -O unsupported'
    ap=argparse.ArgumentParser();ap.add_argument('phase',choices=['symbolic','intervals','controls'])
    ap.add_argument('--output',type=Path,required=True);ap.add_argument('--check',action='store_true');a=ap.parse_args()
    if not a.check:
        assert not a.output.exists(),'exclusive first output already exists'
    value={'symbolic':construct,'intervals':intervals,'controls':controls}[a.phase]()
    payload=encode(value)
    if a.check:
        assert a.output.read_bytes()==payload,('record mismatch',str(a.output))
    else:
        with a.output.open('xb') as f:f.write(payload)
    print(json.dumps({'phase':a.phase,'execution_status':value['execution_status'],
                      'mode':'check' if a.check else 'first_run',
                      'record_sha256':hashlib.sha256(payload).hexdigest()},sort_keys=True))
    raise SystemExit(0 if value['execution_status']=='PASS' else 2)


if __name__=='__main__':main()
