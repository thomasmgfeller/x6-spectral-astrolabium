"""Two-port model reader. Input contains only the sum and difference records."""
import json
import sys
from pathlib import Path
from fractions import Fraction as F
from brueche import I

ERROR=F(1,65536)
LEVEL=F(1,8192)

def port_reader(packet):
    if set(packet)!={"Summe","Differenz"}:
        return None
    s,d=packet["Summe"],packet["Differenz"]
    if not isinstance(s,I) or not isinstance(d,I):
        return None
    labels=[]
    for sign in (1,-1):
        # Each leg has an independent additive absolute error <= ERROR.
        intensity=(s+sign*d)/2+I(-ERROR,ERROR)
        if intensity.h<0:
            return None
        if intensity.l>LEVEL:
            labels.append("detektiert")
        elif intensity.h<LEVEL:
            labels.append("unter_Schwelle")
        else:
            labels.append("offen")
    return labels


def read_packet(raw):
    if not isinstance(raw,dict) or set(raw)!={"Summe","Differenz"}:
        return None
    if not all(isinstance(v,str) for v in raw.values()):
        return None
    try:
        return port_reader({k:I(v) for k,v in raw.items()})
    except (ValueError,ZeroDivisionError):
        return None

if __name__=="__main__":
    result=read_packet(json.loads(Path(sys.argv[1]).read_bytes()))
    print(json.dumps(result or "unbestimmt",ensure_ascii=False))
