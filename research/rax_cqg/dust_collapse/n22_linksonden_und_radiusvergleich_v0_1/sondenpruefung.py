"""Uhrgesteuerte Nachprüfung auf den im Zeitvergleich gefundenen Kanälen."""
import json
from fractions import Fraction as F
from uhrtest import (add, field_check, intervals, mul, plus, ranges, read, records,
                     sign, sq, sub, wrap)

def coefficient(order,i,j):
    if (i,j) not in order:
        return 0
    count=sum((i,k) in order and (k,j) in order for k in range(23))
    return (1,-9,16,-8,0)[min(4,count)]

def density_change(t,clocks,old,past,future,j):
    new=old|{(i,22) for i in past}|{(22,k) for k in future}
    y=add(clocks[3],mul(t,sub(clocks[7],clocks[3])))
    terms=[mul(wrap(coefficient(new,22,j)),sq(sub(clocks[j],y)))]
    for i in range(22):
        difference=coefficient(new,i,j)-coefficient(old,i,j)
        if difference:
            terms.append(mul(wrap(difference),sq(sub(clocks[j],clocks[i]))))
    return plus(terms)

def main():
    pair=read('Vergleichspaar.json')
    coord=[tuple(map(F,p)) for p in read('Ortskoordinaten.json')]
    rel=set(map(tuple,pair['relation']))
    stages={}
    for prep in ('heavy','light'):
        f=pair[prep]
        cl=ranges(f['normalized_clocks'])
        raw=ranges(f['clock_box'])
        w=ranges(f['weight_box'])
        spheres=[(F(s['zentrum_z']),F(s['radius_bei_halb'])) for s in read('Kugelzeuge.json')['faelle'] if s['praeparation']==prep]
        rows=[]
        for e in [(17,21),(20,21)]:
            t=add(cl[e[0]],wrap(F(7,1024)))
            eligible=lambda u:intervals(wrap(u),cl,f['zero_in_window'],f['positive_in_window'])
            assert eligible(F(5,16))[1] < t[0] <= t[1] < eligible(F(3,8))[0]
            seen=records(t,[e],coord,cl,spheres)
            assert seen['p_minus']==['0','1']
            witness=field_check(e,t,coord,cl,raw,w,rel)
            assert witness['status']=='EXCLUDED_EMPTY_FIXED_FIELDS'
            assert w[21][0]>0 and 21 in witness['future']
            dd=density_change(t,raw,rel,witness['past'],witness['future'],21)
            assert sign(dd)
            rows.append({'edge':e,'clock_box':list(map(str,t)),'P_minus_on_selected_link':seen['p_minus'],
                         'causal_and_clock_check':witness,'old_D21_change':list(map(str,dd))})
        stages[prep]=rows
    return {'delay_after_link_start':'7/1024','status':'exploratory, selected links, flat geometric side-bit test',
            'single_source_on_new_clock_fixed_old_fields':'EXCLUDED_BY_D21','preparations':stages}

if __name__=='__main__':
    print(json.dumps(main(),indent=2,ensure_ascii=False))
