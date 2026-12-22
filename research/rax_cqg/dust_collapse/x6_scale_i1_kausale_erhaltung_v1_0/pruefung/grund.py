# SPDX-License-Identifier: Apache-2.0
"""Zwei mögliche Ausgangsregeln vor der Teilung. Gesamte Parameterbereiche."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent/'ref'/'ref'/'ref'/'ref'/'ref'))
from boxen import aufbau15
from vergleich import differenz
from ordnung import Q
if not __debug__:raise SystemExit('Ohne -O ausführen.')

def main():
    for m in 'LBU':
        alt,neu=(aufbau15(m,1,z) for z in ((),(11,13)))
        assert alt[-1]==neu[-1]=='OK'
        assert neu[6]==alt[6]|{(11,25),(13,25)}
        x,y,t=differenz(alt,neu)
        assert Q(183)<t.l<=t.h<Q(188)
        def raus(v):
            return (v.l*10**4//1,-(-v.h*10**4//1))
        print(m,'| Paarregel minus Grundform. w16 und w19 in 1e-13, t3 in 1e-16',raus(x),raus(y),raus(t))
        assert Q('1.57')<x.l<=x.h<Q('1.67')
        assert Q('.035')<y.l<=y.h<Q('.038')
    print('PASS | Gleiche frühe Eingaben. Beide N26-Einzelabschlüsse in allen drei Bereichen zulässig.')
if __name__=='__main__':main()
