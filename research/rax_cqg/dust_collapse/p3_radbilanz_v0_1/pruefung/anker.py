# SPDX-License-Identifier: Apache-2.0
"""Zusätzliche Rechnung mit konstantem H und der freien Kontaktstruktur."""
from pathlib import Path
import sys,json
sys.path.insert(0,str(Path(__file__).resolve().parent))
from lesung import wheel,ONE,B,I,require

def anker(C,M):
    require(C.a>0 and M.a>0,'Kein Anker')
    return (M/(2*C)).b

def minimum(u,M):
    lo=((M-ONE/10**12)/(8*I(u,u))).a
    require(lo>0,'Keine positive Schranke')
    return lo

def stream(values):
    out=[]
    for i,taps in enumerate(values):
        C,M,T=wheel(taps,ONE/131072)
        if not i:u=anker(C,M)
        floor=minimum(u,M)
        require(C.b>=floor,'Leere Kontaktmenge')
        out.append([u,floor])
    return out

if __name__=='__main__':
    for line in sys.stdin:
        print(json.dumps(stream(json.loads(line))))
