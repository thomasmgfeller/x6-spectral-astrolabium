import X6.Uncut
import X6.Flat
/-! Check the radial integrals and the finite Poisson layer combinations. -/
noncomputable section
open Real MeasureTheory Filter Set Topology
namespace X6

def raw (b n v u : ℝ) := (u^2-b*v)*√(u^2-v) / n
def ant (b n v u : ℝ) :=
  ((2*u^2-(1+4*b)*v)*u*√(u^2-v) +
    (4*b-1)*v^2*(log (u+√(u^2-v))-log √v)) / (8*n)

set_option maxHeartbeats 850000 in
theorem ant_deriv (b n v u : ℝ) (hu : √v < u) :
    HasDerivAt (ant b n v) (raw b n v u) u := by
  have hu' := lt_of_le_of_lt (Real.sqrt_nonneg v) hu
  have hp : 0 < u^2-v := sub_pos.mpr ((Real.sqrt_lt' hu').mp hu)
  have hh : 0 < √(u^2-v) := Real.sqrt_pos.mpr hp
  have i := hasDerivAt_id' u
  have s := ((i.pow 2).sub_const v).sqrt (show u^2-v ≠ 0 from hp.ne')
  have l := ((i.add s).log (show u+√(u^2-v) ≠ 0 by positivity)).sub_const (log √v)
  have w := ((((i.pow 2).const_mul 2).sub_const ((1+4*b)*v)).mul i).mul s
  have t := (w.add (l.const_mul ((4*b-1)*v^2))).div_const (8*n)
  have hv : (1+2*u^1*1/(2*√(u^2-v))) / (u+√(u^2-v)) = 1/√(u^2-v) := by
    field_simp
    ring
  refine t.congr_deriv ?_
  simp only [Pi.add_apply,Pi.mul_apply,Pi.pow_apply]
  norm_num at hv ⊢
  rw [hv,div_mul_eq_div_div]
  unfold raw
  apply congrArg (fun r : ℝ => r/n)
  field_simp
  linear_combination (6*u^2-(1+4*b)*v-8*(u^2-b*v)) * (Real.sq_sqrt hp.le)

theorem radial_weight (b n : ℝ) {v : ℝ} (hv : v ∈ Ioo (0:ℝ) 1) :
    (∫ u in √v..1, raw b n v u) = fullWeight (1+4*b) (4*b-1) (8*n) v := by
  have hp := Real.sqrt_pos.mpr hv.1
  have hl : √v ≤ 1 := by
    have h := Real.sqrt_lt_sqrt hv.1.le hv.2
    simpa using h.le
  have hc : ContinuousOn (ant b n v) (Icc √v 1) := by
    have hlog : ContinuousOn (fun u => log (u+√(u^2-v))) (Icc √v 1) := by
      apply ContinuousOn.log (by fun_prop)
      intro u hu
      have h : 0 < u := hp.trans_le hu.1
      positivity
    unfold ant
    fun_prop
  rw [intervalIntegral.integral_eq_sub_of_hasDerivAt_of_le hl hc
    (fun u hu => ant_deriv b n v u hu.1)
    ((show Continuous (raw b n v) by unfold raw; fun_prop).intervalIntegrable _ _)]
  unfold ant fullWeight
  rw [Real.log_div (by positivity) hp.ne',Real.sq_sqrt hv.1.le]
  simp

theorem radial_weights {v : ℝ} (hv : v ∈ Ioo (0:ℝ) 1) :
    (∫ u in √v..1, u^2*√(u^2-v)) = fullWeight 1 (-1) 8 v ∧
    (∫ u in √v..1, (u^2-v)*√(u^2-v)/3) = fullWeight 5 3 24 v := by
  constructor
  · simpa [raw] using radial_weight 0 1 hv
  · have h := radial_weight 1 3 hv
    norm_num [raw] at h
    rw [intervalIntegral.integral_div]
    exact h

def poissonTerm (z : ℝ) (j : ℕ) := exp (-z) * z^j / (j.factorial : ℝ)

theorem poisson_layers (z : ℝ) :
    poissonTerm z 0 - 9*poissonTerm z 1 + 16*poissonTerm z 2 - 8*poissonTerm z 3 = K z ∧
    poissonTerm z 0 - 2*poissonTerm z 1 + poissonTerm z 2 = K₂ z := by
  norm_num [poissonTerm,Nat.factorial,K,K₂]
  constructor <;> ring
end X6
