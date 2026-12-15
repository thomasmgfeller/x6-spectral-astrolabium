-- SPDX-License-Identifier: Apache-2.0
import X6Kausal.Weg

namespace X6Kausal.Signal
open X6Kausal.Weg
noncomputable section

def coeff (t : ℕ → ℝ) :=
  9*t 7 - 16*(t 14+t 18+t 19+t 22) + 8*(t 12+t 13) - t 8

def predict (t : ℕ → ℝ) (T h : ℝ) := h*(40*T + 20*h + coeff t)

theorem geometric (t : ℕ → ℝ) (T h B : ℝ) :
    let L := length8 (age t) (t 8-t 7)
    work L B (T-t 8+h) - work L B (T-t 8) = predict t T h := by
  dsimp only
  rw [difference]
  unfold length8 beta shell0 shell1 age predict coeff
  ring

theorem algebra (t : ℕ → ℝ) (a T h : ℝ) :
    predict (fun i => t i+a) (T+a) h = predict t T h := by
  unfold predict coeff
  ring

def inputs : List ℕ := [7,14,18,19,22,12,13,8]

theorem error {s t : ℕ → ℝ} {e : ℝ} (E : ∀ i ∈ inputs, |s i-t i| ≤ e) (T h : ℝ) :
    |predict s T h - predict t T h| ≤ |h| * (90*e) := by
  have A := abs_le.mp (E 7 (by decide))
  have B := abs_le.mp (E 14 (by decide))
  have C := abs_le.mp (E 18 (by decide))
  have D := abs_le.mp (E 19 (by decide))
  have F := abs_le.mp (E 22 (by decide))
  have G := abs_le.mp (E 12 (by decide))
  have H := abs_le.mp (E 13 (by decide))
  have I := abs_le.mp (E 8 (by decide))
  have h1 : |coeff s - coeff t| ≤ 90*e := by
    unfold coeff
    exact abs_le.mpr ⟨by linarith,by linarith⟩
  rw [show predict s T h - predict t T h = h * (coeff s - coeff t) by unfold predict; ring, abs_mul]
  exact mul_le_mul_of_nonneg_left h1 (abs_nonneg h)

/-- Vorzeichenpassende Störungen realisieren die Schranke am affinen Ausdruck. -/
def extremal (t : ℕ → ℝ) (e : ℝ) (i : ℕ) :=
  t i + (if i ∈ [7,12,13] then e else -e)

theorem sharp (t : ℕ → ℝ) {e : ℝ} (he : 0 ≤ e) (T h : ℝ) :
    (∀ i ∈ inputs, |extremal t e i - t i| ≤ e) ∧
    |predict (extremal t e) T h - predict t T h| = |h| * (90*e) := by
  constructor
  · intro i _
    simp only [extremal,add_sub_cancel_left]
    split <;> simp [abs_of_nonneg he]
  · rw [show predict (extremal t e) T h - predict t T h = h * (90*e) by
          norm_num [predict,coeff,extremal]; ring, abs_mul, abs_of_nonneg (by linarith : 0 ≤ 90*e)]

theorem stable {s t : ℕ → ℝ} {T h a : ℝ}
    (hh : |h| ≤ 1/2) (E : ∀ i ∈ inputs, |s i-t i| ≤ 1/5000)
    (ht : |predict t T h - a| ≤ 81/10000000) :
    |predict s T h - a| < 1/100 := by
  have p := error E T h
  have g := abs_sub_le (predict s T h) (predict t T h) a
  linarith

end
end X6Kausal.Signal
