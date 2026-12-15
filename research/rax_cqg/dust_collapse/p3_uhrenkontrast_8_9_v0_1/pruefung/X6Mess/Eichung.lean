-- SPDX-License-Identifier: Apache-2.0
import X6Mess.Volumen
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

/-!
# Spaltenkontrast mit einem kalibrierten Gewichtsverhältnis

Konditional auf die Blockgleichung aus den ausgewählten J-Zeilen und
die unabhängige Vorgabe ρ = w₇ / w_T. Der gesamte Faktor w_T kürzt sich.
Die Fehlerrechnung ändert allein die Eichung bei festen M, p und q.
Sie erfasst keine Unsicherheit dieser drei Eingaben.
-/
namespace X6Mess.Eichung
open Matrix
noncomputable section

variable {ι : Type*} [Fintype ι] [DecidableEq ι]
variable {M : Matrix ι ι ℝ} {p q u : ι → ℝ} {ρ w7 wT : ℝ} {i j : ι}

/-- Bei der Anwendung sind p und q die ursprünglichen Spalten 7 und T. -/
def source (p q : ι → ℝ) (ρ : ℝ) := -q - ρ • p

omit [DecidableEq ι] in
theorem reduce (h : M *ᵥ u + w7 • p + wT • q = 0) (hr : w7 = ρ*wT) :
    M *ᵥ u = wT • source p q ρ := by
  funext k
  have e := congrFun h k
  simp only [hr, Pi.add_apply, Pi.smul_apply, smul_eq_mul, Pi.zero_apply] at e
  simp only [source, Pi.smul_apply, smul_eq_mul, Pi.sub_apply, Pi.neg_apply]
  linarith only [e]

theorem readout (h : M *ᵥ u + w7 • p + wT • q = 0) (hr : w7 = ρ*wT)
    (hm : M.det ≠ 0) (hw : wT ≠ 0) (hs : u i + u j ≠ 0) :
    M.cramer (source p q ρ) i + M.cramer (source p q ρ) j ≠ 0 ∧
    Volumen.contrast M (source p q ρ) i j = (u i - u j)/(u i + u j) :=
  Volumen.readout hm hw (reduce h hr) hs

def C (M : Matrix ι ι ℝ) (p q : ι → ℝ) (ρ : ℝ) := M.cramer (source p q ρ)
def D (M : Matrix ι ι ℝ) (p q : ι → ℝ) (ρ : ℝ) (i j : ι) :=
  C M p q ρ i + C M p q ρ j
def H (M : Matrix ι ι ℝ) (p : ι → ℝ) (i j : ι) :=
  M.cramer p i + M.cramer p j
def F (M : Matrix ι ι ℝ) (p q : ι → ℝ) (ρ : ℝ) (i j : ι) :=
  C M p q ρ i * M.cramer p j - C M p q ρ j * M.cramer p i

theorem affine (M : Matrix ι ι ℝ) (p q : ι → ℝ) (ρ δ : ℝ) (i : ι) :
    C M p q (ρ+δ) i = C M p q ρ i - δ*M.cramer p i := by
  simp only [C,source,map_sub,map_smul,Pi.sub_apply,Pi.smul_apply,smul_eq_mul]
  ring

theorem denominator (M : Matrix ι ι ℝ) (p q : ι → ℝ) (ρ δ : ℝ) (i j : ι) :
    D M p q (ρ+δ) i j = D M p q ρ i j - δ*H M p i j := by
  unfold D H
  rw [affine,affine]
  ring

theorem constant_factor (M : Matrix ι ι ℝ) (p q : ι → ℝ) (ρ δ : ℝ) (i j : ι) :
    F M p q (ρ+δ) i j = F M p q ρ i j := by
  unfold F
  rw [affine,affine]
  ring

/-- Die exakte endliche Änderung bleibt für beide Vorzeichen der
Determinanten gültig. Die Nenner müssen jeweils von null verschieden sein. -/
theorem difference {δ : ℝ} (hd : D M p q ρ i j ≠ 0)
    (he : D M p q (ρ+δ) i j ≠ 0) :
    Volumen.contrast M (source p q (ρ+δ)) i j - Volumen.contrast M (source p q ρ) i j =
      2*δ*F M p q ρ i j / (D M p q ρ i j * D M p q (ρ+δ) i j) := by
  change Volumen.ratio (C M p q (ρ+δ) i) (C M p q (ρ+δ) j) -
    Volumen.ratio (C M p q ρ i) (C M p q ρ j) = _
  unfold D at hd he ⊢
  rw [Volumen.ratio_difference hd he, affine, affine]
  unfold F
  ring

theorem margin {δ ε : ℝ} (hδ : |δ| ≤ ε)
    (he : ε * |H M p i j| < |D M p q ρ i j|) :
    0 < |D M p q ρ i j| - ε * |H M p i j| ∧
      |D M p q ρ i j| - ε * |H M p i j| ≤ |D M p q (ρ+δ) i j| := by
  refine ⟨sub_pos.mpr he, ?_⟩
  have h := abs_add_le (D M p q (ρ+δ) i j) (δ*H M p i j)
  rw [denominator,sub_add_cancel,abs_mul] at h
  rw [denominator]
  linarith only [h,mul_le_mul_of_nonneg_right hδ (abs_nonneg (H M p i j))]

/-- Fehlergrenze aus dem Eichfehler |δ| ≤ ε, ohne Linearisierung. -/
theorem stability {δ ε : ℝ} (hδ : |δ| ≤ ε)
    (he : ε * |H M p i j| < |D M p q ρ i j|) :
    D M p q (ρ+δ) i j ≠ 0 ∧
    |Volumen.contrast M (source p q (ρ+δ)) i j - Volumen.contrast M (source p q ρ) i j| ≤
      2*ε*|F M p q ρ i j| / (|D M p q ρ i j| * (|D M p q ρ i j| - ε * |H M p i j|)) := by
  have hε := (abs_nonneg δ).trans hδ
  have hd : 0 < |D M p q ρ i j| :=
    lt_of_le_of_lt (mul_nonneg hε (abs_nonneg _)) he
  obtain ⟨ha,hb⟩ := margin hδ he
  have hc := ha.trans_le hb
  refine ⟨abs_pos.mp hc, ?_⟩
  rw [difference (abs_pos.mp hd) (abs_pos.mp hc), abs_div, abs_mul, abs_mul, abs_mul,
      abs_of_pos (by norm_num : (0:ℝ) < 2)]
  have hn := mul_le_mul_of_nonneg_right
    (mul_le_mul_of_nonneg_left hδ (by norm_num : (0:ℝ) ≤ 2)) (abs_nonneg (F M p q ρ i j))
  exact (div_le_div_of_nonneg_right hn (mul_pos hd hc).le).trans
    (div_le_div_of_nonneg_left (by positivity) (mul_pos hd ha)
      (mul_le_mul_of_nonneg_left hb hd.le))

end
end X6Mess.Eichung
