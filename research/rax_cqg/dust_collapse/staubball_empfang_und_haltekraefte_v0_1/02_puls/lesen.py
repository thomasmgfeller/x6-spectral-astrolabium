"""Independent receiver. Input is a list of raw pointer readings, without metadata."""
from fractions import Fraction as F
import json
import sys

SCHWELLE=F(1,65536)

def lesen(z):
    if not isinstance(z,str):
        return "offen"
    try:
        q=F(z)
    except (ValueError,ZeroDivisionError):
        return "offen"
    if q>SCHWELLE:
        return "früher"
    if q< -SCHWELLE:
        return "später"
    return "mittlere Einstellung" if abs(q)<SCHWELLE else "offen"

if __name__=="__main__":
    print(json.dumps([lesen(z) for z in json.load(sys.stdin)],ensure_ascii=False))
