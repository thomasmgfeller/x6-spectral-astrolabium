import X6.Geometry
/-! Exact full-window formula and the spurious limiting mass in two dimensions. -/
noncomputable section
open Real Set Filter MeasureTheory Topology
namespace X6

def f (t : ℝ) := t - t^2/2
def weight (L t y : ℝ) := (1-t)^2 * exp (-(L*y)) * (1-L*y)
def rrSplit (L : ℝ) := L^2/2 * ∫ t in (0:ℝ)..1, weight L t (f t)
def rrFull (L : ℝ) := L^2/2 * ∫ t in (0:ℝ)..1, weight L t t

theorem full_formula {L : ℝ} (h : 0 < L) :
    rrFull L = 1 - 2/L + (1+2/L)*exp (-L) := by
  let H := fun t : ℝ => exp (-(L*t)) * ((1-t)^2*t +
    2*((t^2-t)/L + (2*t-1)/L^2 + 2/L^3))
  have d : ∀ t, HasDerivAt H (weight L t t) t := by
    intro t
    have i := hasDerivAt_id' t
    have j := hasDerivAt_const t (1:ℝ)
    have k := hasDerivAt_const t (2/L^3)
    have b := (((((i.pow 2).sub i).div_const L).add
      (((i.const_mul 2).sub j).div_const (L^2))).add k).const_mul 2
    convert ((i.const_mul L).neg.exp).mul ((((j.sub i).pow 2).mul i).add b) using 1
    simp only [weight, Pi.neg_apply, Pi.mul_apply, Pi.add_apply, Pi.sub_apply, Pi.pow_apply]
    norm_num
    field_simp
    ring
  unfold rrFull
  rw [intervalIntegral.integral_eq_sub_of_hasDerivAt (fun t _ => d t)
    ((show Continuous (fun t => weight L t t) by unfold weight; fun_prop).intervalIntegrable _ _)]
  simp [H]
  field_simp
  ring

