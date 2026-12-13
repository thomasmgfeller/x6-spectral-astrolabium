"""Separater Leser. Standard-Eingabe und -Ausgabe sind JSON-Listen."""
from fractions import Fraction as F
import json
import sys

DELTA = F(1, 16384)
SCHWELLE = (2 * (1 - F(17, 32)) * DELTA - DELTA ** 2) / 2


def lesen(wert):
    if not isinstance(wert, str):
        return "offen"
    try:
        differenz = F(wert)
    except (ValueError, ZeroDivisionError):
        return "offen"
    if differenz > SCHWELLE:
        return "früher"
    if differenz < -SCHWELLE:
        return "später"
    if abs(differenz) < SCHWELLE:
        return "mittlere Einstellung"
    return "offen"


if __name__ == "__main__":
    print(json.dumps([lesen(x) for x in json.load(sys.stdin)], ensure_ascii=False))
