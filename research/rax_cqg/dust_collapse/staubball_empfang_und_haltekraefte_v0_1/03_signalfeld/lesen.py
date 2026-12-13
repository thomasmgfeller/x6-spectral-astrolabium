from fractions import Fraction as F
import json, sys

SCHWELLE=F(1,131072)
def lesen(z):
    if not isinstance(z,str):
        return "offen"
    try:
        x=F(z)
    except (ValueError,ZeroDivisionError):
        return "offen"
    if x>SCHWELLE:
        return "früher"
    if x< -SCHWELLE:
        return "später"
    return "mittlere Einstellung" if abs(x)<SCHWELLE else "offen"

if __name__=="__main__":
    print(json.dumps([lesen(z) for z in json.load(sys.stdin)],ensure_ascii=False))