theorem split_reduction (L : ℝ) :
    rrSplit L = L^2/2 * ∫ t in (0:ℝ)..1, f t * exp (-(L*f t)) := by
  let H := fun t => (1-t) * f t * exp (-(L*f t))
  have d : ∀ t, HasDerivAt H (weight L t (f t) - f t * exp (-(L*f t))) t := by
    intro t
    have i := hasDerivAt_id' t
    have j := hasDerivAt_const t (1:ℝ)
    have d' : HasDerivAt f (1-t) t := by
      convert i.sub ((i.pow 2).div_const 2) using 1
      norm_num
    convert (((j.sub i).mul d').mul (d'.const_mul L).neg.exp) using 1
    simp only [weight, Pi.neg_apply, Pi.mul_apply, Pi.sub_apply]
    ring
  have i₁ := (show Continuous (fun t => weight L t (f t)) by unfold weight f; fun_prop).intervalIntegrable (μ:=volume) 0 1
  have i₂ := (show Continuous (fun t => f t * exp (-(L*f t))) by unfold f; fun_prop).intervalIntegrable (μ:=volume) 0 1
  have hi := intervalIntegral.integral_eq_sub_of_hasDerivAt (f:=H)
    (f':=fun t => weight L t (f t) - f t * exp (-(L*f t))) (fun t _ => d t) (i₁.sub i₂)
  rw [intervalIntegral.integral_sub i₁ i₂] at hi
  have e : H 1 - H 0 = 0 := by simp [H,f]
  rw [e, sub_eq_zero] at hi
  unfold rrSplit
  rw [hi]

def k2 (L s : ℝ) := s - s^2/(2*L)
def trunc (L : ℝ) : ℝ → ℝ :=
  (Ioi 0 ∩ Iio L).indicator fun s => k2 L s * exp (-k2 L s)

theorem split_scaled {L : ℝ} (h : 0 < L) :
    rrSplit L = (1/2) * ∫ s in Ioi (0:ℝ), trunc L s := by
  rw [split_reduction]
  have hi := integral_comp_mul_left_Ioi (trunc L) 0 h
  rw [mul_zero, smul_eq_mul] at hi
  have e : (∫ q in Ioi (0:ℝ), trunc L (L*q)) =
      ∫ q in Ioo (0:ℝ) 1, trunc L (L*q) := by
    apply setIntegral_eq_of_subset_of_forall_diff_eq_zero measurableSet_Ioi (fun _ hq => hq.1)
    intro q hq
    apply Set.indicator_of_notMem
    intro hc
    exact hq.2 ⟨hq.1, (mul_lt_mul_iff_right₀ h).mp (by simpa using (show L*q < L from hc.2))⟩
  rw [e] at hi
  have hj : (∫ q in Ioo (0:ℝ) 1, trunc L (L*q)) =
      L * ∫ q in (0:ℝ)..1, f q * exp (-(L*f q)) := by
    rw [intervalIntegral.integral_of_le zero_le_one, integral_Ioc_eq_integral_Ioo,
        ← integral_const_mul]
    apply setIntegral_congr_fun measurableSet_Ioo
    intro t ht
    have hmem : L*t ∈ Ioi (0:ℝ) ∩ Iio L :=
      ⟨mul_pos h ht.1,show L*t < L by simpa using mul_lt_mul_of_pos_left ht.2 h⟩
    have he : k2 L (L*t) = L*f t := by unfold k2 f; field_simp
    simp only [trunc, Set.indicator_of_mem hmem, he, mul_assoc]
  rw [hj] at hi
  field_simp at hi
  linear_combination hi / 2

end X6

namespace X6

theorem split_limit : Tendsto rrSplit atTop (𝓝 (1/2)) := by
  have bound : IntegrableOn (fun s : ℝ => s * exp (-(1/2)*s)) (Ioi 0) := by
    simpa using integrableOn_rpow_mul_exp_neg_mul_rpow (s:=1) (p:=1) (b:=1/2)
      (by norm_num) (by norm_num) (by norm_num)
  have mean : (∫ s in Ioi (0:ℝ), s * exp (-s)) = 1 := by
    have h := Real.Gamma_eq_integral (s:=1+1) (by norm_num)
    rw [Gamma_add_one (by norm_num), Gamma_one, one_mul] at h
    simpa [mul_comm] using h.symm
  have lim : Tendsto (fun L => ∫ s in Ioi (0:ℝ), trunc L s) atTop
      (𝓝 (∫ s in Ioi (0:ℝ), s * exp (-s))) := by
    apply tendsto_integral_filter_of_dominated_convergence _ _ _ bound
    · filter_upwards [ae_restrict_mem (μ:=volume) measurableSet_Ioi] with s hs
      change 0 < s at hs
      have ht : Tendsto (fun L : ℝ => k2 L s) atTop (𝓝 s) := by
        have h := (tendsto_const_nhds (x:=s)).sub
          ((tendsto_const_nhds (x:=s^2)).div_atTop
            (tendsto_id.const_mul_atTop (show (0:ℝ)<2 by norm_num)))
        rw [sub_zero] at h
        exact h
      apply (ht.mul ht.neg.rexp).congr'
      filter_upwards [eventually_gt_atTop s] with L hl
      simp only [trunc, Set.indicator_of_mem (show s ∈ Ioi (0:ℝ) ∩ Iio L from ⟨hs,hl⟩)]
    · exact .of_forall fun L =>
        (Measurable.indicator (show Measurable (fun s => k2 L s * exp (-k2 L s))
          by unfold k2; fun_prop) (measurableSet_Ioi.inter measurableSet_Iio)).aestronglyMeasurable
    · filter_upwards [eventually_gt_atTop 0] with L hL
      filter_upwards [ae_restrict_mem (μ:=volume) measurableSet_Ioi] with s hs
      change 0 < s at hs
      by_cases he : s ∈ Ioi (0:ℝ) ∩ Iio L
      · have h1 : s/2 ≤ k2 L s := by
          unfold k2
          have hlt : s < L := he.2
          field_simp
          nlinarith
        have h2 : k2 L s ≤ s := sub_le_self _ (by positivity)
        have hp : 0 ≤ k2 L s := by linarith
        simp only [trunc, Set.indicator_of_mem he, Real.norm_eq_abs, abs_of_nonneg
          (mul_nonneg hp (Real.exp_pos _).le)]
        apply mul_le_mul h2 (exp_le_exp.mpr (by linarith)) (exp_pos _).le hs.le
      · simp only [trunc, Set.indicator_of_notMem he, norm_zero]
        positivity
  rw [mean] at lim
  have h := lim.const_mul (1/2)
  rw [mul_one] at h
  exact h.congr' ((eventually_gt_atTop 0).mono fun _ hL => (split_scaled hL).symm)

theorem full_limit : Tendsto rrFull atTop (𝓝 1) := by
  have e : Tendsto (fun L : ℝ => 2/L) atTop (𝓝 0) := tendsto_const_nhds.div_atTop tendsto_id
  have h := ((tendsto_const_nhds (x:=1)).sub e).add
    (((tendsto_const_nhds (x:=1)).add e).mul (Real.tendsto_exp_atBot.comp tendsto_neg_atTop_atBot))
  rw [sub_zero, mul_zero, add_zero] at h
  exact h.congr' ((eventually_gt_atTop 0).mono fun _ hL => (full_formula hL).symm)

theorem flat_masses :
    Tendsto (fun L => mass 10 (rrFull L)) atTop (𝓝 0) ∧
    Tendsto (fun L => mass 10 (rrSplit L)) atTop (𝓝 (5/2)) := by
  constructor
  · have h := ((tendsto_const_nhds (x:=1)).sub full_limit).const_mul (10/2)
    rw [sub_self, mul_zero] at h
    exact h
  · have h := ((tendsto_const_nhds (x:=1)).sub split_limit).const_mul (10/2)
    rw [show (10:ℝ)/2*(1-1/2) = 5/2 by norm_num] at h
    exact h

end X6

namespace X6

def K₂ (z : ℝ) := Real.exp (-z) * (1-2*z+z^2/2)

theorem radial_integral (b : ℝ) :
    (∫ q in (0:ℝ)..1, q^3*K₂ (b*q^2)) = exp (-b)*(1-b)/4 := by
  let H := fun q : ℝ => q^4 * exp (-(b*q^2)) * (1-b*q^2) / 4
  have d : ∀ q, HasDerivAt H (q^3*K₂ (b*q^2)) q := by
    intro q
    have i := hasDerivAt_id' q
    have ii := (i.pow 2).const_mul b
    convert ((((i.pow 4).mul ii.neg.exp).mul ((hasDerivAt_const q (1:ℝ)).sub ii)).div_const 4) using 1
    simp only [K₂, Pi.pow_apply, Pi.mul_apply, Pi.sub_apply, Pi.neg_apply]
    ring
  rw [intervalIntegral.integral_eq_sub_of_hasDerivAt (fun t _ => d t)
    ((show Continuous (fun q => q^3*K₂ (b*q^2)) by unfold K₂; fun_prop).intervalIntegrable _ _)]
  simp [H]

def radialMean (g : ℝ → ℝ) (L : ℝ) :=
  2*L^2 * ∫ t in (0:ℝ)..1, (1-t)^2 * ∫ q in (0:ℝ)..1, q^3 * K₂ (L*g t*q^2)

theorem radial_mean_eq (g : ℝ → ℝ) (L : ℝ) :
    radialMean g L = L^2/2 * ∫ t in (0:ℝ)..1, weight L t (g t) := by
  unfold radialMean
  simp_rw [radial_integral, ← mul_div_assoc, ← mul_assoc]
  rw [intervalIntegral.integral_div]
  unfold weight
  ring

theorem mass_control :
    Tendsto (fun L => mass 10 (radialMean id L)) atTop (𝓝 0) ∧
    Tendsto (fun L => mass 10 (radialMean f L)) atTop (𝓝 (5/2)) := by
  simp_rw [radial_mean_eq]
  exact flat_masses

end X6
