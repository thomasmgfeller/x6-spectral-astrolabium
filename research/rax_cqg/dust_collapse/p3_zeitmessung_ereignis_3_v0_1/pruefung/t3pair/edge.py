# SPDX-License-Identifier: Apache-2.0
"""Zwei Gegenpaare für die feinste kombinierte Messung."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from tight import J,Y
from t3 import *
def precise(n,sign):
    v=target(n,0)
    v[0]+=sign*Q('4e-18')
    v[7]=Q(Y[n],10**30)
    return v
def run():
    result={}
    for n in (25,26):
        a,b=[prove((n,s),J,precise,'2.5e-21','9.7e-16') for s in (-1,1)]
        assert a['w4_12']==b['w4_12'] and a['exact_five'][1:]==b['exact_five'][1:]
        assert Q(b['exact_five'][0])-Q(a['exact_five'][0])==Q('8e-18')
        for s,r in zip(('-','+'),(a,b)):result['V'+str(n)+s]=r
    return result
if __name__=='__main__':
    if not __debug__:raise SystemExit("Optimierung deaktivieren.")
    data=run()
    print([(k,d["D_center"],d["exact_five"])for k,d in data.items()])
    out=HERE/'edge.json'
    if '--generate' in sys.argv:out.write_text(raw(data))
    else:assert raw(data).encode()==out.read_bytes()
    print("PASS 4 histories, 16 equilibria, finest passive protocol")
