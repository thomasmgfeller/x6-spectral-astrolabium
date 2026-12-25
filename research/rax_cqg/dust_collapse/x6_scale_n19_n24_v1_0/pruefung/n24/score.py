# SPDX-License-Identifier: Apache-2.0
import json,sys
from pathlib import Path
from fractions import Fraction
def report(pred,targets):
    ref={(k,t):(10**15-r,a) for k,m,t,r,a in targets}
    assert len(ref)==len(targets)==99
    assert len(pred)==len({tuple(row[:4]) for row in pred})==792
    vacuum={k for k,m,t,r,a in targets if m==0}
    assert len(vacuum)==1
    print('digits model time hits_path hits_acc max_path_pct max_acc_pct (ceil to 0.00001 percentage point)')
    def ceilpct(x):
        return f'{-(-x*10**7//1)/10**5:.5f}'
    for d in (9,5):
        for model in 'GPKY':
            good={k for k,t in ref if k not in vacuum}
            for t in (1,3,6):
                errors=[]
                for k,n,u,b,s,a in pred:
                    if (n,u,b)!=(d,t,model):continue
                    x,y=ref[k,t]
                    if k in vacuum:
                        assert s==a==x==y==0
                        continue
                    assert x>0 and y>0
                    e=(Fraction(abs(s-x),x),Fraction(abs(a-y),y))
                    errors.append(e)
                    if max(e)>Fraction(1,1000):good.discard(k)
                assert len(errors)==32
                cols=list(zip(*errors))
                print(d,model,t,*(sum(z<=Fraction(1,1000) for z in col) for col in cols),
                      *(ceilpct(max(col)) for col in cols))
            print(d,model,'all',len(good))
    print('PASS N24 | 32+1 cases | vacuum exact | classical controls only | P3 HOLD')
if __name__=='__main__':
    report(*(json.loads(Path(p).read_text()) for p in sys.argv[1:]))
