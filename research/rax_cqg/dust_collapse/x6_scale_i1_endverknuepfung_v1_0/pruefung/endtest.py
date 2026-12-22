# SPDX-License-Identifier: Apache-2.0
"""Vollständiger Vergleich, je ein Prozess pro Modus."""
from pathlib import Path
import sys,json
sys.path.insert(0,str(Path(__file__).resolve().parent))
from boxen import aufbau15
import sekanten
from ordnung import IDEAL, varianten, Q, ROOT, alt, kopplung
from messung import AUSWAHL,messen
from vergleich import paare
from schwellen import rand
def kontrolliere(n):
    alle=list(varianten(n))
    gut=[a for a,d in alle if not set(d)&IDEAL]
    assert len(alle)==18 and len(gut)==7*(n-24)
    assert set(gut)==set(sekanten.varianten(n))
    E,c=alt(n)
    T=n-1
    for a in gut:
        col=sekanten.endgraph(n,a)[0][T]
        delta=kopplung(n,a)
        assert all(c.get(i,0)+delta.get(i,0)==col.get(i,0) for i in range(T))
        if n==26 and a in ((11,),(13,)):
            E2=E|{(a[0],T)}
            assert len(E2)==206
            parents={i for i,j in E2 if j==T and not any((i,k) in E2 and (k,T) in E2 for k in range(T))}
            assert parents=={23,24,a[0]}
    return gut
def test(typ):
    assert typ in ('L','B','U')
    data={}
    for n in (25,26):
        for add in kontrolliere(n):
            z=aufbau15(typ,2*n-51,add)
            status=z[-1]
            if n==26 and add in AUSWAHL:
                data[add]=z
                if add==((11,) if typ=='U' else (13,)):
                    rand(typ,z)
                    status='Schwelle'
                else:assert status=='OK'
            elif not add:assert status=='OK'
            elif 18 in add or 12 in add and 14 not in add:
                assert status=='t(8, 10)'
            else:assert status=='w10'
            print('PASS',typ,n,add,status,'q <',str((z[2]*10**6)//1+1)+'/1000000',flush=True)
    paare([data[k] for k in AUSWAHL])
    liste=[messen(typ,k,data[k]) for k in AUSWAHL]
    assert liste==[z for z in json.loads((ROOT/'Beispiele.json').read_bytes()) if z['Modus']==typ]
    print('PASS',typ,'21 Endvarianten, 4 direkte Kontrollen, 6 Differenzen, 1 Schwelle.')
if __name__=='__main__':
    test(sys.argv[1])
