# SPDX-License-Identifier: Apache-2.0
"""I1.40 · Zusätzliche Kontrolle für lokale Zufallsausgaben."""
from fractions import Fraction as Q
from pathlib import Path
import json
if not __debug__: raise SystemExit("Prüfung benötigt Assertions")
p=Path(__file__).resolve().parents[1]
b=json.loads((p/'a36/bounds.json').read_text())
eps=Q('1e-11')
for s in ('25','26'):
    L,U=map(Q,b[s]['16'])
    assert 0 < eps < L < U and eps/L<Q('2.37e-5')
    assert L > 42000*eps
    # Half-distance lower bound even with 1e-11 error at each reference endpoint.
    assert L-eps > 42000*eps
    print('N'+s, 'Erfolg bei gleichverteiltem verdecktem eta <',eps/L,
          '| mittlerer Absolutfehler an zwei gleich wahrscheinlichen Enden >',L)
print('PASS I1.40 | Zufall unabhaengig vom verdeckten Versatz | P3 HOLD')
