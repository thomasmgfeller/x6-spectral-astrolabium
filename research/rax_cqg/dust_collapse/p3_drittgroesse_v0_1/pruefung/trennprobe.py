# SPDX-License-Identifier: Apache-2.0
"""Zusatzprobe nach der Schwellenbestimmung. Die Wahl von −0,09 ist explorativ."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from fractions import Fraction as Q
import hashlib
import json
from ursprung import ROOT,archive
from versuch import newton
from antwort import S

def test():
    for line in (ROOT/'SHA256SUMS').read_text().splitlines():
        h,k=line.split('  ',1)
        assert hashlib.sha256((ROOT/k).read_bytes()).hexdigest()==h
    control=json.loads((ROOT/'Pruefung.json').read_bytes())
    pulses=json.loads((ROOT/'Impulse.json').read_bytes())
    delta=Q(-9,100)
    assert Q(control['switches']['26'][1])<delta<Q(control['switches']['25'][0])
    with archive() as (_,_,_,_,_,r,_,_,box):
        predictions={}
        for n in (25,26):
            k=control['keys'][str(n)]
            h=box.Box(*pulses[k]['h'][0])
            w=box.Box(*control['checks'][k]['contrast'])
            predictions[n]=w-S*delta/h
        assert predictions[25].h < -Q('0.000040') and predictions[26].l > Q('0.000061')
        for n,z in predictions.items():
            q=r.Case(n)
            _,J,_=q.action(q.x[:2*n],False)
            F=[-sum(J[i:11]) for i in (8,9,10)]
            F[0]+=delta
            G=[-S*J[n+i]for i in (8,9,10)]
            x,rad,info=newton(q,r,F,G)
            obs=x[n+9]-x[n+8]
            assert z.l<=obs-2*rad and obs+2*rad<=z.h
            print('PASS N'+str(n),r.dec(obs,21),'Radius',str(2*rad),'q <=',info['contraction'])
if __name__=='__main__':
    if not __debug__:raise ValueError('Ohne -O starten')
    test()
