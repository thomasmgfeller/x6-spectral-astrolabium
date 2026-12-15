# SPDX-License-Identifier: Apache-2.0
"""Kernel-Gegenprüfung an gerundeten Protokollwerten."""
from fractions import Fraction as Q
def source(data):
    def mid(x):return round((Q(x[0])+Q(x[1]))*10**15/2)
    def line(items):return ',\n'.join('  '+str(a)for a in items)
    base=data['Lastprognose'];z=data['Rueckprobe'];rows=[];checks=[];other=[]
    for key,case in sorted(z['models'].items()):
        pred=base[key]
        for W,v in sorted(case.items()):
            u=pred['forecast'][W]
            rows.append([v['n'],pred['k'],int(W),int(v['status']=='PASS'),mid(v['contrast']),
                         mid(v['response']),mid(v['same_loads_held']),max(abs(mid(t))for t in v['controls'])])
            for x,y,b in zip(v['values'],u['values'],v['early_loads']+[v['values'][6]],strict=True):
                checks.append([mid(x),mid(y),mid(b)])
    for n,item in sorted(data['Halterungen'].items()):
        for i in ('-9/100','-7/100000000','-69/1000000000'):
            v=item['cases'][i]
            other.append([int(n),int(i=='-9/100'),int(v['status']=='PASS'),mid(v['contrast']),len(v['negative']),
                         max(abs(mid(t))for t in v['controls'])])
    return """-- SPDX-License-Identifier: Apache-2.0
import Mathlib.Data.Int.Basic
namespace X6Rueck.Zahlen
set_option maxRecDepth 24000
set_option maxHeartbeats 18000000

/-- Reaktionen, Gewichtsdifferenzen und Stellerwerte mal 10^15 gerundet. -/
def series : List (List ℤ) := [
"""+line(rows)+"""]

def ok : List ℤ → Bool
  | [n,k,w,p,d,c,h,t] =>
    decide ((n=25 ∨ n=26) ∧
      ((p=1 ∧ t<10^8) ∨ (p=0 ∧ t>10^8)) ∧
      ((w=2048 ∧ c=0 ∧ h=0) ∨
       (w>2048 ∧ 0<c ∧ 2*c<h ∧ h<4*c) ∨
       (w<2048 ∧ c<0 ∧ 4*c<h ∧ h<2*c)) ∧
      ((k=128 ∧ d>0) ∨ (k=64 ∧ d<0) ∨
       (k=105 ∧ ((n=25 ∧ d>0) ∨ (n=26 ∧ d<0)))))
  | _ => false

theorem checks : series.length = 30 ∧ series.all ok = true ∧
    (series.filter (fun a => a[3]? == some 1)).length = 22 := by
  decide +kernel

/-- Vergleich mit Vollrechnung, Vorhersage und für die sechs Kettenlasten
der Auslese aus frühen Daten. Beim Nebenast steht Vergleichswert drei gleich eins. -/
def values : List (List ℤ) := [
"""+line(checks)+"""]

def close : List ℤ → Bool
  | [u,v,w] => decide (-500 ≤ u-v ∧ u-v ≤ 500 ∧ -1 ≤ u-w ∧ u-w ≤ 1)
  | _ => false

theorem predictions : values.length = 210 ∧ values.all close = true := by
  decide +kernel

def direct : List (List ℤ) := [
"""+line(other)+"""]

def valid : List ℤ → Bool
  | [n,b,p,d,j,c] =>
    decide ((b=1 ∧ p=0 ∧ c>10^14 ∧ j=4 ∧ ((n=25 ∧ d<0) ∨ (n=26 ∧ d>0))) ∨
      (b=0 ∧ d>0 ∧ j=0 ∧ ((p=1 ∧ c<10^8) ∨ (p=0 ∧ c>10^8))))
  | _ => false

theorem direct_checks : direct.length = 6 ∧ direct.all valid = true ∧
    (direct.filter (fun a => a[2]? == some 1)).length = 2 := by
  decide +kernel
end X6Rueck.Zahlen
"""
