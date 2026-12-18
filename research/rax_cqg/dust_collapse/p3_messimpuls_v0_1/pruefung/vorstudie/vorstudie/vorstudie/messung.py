# SPDX-License-Identifier: Apache-2.0
"""Messprotokoll, Zustandskennung und getrennte Ablesung."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from feder import *
import auslesen as a
def quant(x):
    j=round(Q(x.mid()*N,B))
    assert (j-1)*B<=x.a*N<=x.b*N<=(j+1)*B
    return j
def contains(x,y):
    assert x.a<=y.a<=y.b<=x.b,(x,y)
def measure(prev,record,fields,exposure):
    # Keine Zielzeit oder Zielgrösse an den Messleser geben.
    n=record['n']
    r=dict(n=n,vorher=prev[-1]['id']if prev else None,winkel=list(map(quant,record['J'])),
           tempo=list(map(quant,record['P'])),rad=list(map(quant,record['T'])))
    if n<10:r['feld']=quant(fields)
    r['id']=h.a.seal([exposure,enc(record,72),r])
    return prev+[r]
def check(v,r):
    contains(v['A'],r['S']);contains(v['B'],r['S']);contains(v['RadAktiv'],r['Aktiv'])
def finish(obs,save,record,t10):
    pred=a.predict(*obs,save)
    check(pred,record)
    target=quant(t10)
    v=a.compare_target(obs[1],pred,target)
    return pred,target,v
def compact(x):
    return round(Q(x.mid()*10**11,B))
