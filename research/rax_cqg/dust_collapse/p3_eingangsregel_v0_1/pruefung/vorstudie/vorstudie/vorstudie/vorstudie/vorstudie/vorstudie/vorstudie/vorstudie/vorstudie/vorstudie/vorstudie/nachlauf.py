# SPDX-License-Identifier: Apache-2.0
"""Getrennte Ausführung jedes Feldschritts ohne Zugriff auf spätere Vorlagen."""
from pathlib import Path
import json,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from schritt import *
if __name__=='__main__':
    for line in sys.stdin:
        q=json.loads(line)
        assert set(q)=={'vorgaenger','letzte_zeit','rand','k','H','S','fluss','endlast','antrieb'}
        B=lambda k:Box.grid(*q[k])
        pre=[(Box.grid(*v),n,h)for v,n,h in q['vorgaenger']]
        _,r=next_cell(B('letzte_zeit'),B('rand'),pre,B('k'),B('H'),B('S'),Q(q['fluss']),B('endlast'),Q(q['antrieb']))
        print(json.dumps(r,sort_keys=True,separators=(',',':')),flush=True)
