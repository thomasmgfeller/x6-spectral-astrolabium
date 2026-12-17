# SPDX-License-Identifier: Apache-2.0
"""Prüfplan. Gemeinsames Raster an beiden Lasten."""
from fractions import Fraction as Q
L0=2**56
BASIS=(L0,L0)
A=(L0,5*2**50)
B=(2*L0,5*2**51)
C=(3*L0,15*2**50)
def name(p):
    return {BASIS:'Basis',A:'A',B:'B',C:'C'}.get(p,code(p))
def code(p):return str(p[0])+'_'+str(p[1])
def plan():
    # Kontrollen und Vergleichspaare sind fest, die feinere Suche ist explorativ.
    grid={}
    def add(a,b,kind):grid.setdefault((int(a),int(b)),kind)
    for i in range(50,63):add(2**i,2**i,'gleich')
    for i in range(50,63,2):
        for j in range(50,63,2):add(2**i,2**j,'Raster')
    for i in (53,55,57,59):
        add(2**i,L0,'einzeln');add(L0,2**i,'einzeln')
    for j in [Q(1,2),1,2]:
        for q in [8,10,11,12,'12.5','12.6','12.7','12.8',13,14,16]:
            add(L0*j,round(L0*j/Q(q)),'Verhältnis')
    for j in [Q(1,4),Q(3,4),Q(3,2),Q(5,2),Q(11,4),3,4,8,16]:
        add(L0*j,L0*j*Q(5,64),'Skala')
    add(2**57,2**55,"Ergänzung")
    return grid
def settings(w):
    assert w in (2042,2054)
    return list(plan())
if __name__=='__main__':print(len(plan()))
