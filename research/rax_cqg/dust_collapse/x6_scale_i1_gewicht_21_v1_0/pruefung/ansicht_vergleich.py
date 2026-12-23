# SPDX-License-Identifier: Apache-2.0
"""Optionaler Abgleich von JavaScript und Python mit Node.js."""
import sys,json,subprocess
from pathlib import Path
from fractions import Fraction as Q
if not __debug__:raise SystemExit('Ohne -O starten.')
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))
from ort21 import lese
def q(pair):return Q(int(pair[0]),int(pair[1]))
result=json.loads(subprocess.check_output(['node',str(ROOT/'ansicht_test.cjs')]))
assert len(result)==216
maxi=0
for s,row,js in result:
    a=lese({int(i):q(v) for i,v in row['t'].items()},*map(q,row['a']),s)
    for k,v in zip(('t21','w21','z','v18','t18','u','det'),js,strict=True):
        maxi=max(maxi,abs(Q(int(v),10**90)-a[k]))
print('Grösster Abstand',float(maxi))
assert maxi<Q('1e-55')
print('PASS | JavaScript und Python, 216 Eingaben, 1512 Rechenwerte.')
