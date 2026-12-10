"""Complete comparison of the separately sealed records. No new polynomial evaluations."""
from fractions import Fraction as Q
from pathlib import Path
import hashlib,json,sys
from collections import Counter

FAMS=['N25','N26']
D=Path('Arbeit')
def read(name):return json.loads(Path(name).read_bytes())
def full(a,b):
    assert json.dumps(a,sort_keys=True,allow_nan=False)==json.dumps(b,sort_keys=True,allow_nan=False)
def pair(i):
    assert type(i) is list and len(i)==2 and all(type(t) is str for t in i)
    a,b=map(Q,i)
    assert a<=b and i==[f'{t.numerator}/{t.denominator}' for t in (a,b)]
    return a,b
def sign(i):
    a,b=pair(i)
    if a>0:return 'POS'
    if b<0:return 'NEG'
    if a==b:return 'ZERO'
    return 'BOTH' if a<0<b else 'TOUCH'
def compare(phase):
    data=read('eingang/Daten.json')['families']
    report={}
    cnt=Counter()
    for f in FAMS:
        S=read(D/f'Faktor_{f}.json')
        X=data[f]
        A=read(D/f'H_{phase}_{f}.json')
        B=read(D/f'U_{phase}_{f}.json')
        full(A,B)
        assert A['family']==S['family']==f and A['ref']==X['ref']==S['ref'] and A['status']=='PASS'
        assert len(X['terms'])==48 and X['names']==S['names'] and Q(S['gamma'])
        fs=S['factors']; k=len(fs)
        assert k>0
        info={'ref':X['ref'],'k':k,'gamma':S['gamma']}
        report[f]=info
        if phase=='symbol':
            for key in ('names','gamma','factors'):full(A[key],S[key])
            full(A['terms'],X['terms'])
            assert A['products'][-1]['terms']==X['terms']
            assert [(v['j'],v['power']) for v in A['products']]==[(j,n) for j,t in enumerate(fs) for n in range(1,t['m']+1)]
            info['term_counts']=[len(t['terms']) for t in fs]
            info['intermediate_sizes']=[len(v['terms']) for v in A['products']]
            cnt['final_coefficients']+=len(A['terms'])
            cnt['intermediate_coefficients']+=sum(info['intermediate_sizes'])
            cnt['factor_coefficients']+=sum(info['term_counts'])
            cnt['multiplications']+=len(A['products'])
            cnt['distinct_factors_by_family']+=k
            continue
        assert phase=='interval'
        assert len(A['cases'])==len(X['cases'])==16
        info['cases']=[]
        info['factor_signs']=[Counter() for j in range(k)]
        for c,t in zip(A['cases'],X['cases'],strict=True):
            for key in ('id','state_hash','old'):full(c[key],t[key])
            assert sign(c['old'])=='BOTH' and c['start']==[S['gamma']]*2
            cnt['interval_fields']+=1
            assert len(c['factors'])==k
            zeros=[]; signs=[]; exact=[]
            for j,(r,p) in enumerate(zip(c['factors'],fs,strict=True)):
                assert r['j']==j and r['m']==p['m'] and r['m']>0
                assert len(r['terms'])==len(p['terms'])>0
                cnt['factor_evaluations']+=1
                for idx,(m,(e,v)) in enumerate(zip(r['terms'],p['terms'],strict=True)):
                    assert m['index']==idx and m['coef']==v
                    steps=m['powers']
                    assert [(w['i'],w['n']) for w in steps]==[(i,n) for i,n in enumerate(e) if n]
                    for w in steps:
                        assert w['base']==t['box'][w['i']]
                        for key in ('base','pow','prod'):pair(w[key])
                    assert m['value']==(steps[-1]['prod'] if steps else [v,v])
                    pair(m['value']);pair(m['sum'])
                    cnt['interval_fields']+=2+3*len(steps)
                    cnt['term_records']+=1;cnt['variable_powers']+=len(steps)
                assert r['range']==r['terms'][-1]['sum']
                sig=sign(r['range']);signs.append(sig);info['factor_signs'][j][sig]+=1
                if sig not in ('POS','NEG'):zeros.append(j)
                if sig=='ZERO':exact.append(j)
                pair(r['pow']);pair(r['prod'])
                cnt['interval_fields']+=3
            assert c['zero']==zeros and c['result']==c['factors'][-1]['prod']
            sig=sign(c['result'])
            assert (sig not in ('POS','NEG'))==bool(zeros) and (sig=='ZERO')==bool(exact)
            verdict='ZERO_WITNESS' if exact else ('OPEN' if zeros else 'RANK_6')
            assert verdict==c['verdict']
            lo,hi=pair(c['result']);a,b=pair(c['old'])
            assert not (hi<a or b<lo), 'disjoint enclosures'
            inside=a<lo and hi<b
            cnt['strictly_inside_old']+=int(inside)
            cnt['interval_fields']+=1
            cnt['product_chains']+=1;cnt[verdict]+=1
            info['cases'].append(dict(id=c['id'],state_hash=c['state_hash'],verdict=verdict,
              rank='6' if verdict=='RANK_6' else 'OPEN',signs=signs,zero=zeros,product_sign=sig,
              strict_inside_old=inside,result=c['result'],old=c['old']))
    if phase=='interval':
        assert cnt['product_chains']==32 and cnt['factor_evaluations']==16*sum(r['k'] for r in report.values())
        cnt['endpoints']=2*cnt['interval_fields']
        cnt['rank_open']=32-cnt['RANK_6']
        for k in ('RANK_6','OPEN','ZERO_WITNESS'):cnt[k]+=0
    return dict(status='PASS',phase=phase,families=report,counts=dict(cnt),differences=0)
if __name__=='__main__':
    assert __debug__
    print(json.dumps(compare(sys.argv[1]),sort_keys=True,ensure_ascii=False,separators=(',',':')))
