# SPDX-License-Identifier: Apache-2.0
"""Exportiert ausschliesslich die Struktur beider möglichen Ordnungen."""
from pathlib import Path
import sys,json
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'vorstudie/vorstudie/basis/old'))
from modell import K,Z,S,TAU,graph
if not __debug__:raise SystemExit()
def run():
    out=dict(K=K,Z=Z,s=str(S),tau=list(map(str,TAU)))
    for n in (25,26):
        E,G=graph(n)
        P={i for i,j in E if j==8}
        assert len(P)==19 and all(i in P for i,j,c in G if j in P)
        assert not P.intersection({8,9,10,n-1})
        out[str(n)]=[(i,j,str(c)) for i,j,c in G]
    return out
if __name__=='__main__':
    f=ROOT/'eichung/struktur.json'
    s=json.dumps(run(),sort_keys=True,separators=(',',':'))+'\n'
    if '--generate'in sys.argv:f.write_text(s)
    assert f.read_bytes()==s.encode()
    print('PASS zwei Ordnungen · 19 strikte Vorgänger')
