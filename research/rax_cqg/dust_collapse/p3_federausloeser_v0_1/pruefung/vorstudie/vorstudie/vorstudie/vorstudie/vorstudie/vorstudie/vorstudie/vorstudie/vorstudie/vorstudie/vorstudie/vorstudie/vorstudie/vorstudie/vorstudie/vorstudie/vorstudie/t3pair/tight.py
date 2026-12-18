# SPDX-License-Identifier: Apache-2.0
"""Sogar bei vorgegebenem P22 an beiden Messstellungen."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from t3 import *
J=(0,3,7,8,9)
Y={25:-24913499990969711202807,26:-27027199992998589170798}
def precise(n,sign):
    v=target(n,0)
    v[0]+=sign*Q("0.15e-13")
    v[7]=Q(Y[n],10**30)
    return v
def run():
    result={}
    for n in (25,26):
        a,b=[prove((n,s),J,precise,'9.78e-18','9.74e-16') for s in (-1,1)]
        assert a['w4_12']==b['w4_12']
        assert a['exact_five'][1:]==b['exact_five'][1:]
        assert a['exact_five'][0]!=b['exact_five'][0]
        for s,r in zip(('-','+'),(a,b)):
            result['U'+str(n)+s]=r
    return result
if __name__=='__main__':
    if not __debug__:raise SystemExit("Optimierung deaktivieren.")
    data=run()
    print([(k,d["D_center"],d["exact_five"])for k,d in data.items()])
    out=HERE/'tight.json'
    if '--generate' in sys.argv:out.write_text(raw(data))
    else:assert raw(data).encode()==out.read_bytes()
    print("PASS 4 histories, 16 equilibria, t3 and P22 fixed")
