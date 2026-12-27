# SPDX-License-Identifier: Apache-2.0
from fractions import Fraction as Q
from pathlib import Path
from runpy import run_path
import sys, subprocess
assert __debug__
rows = subprocess.check_output([sys.executable,'-IBS','ziele.py']).decode().splitlines()
assert rows == Path('Ziele.txt').read_text().splitlines()
predict = run_path('modell.py')['prognose']
assert len(rows)==64
hits = {3:[0]*3,4:[0]*3}
sign = 0
for j,row in enumerate(rows):
    i,k,*data = row.split()
    k = int(k)
    assert (int(i),k)==(j//2,3+j%2)
    pred = predict(data[:4])
    target = list(map(Q,data[4:]))
    print(i,k,*pred)
    for h in range(3):
        hits[k][h] += pred[h]==target[h]
    if k==4:
        sign += pred[2]*target[2]<0
assert hits[3]==[32]*3 and hits[4][:2]==[0,0]
print('hits Y5 Y6 q:',hits,'quartic opposite signs:',sign)
print('PASS N108 conditional only | astronomical prediction NOT_RUN')
