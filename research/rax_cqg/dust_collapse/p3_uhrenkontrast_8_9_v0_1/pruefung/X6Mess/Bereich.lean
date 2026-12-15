-- SPDX-License-Identifier: Apache-2.0
import X6Mess.Volumen
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

/-! Trennung des vorgegebenen diskreten Rasters bei begrenzten Fehlern.
Die Schranke |Fehler| < 1/50 wird für die eingesetzten Systeme ausserhalb von Lean
durch rationale Matrixeinhüllungen geprüft. -/
namespace X6Mess.Bereich
open Volumen
noncomputable section

theorem grid (m s : ℝ) (hm : 36 ≤ m ∧ m ≤ 38) :
    ratio ((m+s)/10000) ((m-s)/10000) = s/m := by
  unfold ratio
  rw [div_eq_div_iff (by linarith [hm.1]) (by linarith [hm.1])]
  ring

theorem classify {m s a : ℝ} (hm : 36 ≤ m ∧ m ≤ 38)
    (he : |a-s/m| < 1/50) :
    (s = -2 → a < -1/40) ∧ (s = 0 → |a| < 1/40) ∧ (s = 2 → 1/40 < a) := by
  have hp : 0 < m := by linarith [hm.1]
  have e := abs_lt.mp he
  refine ⟨?_,?_,?_⟩
  · intro h
    have q : s/m ≤ -1/19 := by rw [div_le_iff₀ hp]; linarith [hm.2]
    linarith [e.2]
  · intro h
    rw [h,zero_div,sub_zero] at he
    linarith
  · intro h
    have q : 1/19 ≤ s/m := by rw [le_div_iff₀ hp]; linarith [hm.2]
    linarith [e.1]

/-- Referenzbereiche der in #527 erfassten Gewichte. Nur Gegenprobe
nach der unabhängigen Auswertung der Zeitdaten. -/
theorem ref25 {x y : ℝ}
    (hx : 0.00330500666453 < x ∧ x < 0.00330500666454)
    (hy : 0.00402137596089 < y ∧ y < 0.00402137596090) :
    -0.09777940 < ratio x y ∧ ratio x y < -0.09777939 := by
  have h : 0 < x+y := by linarith [hx.1,hy.1]
  rw [ratio,lt_div_iff₀ h,div_lt_iff₀ h]
  constructor <;> linarith [hx.1,hx.2,hy.1,hy.2]

theorem ref26 {x y : ℝ}
    (hx : 0.00330292418312 < x ∧ x < 0.00330292418313)
    (hy : 0.00412127816893 < y ∧ y < 0.00412127816894) :
    -0.11022787 < ratio x y ∧ ratio x y < -0.11022786 := by
  have h : 0 < x+y := by linarith [hx.1,hy.1]
  rw [ratio,lt_div_iff₀ h,div_lt_iff₀ h]
  constructor <;> linarith [hx.1,hx.2,hy.1,hy.2]
end
end X6Mess.Bereich
