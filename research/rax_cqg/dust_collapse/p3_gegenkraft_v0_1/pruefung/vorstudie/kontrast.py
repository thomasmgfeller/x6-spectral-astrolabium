# SPDX-License-Identifier: Apache-2.0
"""Koeffizienten- und Schrankenprüfung ohne Messwerte oder Referenzantworten."""
from fractions import Fraction as Q
from pathlib import Path
import sys
root=Path(__file__).resolve().parent
src=root/"vorstudie"
model,=src.rglob("modell.py")
sys.path.insert(0,str(model.parent))
from modell import graph, S
if not __debug__:raise SystemExit("Ohne Optimierung starten")
assert 0<S<Q("0.004")
for n in (25,26):
    E,r=graph(n)
    assert {i:c for i,j,c in r if j==10}=={7:16,8:-9,9:1,14:-8,18:-8,19:-8,22:-8}
    assert all((i,7) in E for i in (14,18,19,22)) and all((i,i+1) in E for i in (7,8,9))
    assert not any(i==10 for i,j in E)
p=Q(41*16)
s=Q("0.004")
k0,k1=50,160
l=Q(2)
km=k0-l*s*16
assert km>Q("49.87")
assert -k0+24+(s*p)**2/k0< -Q("25.8")
assert k1+(k1+s*p)**2/k1<326
delta=(k0+s*p)/km*l*(1+16*s*s*p/k0+s*16)
assert delta<Q("2.3")
assert 24+(s*p)**2/k0+s*p+delta<30
dL=Q("2e-6")
assert dL/326>Q("6.13e-9") and dL/30>Q("6.66e-8")
print("PASS N25/N26 | a < -25.8 | Z < 326 | a+b*rho < 30")
