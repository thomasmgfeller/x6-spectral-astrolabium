# SPDX-License-Identifier: Apache-2.0
"""Normiertes Verlustfrei-Beispiel zur zweiten Geburt. Einheitsmassen, Start in Ruhe."""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import json

def run(kette):
    if not __debug__:
        raise RuntimeError('Ohne -O prüfen.')
    v=kette['Varianten']
    A=list(map(Q,v['z1']['G11']))
    B=list(map(Q,v['z2+3,4']['G22']))
    C=list(map(Q,v['z2+3,4']['G12']))
    assert 0<A[0]<=A[1] and 0<B[0]<=B[1] and C[0]<=C[1]<0
    def fmt(pair):
        a,b=pair
        assert a<=b
        return [str(y) for y in (a,b)]
    data={}
    for i,j in product((1,2),repeat=2):
        u,w=Q(i,64),Q(j,64)
        e1=[u*u*a/2 for a in A]
        w2=[w*w*b/2+u*w*c for b,c in zip(B,C)]
        e2=[a+b for a,b in zip(e1,w2)]
        assert min(e1+e2)>0 and max(e1+e2)<Q('2.41065126')
        assert (w2[1]<0 if (i,j)==(2,1) else w2[0]>0)
        if (i,j)==(2,1):
            assert Q('-0.04180262')<w2[0]<=w2[1]<Q('-0.04180248')
        if (i,j)==(1,2):
            assert Q('2.41065084')<e2[0]
        else:
            assert e2[1]<Q('2.38')
        data[str(u)+' '+str(w)]={'E1':fmt(e1),'W2':fmt(w2),'E2':fmt(e2)}
    delta=[-c/(4*64**2) for c in reversed(C)]
    assert Q('0.09709458')<delta[0]<=delta[1]<Q('0.09709459')
    # Unabhängig von den Intervallgrenzen gilt die gemischte Differenz
    # für jeden Koeffizienten separat, also für den ganzen Ausdruck.
    for a,b,c in ((1,0,0),(0,1,0),(0,0,1)):
        def E(i,j):
            return Q(i*i*a+2*i*j*c+j*j*b,2*64**2)
        assert E(1,1)+E(2,2)-E(1,2)-E(2,1)==Q(c,64**2)
    return {'Verlustfrei':data,'Fehler_ohne_Mitteilung':fmt(delta)}

if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('daten',type=Path)
    args=p.parse_args()
    print(json.dumps(run(json.loads(args.daten.read_bytes())),indent=2))
