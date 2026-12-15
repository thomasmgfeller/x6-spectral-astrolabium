-- SPDX-License-Identifier: Apache-2.0
import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.Matrix.Adjugate
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

/-!
# Kontrast der orientierten Spaltenvolumina

Das lineare Gleichungssystem wird als Voraussetzung übergeben.
Der Messausdruck verwendet nur dessen Matrix A und Quellvektor b sowie die
beiden geprüften Spaltenindizes. Zur Auswertung wird die Nichtnullbedingung
des Nenners eigens bewiesen. Die Orientierung der Determinanten bleibt
erhalten. Es ist kein räumliches oder raumzeitliches Volumen vorausgesetzt.
-/
namespace X6Mess.Volumen
open Matrix
noncomputable section

def ratio (x y : ℝ) := (x-y)/(x+y)

theorem ratio_scale (x y : ℝ) {c : ℝ} (hc : c ≠ 0) :
    ratio (c*x) (c*y) = ratio x y := by
  rw [ratio, ← mul_sub, ← mul_add, mul_div_mul_left _ _ hc, ratio]

/-- Exakte endliche Variation bei unabhängig geänderten Spaltenvolumina. -/
theorem ratio_difference {x y X Y : ℝ} (hs : x+y ≠ 0) (ht : X+Y ≠ 0) :
    ratio X Y - ratio x y = 2*(y*(X-x) - x*(Y-y))/((x+y)*(X+Y)) := by
  unfold ratio
  field_simp
  ring

/-- Lineare Antwort und exakter Rest zweiter Ordnung. -/
theorem ratio_remainder {x y dx dy : ℝ} (hs : x+y ≠ 0)
    (ht : x+dx+(y+dy) ≠ 0) :
    ratio (x+dx) (y+dy) - ratio x y =
      2*(y*dx-x*dy)/(x+y)^2 -
      2*(y*dx-x*dy)*(dx+dy)/((x+y)^2*(x+dx+(y+dy))) := by
  rw [ratio_difference hs ht]
  field_simp
  ring

variable {ι : Type*} [Fintype ι] [DecidableEq ι]
variable {A : Matrix ι ι ℝ} {b w : ι → ℝ} {K : ℝ} {i j : ι}

def contrast (A : Matrix ι ι ℝ) (b : ι → ℝ) (i j : ι) :=
  ratio (A.cramer b i) (A.cramer b j)

theorem oriented (A : Matrix ι ι ℝ) (b : ι → ℝ) (i : ι) :
    A.cramer b i = (A.updateCol i b).det := cramer_apply A b i

/-- Die Vektoridentität gilt auch bei singulärer Matrix und bei K = 0. -/
theorem cramer_balance (h : A *ᵥ w = K • b) :
    K • A.cramer b = A.det • w := by
  rw [← map_smul, ← h, cramer_eq_adjugate_mulVec, mulVec_mulVec, adjugate_mul,
    smul_mulVec, one_mulVec]

theorem component (h : A *ᵥ w = K • b) (i : ι) :
    K * A.cramer b i = A.det * w i := congrFun (cramer_balance h) i

theorem unique (hA : A.det ≠ 0) (h : A *ᵥ w = K • b)
    {z : ι → ℝ} (hz : A *ᵥ z = K • b) : w = z := by
  funext i
  exact mul_left_cancel₀ hA ((component h i).symm.trans (component hz i))

theorem denominator_iff (hA : A.det ≠ 0) (hK : K ≠ 0) (h : A *ᵥ w = K • b)
    (i j : ι) : A.cramer b i + A.cramer b j ≠ 0 ↔ w i + w j ≠ 0 := by
  have eq : K * (A.cramer b i + A.cramer b j) = A.det * (w i + w j) := by
    rw [mul_add, component h i, component h j, mul_add]
  constructor
  · intro ha hw
    exact mul_ne_zero hK ha (eq.trans (by rw [hw,mul_zero]))
  · intro hw ha
    exact mul_ne_zero hA hw (eq.symm.trans (by rw [ha,mul_zero]))

