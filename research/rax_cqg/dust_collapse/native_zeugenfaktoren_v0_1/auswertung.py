"""Descriptive comparison of stored, separately certified enclosures. No polynomial evaluation."""
from pathlib import Path
import json,hashlib
from fractions import Fraction as Q
from decimal import Decimal, localcontext
from collections import Counter

def read(p):return json.loads(Path(p).read_text())
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def ratio(v):return f'{v.numerator}/{v.denominator}'
def width(x):return Q(x[1])-Q(x[0])
def display(x,prec=5):
    with localcontext() as ctx:
        ctx.prec=prec+4
        v=Q(x)
        if not v:return '0'
        return format(Decimal(v.numerator)/Decimal(v.denominator),f'.{prec-1}E')
def extract():
    S=read('Arbeit/Vergleich_symbol.json')
    R=read('Arbeit/Vergleich_interval.json')
    assert S['status']==R['status']=='PASS' and S['differences']==R['differences']==0
    rows=[]; gains=[]; examples=[]
    for f in ('N25','N26'):
        F=read('Arbeit/Faktor_'+f+'.json')
        I=read('Arbeit/H_interval_'+f+'.json')
        expected=[{'y8 y9':9,'y7 y9':-32,'y7 y8':23,'y11 y9':23,'y11 y8':-32,'y11 y7':9},
            {'y6':-1,'y5':1},{'y14':-1,'y10':1},{'y13':-1,'y12':1},{'W':1}]
        actual=[]
        for fac in F['factors']:
            d={}
            assert fac['m']==1
            for e,c in fac['terms']:
                assert all(x in (0,1) for x in e)
                names=' '.join(x for x,n in zip(F['names'],e,strict=True) if n)
                assert names not in d
                d[names]=Q(c)
            actual.append(d)
        assert actual==expected and Q(F['gamma'])=={'N25':-41472,'N26':-131072}[f]
        for c,t in zip(R['families'][f]['cases'],I['cases'],strict=True):
            assert c['id']==t['id'] and c['result']==t['result'] and c['old']==t['old']
            assert c['zero']==[1] and c['signs']==['NEG','BOTH','POS','POS','POS'] and c['product_sign']=='BOTH'
            assert c['rank']=='OPEN' and c['strict_inside_old']
            gain=width(c['old'])/width(c['result'])
            assert gain>1
            gains.append(gain)
            rows.append({'id':c['id'],'state':c['state_hash'],'ranges':[a['range'] for a in t['factors']],
               'before':c['old'],'after':c['result'],'width_old_over_new':ratio(gain),'zero_containing_factor_indices':c['zero'],'rank':c['rank']})
    assert len(rows)==32
    return {'schema':'CST-DUST-witness-factors/1','execution':'PASS','counts':R['counts'],'symbolic':S['counts'],
      'ordered_factors':['Q','y5-y6','y10-y14','y12-y13','W'],'signs':['NEG','BOTH','POS','POS','POS'],
      'gamma':{'N25':-41472,'N26':-131072},'both_families_all_multiplicities':1,
      'post_comparison_description':{'min_ratio':ratio(min(gains)),'max_ratio':ratio(max(gains)),
            'min_case':rows[gains.index(min(gains))]['id'],'max_case':rows[gains.index(max(gains))]['id']},
      'rows':rows,'gates':dict(P3='HOLD',pilot_radii='8 NOT_RUN',checkpoints='60 NOT_RUN',
        physical_boundary_impulse='NOT_DERIVED',matter_transfer='NOT_DERIVED',retarded_dynamics='NOT_DERIVED',
        common_preparation='NOT_PROVED',common_image_overlap='NOT_PROVED'),
      'seals':{str(p):sha(p) for p in sorted(Path('Siegel').glob('*.json'))}}
if __name__=='__main__':
    import sys
    v=extract()
    z=(json.dumps(v,ensure_ascii=False,indent=2,sort_keys=True)+'\n').encode()
    target=Path('Ergebnisse.json')
    if sys.argv[1:]==['--write']:
        with target.open('xb') as fp:fp.write(z)
    assert target.read_bytes()==z
    print('PASS',sha(target))
    for k,v in v['post_comparison_description'].items():
        print(k,v if 'case' in k else display(v,12))
