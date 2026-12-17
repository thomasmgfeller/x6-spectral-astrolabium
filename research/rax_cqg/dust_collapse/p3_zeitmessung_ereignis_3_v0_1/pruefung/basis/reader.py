# SPDX-License-Identifier: Apache-2.0
"""Entscheidung nur aus den neun Anzeigen und ihren Auflösungen, ohne Fallkennung."""
from fractions import Fraction as Q
from functools import lru_cache
from pathlib import Path
import json
HERE=Path(__file__).resolve().parent
@lru_cache(None)
def table():
    src=json.loads((HERE/'intervalle.json').read_text())
    index={}
    for r in src.values():
        key=(r['w4_digits'],r['P22_digits'],tuple(map(Q,r['measurements'])))
        assert key not in index
        index[key]=tuple(r['D'])
    return index

def answer(force,w4,d4,d22):
    """Anzeigen als Dezimalstrings. Nur im dokumentierten Suchgebiet gültig."""
    key=(d4,d22,tuple(map(Q,[*force,w4])))
    lim=table().get(key)
    if lim is None:return 'OPEN'
    if lim[0]>0:return '+'
    if lim[1]<0:return '-'
    if d4==9:return 'W4'
    if d22==13:return 'P22'
    return 'OPEN'
if __name__=='__main__':
    import sys
    if len(sys.argv)!=12:raise SystemExit('reader.py d4 d22 P15- P17- P20- P22- P15+ P17+ P20+ P22+ w4')
    print(answer(sys.argv[3:11],sys.argv[11],int(sys.argv[1]),int(sys.argv[2])))
