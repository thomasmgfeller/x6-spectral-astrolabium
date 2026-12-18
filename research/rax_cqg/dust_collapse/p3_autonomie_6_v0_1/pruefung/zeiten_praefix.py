# SPDX-License-Identifier: Apache-2.0
"""Kontrollweg für die neuen weiten Zeitquader ohne Import des Originalcodes."""
import sys, json
from pathlib import Path
if not __debug__: raise RuntimeError('Ohne -O starten.')
base=Path(__file__).resolve().parent
sys.path.insert(0,str(base))
import zeiten
def main():
    data,tau,_=zeiten.lese(base/'X6_Anfangsreaktionen_Pruefpaket.zip')
    graph={n:zeiten.graph(n,data)for n in (25,26)}
    for n in graph:zeiten.struktur(n,*graph[n])
    assert all(graph[25][j][i]==graph[26][j][i]
               for j in (0,1) for i in (*zeiten.INNER,3,16,18,19,21))
    P,F,_=graph[25]
    keys={(g,k) for g,b in [('G',6),('H',32)] for k in range(-b,b+1) if k}
    count=0
    for row in json.loads((base/'Praefix.json').read_bytes()):
        g,k=row['g'],row['k']
        keys.remove((g,k))
        assert row['W']==[0,4096]
        v,rr=zeiten.vorlauf(g,k,tau[g][str(k)],P,F)
        zeiten.grob(v,rr,P,F)
        for n in (25,26):
            count+=zeiten.zelle(row,n,v,rr,*graph[n][:2])
    assert not keys
    print('PASS | 152 weite Zeitquader ohne Originalcode,',count,'Teilintervalle.')
if __name__=='__main__':main()
