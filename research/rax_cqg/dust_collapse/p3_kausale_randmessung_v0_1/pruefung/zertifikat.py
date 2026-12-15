# SPDX-License-Identifier: Apache-2.0
from fractions import Fraction as Q

def certificate(changes):
    data=[]
    for v in changes:
        lo,hi=map(Q,v['actual_interval'])
        D=10**12
        row=[*v['clocks12'],v['T8'],v['H4'],lo*D//1,-(-hi*D//1)]
        data.append('  ['+','.join(map(str,row))+']')
    return """-- SPDX-License-Identifier: Apache-2.0
import X6Kausal.Signal

namespace X6Kausal.Zertifikat
set_option maxRecDepth 12000
set_option maxHeartbeats 6000000

/-- Eingaben in 10⁻¹², T in Achteln, h in Vierteln.
Die zwei letzten Zahlen schliessen die Zieländerung nach aussen ein. -/
def rows : List (List ℤ) := [
"""+',\n'.join(data)+"""]

def accept : List ℤ → Bool
  | [t7,t14,t18,t19,t22,t12,t13,t8,u,v,lo,hi] =>
    let D : ℤ := 1000000000000
    let c := 9*t7 - 16*(t14+t18+t19+t22) + 8*(t12+t13) - t8
    let p := v*(5*(u+v)*D+c)
    decide (0 < v ∧ v ≤ 2 ∧ lo ≤ hi ∧ 4*hi - p < 32400000 ∧ p - 4*lo < 32400000)
  | _ => false

theorem all_tests : rows.length = 88 ∧ rows.all accept = true := by decide +kernel

theorem each {r : List ℤ} (hr : r ∈ rows) : accept r = true :=
  List.all_eq_true.mp all_tests.2 r hr

theorem scaled (t : ℕ → ℝ) (u v : ℝ) :
    4*1000000000000 * Signal.predict t (u/8) (v/4) =
      v*(5*(u+v)*1000000000000 + Signal.coeff (fun i => 1000000000000 * t i)) := by
  unfold Signal.predict Signal.coeff
  ring

theorem enclosure {p a l h : ℝ} (hl : 4*h - p < 32400000)
    (hr : p - 4*l < 32400000) (ha : l ≤ a) (hb : a ≤ h) :
    |p / (4*1000000000000) - a/1000000000000| < 81/10000000 := by
  exact abs_lt.mpr ⟨by linarith,by linarith⟩

end X6Kausal.Zertifikat
"""
