# SPDX-License-Identifier: Apache-2.0
"""Erzeugt die ganzzahlige Kontrolle der gerundeten Vergleichstabelle."""
from fractions import Fraction as Q

def source(result):
    rows=[]
    for z in result['Vergleich']['cases']:
        C=result['Prognosen'][z['key']]['curve'];n=z['n']
        def scaled(x):
            return round(Q(x)*10**24)
        def dif(a):
            return scaled(Q(C[a][n+9])-Q(C[a][n+8]))
        rows.append([dif('x'),dif('V'),dif('Y'),z['W']-2048,scaled(z['predicted']),
                     scaled(z['actual']),*map(scaled,z['control']),int(z['status']=='PASS')])
    head="""-- SPDX-License-Identifier: Apache-2.0
import Mathlib.Data.Int.Basic

namespace X6Prognose.Zertifikat
set_option maxRecDepth 12000
set_option maxHeartbeats 6000000

/-- Einheit 10^(-24), ausser d = W - 2048 und der Kennung t. -/
def rows : List (List ℤ) := [
"""
    return head+',\n'.join('  '+str(row) for row in rows)+"""]

def ok : List ℤ → Bool
  | [x,v,u,d,p,z,l,h,t] =>
    let y := 169*x + 13*d*v + d*d*u
    decide (-13 ≤ d ∧ d ≤ 13 ∧ d ≠ 0 ∧
      -676 < y-169*p ∧ y-169*p < 676 ∧
      -10000000000 < p-z ∧ p-z < 10000000000 ∧
      p*z > 0 ∧ y*z > 0 ∧ (x-z)^2 > 1000000000000000000000000 ∧
      0 ≤ l ∧ l ≤ h ∧ ((t = 1 ∧ h < 100000000000000000) ∨
        (t = 0 ∧ l > 100000000000000000)))
  | _ => false

theorem all_tests : rows.length = 28 ∧ rows.all ok = true ∧
    (rows.filter (fun r => r.getLast? == some 1)).length = 16 := by
  decide +kernel
end X6Prognose.Zertifikat
"""
