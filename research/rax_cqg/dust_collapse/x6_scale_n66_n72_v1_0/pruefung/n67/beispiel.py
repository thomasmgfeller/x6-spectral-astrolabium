# SPDX-License-Identifier: Apache-2.0
from fractions import Fraction as F
from runpy import run_path
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from hashlib import sha256
source=Path(__file__).with_name('n62.py')
print('N62 SHA-256',sha256(source.read_bytes()).hexdigest())
with redirect_stdout(StringIO()):
    one=run_path(str(source))['one']
a,r=one(1,F(6,5))
print('r=1/4 s=3/10',a,sorted(r.items()))
assert a==[2,3,1,2,1,1,1,0]
print('PASS | exploratory | layer 10 reached | 11 empty')
