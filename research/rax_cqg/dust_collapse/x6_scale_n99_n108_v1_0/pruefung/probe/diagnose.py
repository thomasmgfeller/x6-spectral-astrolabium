# SPDX-License-Identifier: Apache-2.0
"""Exploratory normalization check, separate from the frozen model."""
from fractions import Fraction as Q
from pathlib import Path

flagged = 0
for row,pred in zip(Path('Ziele.txt').read_text().splitlines(),Path('Lauf.txt').read_text().splitlines(),strict=False):
    i,k,*data = row.split()
    a,b,c,d = map(Q,data[:4])
    residual = 1-(4*a-6*b+4*c-d)
    assert (residual>0 if k=='4' else residual==0)
    if residual:
        flagged+=1
        assert Q(data[4])-Q(pred.split()[2])==residual
        assert Q(data[5])-Q(pred.split()[3])==5*residual
        if Q(data[6])*Q(pred.split()[4])<0:
            print('opposite q sign at i =',i,'estimated',pred.split()[4],'actual',data[6])
assert flagged==32
print('PASS exploratory | 32 flagged by intercept | residual ratio 1:5')
