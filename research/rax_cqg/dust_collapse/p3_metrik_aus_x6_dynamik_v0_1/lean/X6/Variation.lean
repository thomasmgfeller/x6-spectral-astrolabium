-- SPDX-License-Identifier: Apache-2.0
import Mathlib.Analysis.Calculus.Deriv.Add
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Analysis.Calculus.Deriv.Pow
import Mathlib.Analysis.SpecialFunctions.Sqrt
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
# Die Zeitgleichung als quadratisches Polynom
Die Variablen sind Differenzen am festen Ereignis j. Für die Zeit benutzen wir
dᵢ = tⱼ - tᵢ. Die Liste der Vorgänger und die cᵢ bleiben bei der Ableitung fest.
-/
namespace X6.Variation

variable {ι : Type*} (P : Finset ι) (c d u v : ι → ℝ)

def F : ℝ := 19 + ∑ i ∈ P, c i * d i ^ 2

noncomputable def G : ℝ := (∑ i ∈ P, c i * u i * v i) / 19

theorem swap : G P c u v = G P c v u := by
  unfold G
  congr 1
  apply Finset.sum_congr rfl
  intro i _
  ring

theorem linear (a b : ℝ) :
    G P c d (fun i => a * u i + b * v i) = a * G P c d u + b * G P c d v := by
  unfold G
  simp only [← mul_div_assoc, ← add_div, Finset.mul_sum, ← Finset.sum_add_distrib]
  congr 1
  apply Finset.sum_congr rfl
  intro i _
  ring

theorem clock_iff : F P c d = 0 ↔ G P c d d = -1 := by
  simp only [G, F, sq, mul_assoc]
  constructor <;> intro h <;> linarith

theorem first (s r : ℝ) :
    HasDerivAt (fun t => F P c (fun i => d i + s * u i + t * v i))
      (∑ i ∈ P, c i * (2 * (d i + s * u i + r * v i) * v i)) r := by
  unfold F
  apply HasDerivAt.const_add
  apply HasDerivAt.fun_sum
  intro i _
  have hv := (((hasDerivAt_id' r).mul_const (v i)).const_add (d i + s * u i)).fun_pow 2
  simpa using hv.const_mul (c i)

theorem mixed (s r : ℝ) :
    HasDerivAt (fun a => deriv (fun b => F P c (fun i => d i + a * u i + b * v i)) r)
      (38 * G P c u v) s := by
  have h : HasDerivAt (fun a => ∑ i ∈ P, c i * (2 * (d i + a * u i + r * v i) * v i))
      (∑ i ∈ P, c i * (2 * u i * v i)) s := by
    apply HasDerivAt.fun_sum
    intro i _
    have hx := (((hasDerivAt_id' s).mul_const (u i)).const_add (d i)).add_const (r * v i)
    simpa using ((hx.const_mul 2).mul_const (v i)).const_mul (c i)
  have d1 (a : ℝ) := (first P c d u v a r).deriv
  simp only [d1]
  have he : 38 * G P c u v = ∑ i ∈ P, c i * (2 * u i * v i) := by
    unfold G
    rw [show ∀ z : ℝ, 38 * (z / 19) = 2 * z from fun z => by ring, Finset.mul_sum]
    apply Finset.sum_congr rfl
    intro i _
    ring
  rw [he]
  exact h

theorem hessian :
    deriv (fun s => deriv (fun r => F P c (fun i => d i + s * u i + r * v i)) 0) 0 / 38 =
      G P c u v := by
  rw [(mixed P c d u v 0 0).deriv]
  ring

theorem polarisation :
    F P c (fun i => d i + u i + v i) - F P c (fun i => d i + u i) -
      F P c (fun i => d i + v i) + F P c d = 38 * G P c u v := by
  unfold F G
  rw [show ∀ z : ℝ, 38 * (z / 19) = 2 * z from fun z => by ring, Finset.mul_sum]
  rw [show ∀ a b e f : ℝ, 19 + a - (19 + b) - (19 + e) + (19 + f) = a - b - e + f from
       fun a b e f => by ring]
  rw [← Finset.sum_sub_distrib, ← Finset.sum_sub_distrib, ← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro i _
  ring

/-- Relative space field normalised in the rest frame of the clock. -/
noncomputable def space (y : ι → ℝ) (m h : ℝ) (i : ι) : ℝ := (y i + m * d i) / Real.sqrt h

theorem restFrame (y : ι → ℝ) {m h : ℝ}
    (hf : F P c d = 0) (hm : G P c d y = m) (hh : G P c y y + m^2 = h)
    (pos : 0 < h) :
    G P c d (space d y m h) = 0 ∧
    G P c (space d y m h) (space d y m h) = 1 := by
  have hd := (clock_iff P c d).mp hf
  have expand (z : ι → ℝ) : G P c z (space d y m h) =
      (1 / Real.sqrt h) * G P c z y + (m / Real.sqrt h) * G P c z d := by
    rw [← linear P c z y d]
    have he : space d y m h = fun i => 1 / Real.sqrt h * y i + m / Real.sqrt h * d i := by
      funext i
      unfold space
      ring
    rw [he]
  have orth : G P c d (space d y m h) = 0 := by
    rw [expand, hd, hm]
    ring
  refine ⟨orth, ?_⟩
  rw [expand, swap P c _ d, orth, swap P c _ y, expand, swap P c y d, hm]
  have hx : Real.sqrt h ≠ 0 := (Real.sqrt_pos.2 pos).ne'
  field_simp
  nlinarith [Real.sq_sqrt pos.le]

theorem causal_iff (y : ι → ℝ) {m h : ℝ} (hp : 0 < h) (i : ι) :
    space d y m h i ^ 2 ≤ d i ^ 2 ↔ (y i + m * d i)^2 ≤ h * d i^2 := by
  rw [space, div_pow, Real.sq_sqrt hp.le, div_le_iff₀ hp, mul_comm (d i ^ 2)]

theorem determinant (b m : ℝ) : (-1 : ℝ)*b - (-m)*(-m) = -(b + m^2) := by ring

end X6.Variation
