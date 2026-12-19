# SPDX-License-Identifier: Apache-2.0
"""Topologisch sortierte CSV über die echte Matrix-API ins ursprüngliche X6-Format zurücklesen."""
from pathlib import Path
import csv, json, sys
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'python_causets'))
import ordnungstest
import numpy as np

def run():
    _,C=ordnungstest._api(True)
    model=json.loads((ROOT/'python_causets/Modell.json').read_bytes())[0]
    for n in [25,26]:
        prefix=ROOT/'daten'/('N'+str(n))
        with open(str(prefix)+'_Index.csv',newline='') as f:
            index={int(a):int(b) for a,b in list(csv.reader(f))[1:]}
        assert set(index)==set(index.values())==set(range(n))
        F,L=[np.loadtxt(str(prefix)+'_'+k+'.csv',delimiter=',',dtype=int) for k in ['C','L']]
        assert F.shape==L.shape==(n,n)
        assert all(np.array_equal(a,np.triu(a,1)) and not ((a!=0)&(a!=1)).any() for a in (F,L))
        graph=C.FromFutureMatrix(F.astype(bool))
        graph.link()
        nodes=[graph.find(i+1) for i in range(n)]
        assert np.array_equal(graph.LinkFutureMatrix(nodes),L)
        assert np.array_equal(graph.FutureMatrix(nodes),F)
        old=set(map(tuple,model[str(n)]['E']))
        restored={(index[i],index[j]) for i,a in enumerate(nodes) for j,b in enumerate(nodes) if a<b}
        assert restored==old
        print('PASS | CSV → Python-causets → Archiv',n,len(old),int(L.sum()))

if __name__=='__main__':
    run()
