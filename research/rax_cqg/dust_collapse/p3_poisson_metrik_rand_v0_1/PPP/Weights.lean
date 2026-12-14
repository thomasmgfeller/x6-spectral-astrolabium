import X6.Radial
import Mathlib.MeasureTheory.Constructions.Pi
/-! Exact Poisson and conditional binomial weights. -/
noncomputable section
open Real MeasureTheory Filter Set Topology X6
namespace PPP

def bin (p : ℝ) (n j : ℕ) : ℝ :=
  n.choose j * p^j * (1-p)^(n-j)

theorem bin_step0 (p : ℝ) (n : ℕ) : bin p (n+1) 0 = (1-p)*bin p n 0 := by
  simp [bin,pow_succ,mul_comm]

theorem bin_step (p : ℝ) (n j : ℕ) :
    bin p (n+1) (j+1) = (1-p)*bin p n (j+1) + p*bin p n j := by
  unfold bin
  rw [Nat.choose_succ_succ, Nat.cast_add, Nat.succ_sub_succ_eq_sub, pow_succ]
  by_cases h : j < n
  · rw [show n-j = n-(j+1)+1 by omega]
    rw [pow_succ (1-p)]
    ring
  · rw [Nat.choose_eq_zero_of_lt (show n < j+1 by omega)]
    simp only [Nat.cast_zero]
    ring

theorem bin_range {p : ℝ} (hp : p ∈ Icc (0:ℝ) 1) (n j : ℕ) :
    bin p n j ∈ Icc (0:ℝ) 1 := by
  obtain ⟨h,l⟩ := hp
  have e := sub_nonneg.mpr l
  induction n generalizing j with
  | zero => cases j <;> simp [bin]
  | succ n ih =>
    cases j with
    | zero =>
      rw [bin_step0]
      exact ⟨mul_nonneg e (ih 0).1,mul_le_one₀ (by linarith) (ih 0).1 (ih 0).2⟩
    | succ j =>
      rw [bin_step]
      refine ⟨add_nonneg (mul_nonneg e (ih _).1) (mul_nonneg h (ih _).1),?_⟩
      linarith [mul_le_mul_of_nonneg_left (ih (j+1)).2 e,mul_le_mul_of_nonneg_left (ih j).2 h]

theorem bin_raw (n j : ℕ) : bin 1 n j = if n = j then 1 else 0 := by
  rcases lt_trichotomy n j with h|h|h
  · simp [bin,Nat.choose_eq_zero_of_lt h,h.ne]
  · simp [bin,h]
  · simp [bin,h.ne',Nat.sub_ne_zero_of_lt h]

theorem exp_series (x : ℝ) : HasSum (fun n : ℕ => x^n / n.factorial) (exp x) := by
  rw [Real.exp_eq_exp_ℝ]
  exact NormedSpace.expSeries_div_hasSum_exp ℝ x

theorem pois_norm (z : ℝ) : HasSum (poissonTerm z) 1 := by
  have h := (exp_series z).mul_left (exp (-z))
  rw [← Real.exp_add,neg_add_cancel,Real.exp_zero] at h
  exact h.congr_fun (fun n => by unfold poissonTerm; ring)

theorem pois_nonneg {z : ℝ} (hz : 0 ≤ z) (n : ℕ) : 0 ≤ poissonTerm z n := by
  unfold poissonTerm
  positivity

theorem size_bias (z : ℝ) (n : ℕ) :
    poissonTerm z (n+1) * ((n:ℝ)+1) = z * poissonTerm z n := by
  unfold poissonTerm
  rw [Nat.factorial_succ,pow_succ]
  push_cast
  field_simp

theorem pois_bin (z p : ℝ) (j : ℕ) :
    HasSum (fun n => poissonTerm z n * bin p n j) (poissonTerm (z*p) j) := by
  rw [← hasSum_nat_add_iff' j, Finset.sum_eq_zero (fun i hi => by
    simp [bin,Nat.choose_eq_zero_of_lt (Finset.mem_range.mp hi)]),sub_zero]
  have h := (exp_series (z*(1-p))).mul_left (exp (-z)*(z*p)^j / j.factorial)
  have v : exp (-z)*(z*p)^j / j.factorial * exp (z*(1-p)) = poissonTerm (z*p) j := by
    unfold poissonTerm
    rw [show -(z*p) = -z+z*(1-p) by ring, Real.exp_add]
    ring
  rw [v] at h
  apply h.congr_fun
  intro n
  unfold poissonTerm bin
  rw [Nat.add_sub_cancel, pow_add, mul_pow, mul_pow]
  have hh : (((n+j).choose j:ℕ):ℝ)*n.factorial*j.factorial = (↑(n+j).factorial:ℝ) := by
    exact_mod_cast Nat.add_choose_mul_factorial_mul_factorial n j
  field_simp
  rw [← hh]
  ring
end PPP
