# SPDX-License-Identifier: Apache-2.0
"""N118. Locked decision rule and separate integration."""
from collections import Counter,defaultdict
from pathlib import Path
from runpy import run_path

assert __debug__
base = Path(__file__).resolve().parent
targets = run_path(str(base/'ziele.py'))
predict = run_path(str(base/'modell.py'))['prognose']

stats = defaultdict(Counter)
columns = ('cases','inside','positive','negative','abstain','wrong','q=lo','q=hi','lo=0','hi=0','q=0')
def evaluate(case):
    s,delta,C,power,sign,errors = case
    data,q = targets['trial'](*case)
    lo,hi,direction = predict(*data,s,delta)
    assert lo<=hi and direction == int(lo>0)-int(hi<0)
    return q,lo,hi,direction

seen = set()
for case in targets['cases']():
    assert case not in seen
    seen.add(case)
    s,delta,C,power,sign,errors = case
    q,lo,hi,d = evaluate(case)
    values = (1,lo<=q<=hi,d>0,d<0,d==0,d*q<=0 and d!=0,q==lo,q==hi,lo==0,hi==0,q==0)
    for key in ((s,delta,power),'total'):
        stats[key].update(dict(zip(columns,values)))

print('s delta degree |',' '.join(columns))
for key,row in stats.items():
    if key!='total':
        print(*key,'|',*(row[j] for j in columns))
total = stats['total']
print('total |',*(total[j] for j in columns))
assert len(seen)==total['cases']==total['inside']==540
assert total['wrong']==0 and all(total[j]>0 for j in ('positive','negative','abstain','q=lo','q=hi'))
misses = 0
for case in targets['outside']():
    q,lo,hi,d = evaluate(case)
    print('outside | coefficient',case[4], '| q lo hi direction',q,lo,hi,d)
    misses += int(not lo<=q<=hi)
assert misses>=1
print('PASS N118 | conditional intervals only | outside misses',misses,'| autonomous NOT_RUN')
