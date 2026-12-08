from fractions import Fraction as F
import json, sys

def lesen(vierer):
    try:
        a,b,c,d=map(F,vierer)
    except (TypeError,ValueError,ZeroDivisionError):
        return "offen"
    p=(a-b)*(c-d)
    return "gleichgerichtet" if p>0 else "entgegengesetzt" if p<0 else "offen"

if __name__=="__main__":
    print(json.dumps([lesen(v) for v in json.load(sys.stdin)],ensure_ascii=False))