theorem readout (hA : A.det ≠ 0) (hK : K ≠ 0) (h : A *ᵥ w = K • b)
    (hs : w i + w j ≠ 0) :
    A.cramer b i + A.cramer b j ≠ 0 ∧
    contrast A b i j = (w i - w j)/(w i + w j) := by
  refine ⟨(denominator_iff hA hK h i j).mpr hs, ?_⟩
  unfold contrast
  rw [← ratio_scale _ _ hK, component h i, component h j, ratio_scale _ _ hA]
  rfl

/-- Die gemeinsame Zeilenabbildung multipliziert alle orientierten
Spaltenvolumina mit demselben Faktor, auch bei Orientierungsumkehr. -/
theorem row_volume (P A : Matrix ι ι ℝ) (b : ι → ℝ) (i : ι) :
    (P*A).cramer (P *ᵥ b) i = P.det * A.cramer b i := by
  rw [cramer_apply, ← mul_updateCol, det_mul, cramer_apply]

theorem row_invariance {P : Matrix ι ι ℝ} (hp : P.det ≠ 0)
    (A : Matrix ι ι ℝ) (b : ι → ℝ) (i j : ι) :
    contrast (P*A) (P *ᵥ b) i j = contrast A b i j := by
  unfold contrast
  rw [row_volume, row_volume, ratio_scale _ _ hp]

theorem row_domain {P : Matrix ι ι ℝ} (hp : P.det ≠ 0)
    (A : Matrix ι ι ℝ) (b : ι → ℝ) (i j : ι) :
    (P*A).cramer (P *ᵥ b) i + (P*A).cramer (P *ᵥ b) j ≠ 0 ↔
      A.cramer b i + A.cramer b j ≠ 0 := by
  rw [row_volume,row_volume,← mul_add]
  exact not_congr (mul_eq_zero.trans (or_iff_right hp))

theorem scale_volume (c : ℝ) (A : Matrix ι ι ℝ) (b : ι → ℝ) (i : ι) :
    (c • A).cramer (c • b) i = c ^ Fintype.card ι * A.cramer b i := by
  have hm : (c • A).updateCol i (c • b) = c • A.updateCol i b := by
    ext k l
    by_cases e : l = i <;> simp [e]
  rw [cramer_apply, hm, det_smul, cramer_apply]

theorem scaling {c : ℝ} (hc : c ≠ 0) (A : Matrix ι ι ℝ) (b : ι → ℝ) (i j : ι) :
    contrast (c • A) (c • b) i j = contrast A b i j := by
  unfold contrast
  rw [scale_volume,scale_volume,ratio_scale _ _ (pow_ne_zero _ hc)]

/-- Zwei verschiedene Zustände dürfen sogar verschiedene Dimensionen,
Gleichungsmatrizen, Quellvektoren und gemeinsame Faktoren besitzen.
Vorausgesetzt sind nur die beiden Lösungen und der angegebene Tausch. -/
theorem exchange (hA : A.det ≠ 0) (hK : K ≠ 0) (h : A *ᵥ w = K • b)
    (hs : w i + w j ≠ 0)
    {ι' : Type*} [Fintype ι'] [DecidableEq ι']
    {A' : Matrix ι' ι' ℝ} {b' w' : ι' → ℝ} {K' δ : ℝ} {i' j' : ι'}
    (hA' : A'.det ≠ 0) (hK' : K' ≠ 0) (h' : A' *ᵥ w' = K' • b')
    (hi : w' i' = w i + δ) (hj : w' j' = w j - δ) :
    A'.cramer b' i' + A'.cramer b' j' ≠ 0 ∧
    contrast A' b' i' j' - contrast A b i j = 2*δ/(w i+w j) := by
  have he : w' i' + w' j' = w i + w j := by rw [hi,hj]; ring
  have hr := readout hA' hK' h' (he.symm ▸ hs : w' i' + w' j' ≠ 0)
  refine ⟨hr.1, ?_⟩
  rw [hr.2,(readout hA hK h hs).2,he,hi,hj,← sub_div]
  ring

end
end X6Mess.Volumen
