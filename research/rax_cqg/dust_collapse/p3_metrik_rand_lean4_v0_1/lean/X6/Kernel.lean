import Mathlib.Analysis.SpecialFunctions.Gamma.Basic
import Mathlib.Analysis.SpecialFunctions.Gaussian.GaussianIntegral
import Mathlib.Analysis.SpecialFunctions.Integrability.Basic
import Mathlib.Analysis.SpecialFunctions.Integrals.Basic
import Mathlib.Analysis.SpecialFunctions.Pow.Asymptotics
import Mathlib.MeasureTheory.Integral.Gamma
import Mathlib.MeasureTheory.Integral.IntervalIntegral.FundThmCalculus
import Mathlib.MeasureTheory.Integral.Prod
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.FunProp
import Mathlib.Tactic.GCongr
import Mathlib.Tactic.IntervalCases
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Measurability
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Push
import Mathlib.Tactic.Ring

/-! The retarded four-dimensional kernel. All integrals are Lebesgue integrals.
    The angular coordinate u below is 1-t in the report. -/
noncomputable section
open Set Real Filter MeasureTheory Topology
namespace X6

def K (z : ℝ) := exp (-z) * (1 - 9*z + 8*z^2 - 4/3*z^3)
def P (s : ℝ) := (1-2*s)*(1-s)*(1-2*s/3)
def a (n : ℕ) : ℝ := ((n : ℝ)+1)/4
def G (n : ℕ) (b r : ℝ) := r^n * exp (-b * r^4)
def J (n : ℕ) (b : ℝ) := ∫ r in Ioi (0:ℝ), G n b r
def W (n : ℕ) (b r : ℝ) := r^n * K (b*r^4)

theorem G_int (n : ℕ) {b : ℝ} (hb : 0 < b) :
    IntegrableOn (G n b) (Ioi 0) := by
  have h := integrableOn_rpow_mul_exp_neg_mul_rpow
    (s := (n : ℝ)) (by linarith [Nat.cast_nonneg (α := ℝ) n]) (p := ((4:ℕ):ℝ)) (by norm_num) hb
  simp only [Real.rpow_natCast] at h
  exact h

theorem J_eval (n : ℕ) {b : ℝ} (hb : 0 < b) :
    J n b = b ^ (-a n) * (1/4) * Gamma (a n) := by
  have h := integral_rpow_mul_exp_neg_mul_rpow
    (p := ((4:ℕ):ℝ)) (by norm_num) (q := (n : ℝ)) (by linarith [Nat.cast_nonneg (α := ℝ) n]) hb
  simp only [Real.rpow_natCast] at h
  simp only [Nat.cast_ofNat, neg_div] at h
  exact h

theorem J_step (n : ℕ) {b : ℝ} (hb : 0 < b) :
    b * J (n+4) b = a n * J n b := by
  have hn : 0 < a n := by unfold a; positivity
  have ha : a (n+4) = a n + 1 := by unfold a; push_cast; ring
  rw [J_eval _ hb, J_eval _ hb, ha, Gamma_add_one hn.ne', neg_add,
    Real.rpow_add hb, Real.rpow_neg_one]
  field_simp

theorem W_expand (n : ℕ) (b : ℝ) :
    W n b = fun r => G n b r - (9*b) * G (n+4) b r + (8*b^2) * G (n+4+4) b r
      - (4/3*b^3) * G (n+4+4+4) b r := by
  funext r
  unfold W G K
  simp only [pow_add, neg_mul]
  ring

theorem W_int (n : ℕ) {b : ℝ} (hb : 0 < b) :
    IntegrableOn (W n b) (Ioi 0) := by
  rw [W_expand]
  exact (((G_int n hb).sub ((G_int _ hb).const_mul _)).add
    ((G_int _ hb).const_mul _)).sub ((G_int _ hb).const_mul _)

theorem kernelMoment (n : ℕ) {b : ℝ} (hb : 0 < b) :
    (∫ r in Ioi (0:ℝ), W n b r) = P (a n) * J n b := by
  have i0 := G_int n hb
  have i1 := (G_int (n+4) hb).const_mul (9*b)
  have i2 := (G_int (n+4+4) hb).const_mul (8*b^2)
  have i3 := (G_int (n+4+4+4) hb).const_mul (4/3*b^3)
  have i01 : IntegrableOn (fun r => G n b r - 9*b*G (n+4) b r) (Ioi 0) := i0.sub i1
  have i012 : IntegrableOn (fun r => G n b r - 9*b*G (n+4) b r + 8*b^2*G (n+4+4) b r)
      (Ioi 0) := i01.add i2
  simp only [W_expand]
  rw [integral_sub i012 i3, integral_add i01 i2,
    integral_sub i0 i1, integral_const_mul, integral_const_mul, integral_const_mul]
  change J n b - _ * J (n+4) b + _ * J (n+4+4) b - _ * J (n+4+4+4) b = _
  have h2 : a (n+4) = a n + 1 := by unfold a; push_cast; ring
  have h3 : a (n+4+4) = a n + 2 := by unfold a; push_cast; ring
  have e1 := J_step n hb
  have e2 := J_step (n+4) hb
  have e3 := J_step (n+4+4) hb
  rw [h2] at e2
  rw [h3] at e3
  unfold P
  linear_combination
    (-9+8*(a n+1)-4/3*(a n+1)*(a n+2)) * e1 +
    (8-4/3*(a n+2))*b * e2 - (4/3)*b^2 * e3

theorem J_strict (n : ℕ) {c b : ℝ} (hc : 0 < c) (h : c < b) : J n b < J n c := by
  rw [J_eval n (hc.trans h), J_eval n hc]
  have hn : 0 < a n := by unfold a; positivity
  exact mul_lt_mul_of_pos_right (mul_lt_mul_of_pos_right
    (Real.rpow_lt_rpow_of_neg hc h (neg_lt_zero.mpr hn)) (by norm_num)) (Gamma_pos_of_pos hn)

theorem kernelZeros : P (1/2) = 0 ∧ P 1 = 0 ∧ P (3/2) = 0 ∧
    P (a 2) = -1/16 ∧ P (a 4) = 1/16 := by
  norm_num [P,a]

end X6
