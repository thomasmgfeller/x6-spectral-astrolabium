import X6.Boundary
/-! Scaling in the uncut cone and its Gaussian moments. -/
noncomputable section
open Real MeasureTheory Filter Set Topology
namespace X6

def E (z : ℝ) := exp (-z) * (1/3 - 5/3*z + 2/3*z^2)
def gauss (n : ℕ) (y : ℝ) := y^n * exp (-(y^2))
def KG (y : ℝ) := y^2 * K (y^2)
def EG (y : ℝ) := y^2 * E (y^2)

theorem gauss_int (n : ℕ) : Integrable (gauss n) R := by
  have h := integrableOn_rpow_mul_exp_neg_rpow (s:=(n:ℝ))
    (by linarith [Nat.cast_nonneg (α:=ℝ) n]) (p:=((2:ℕ):ℝ)) (by norm_num)
  simp only [Real.rpow_natCast] at h
  exact h

theorem gauss_eval (n : ℕ) : (∫ y, gauss n y ∂R) =
    (1/2)*Gamma (((n:ℝ)+1)/2) := by
  have h := integral_rpow_mul_exp_neg_rpow (p:=((2:ℕ):ℝ)) (q:=(n:ℝ))
    (by norm_num) (by linarith [Nat.cast_nonneg (α:=ℝ) n])
  simp only [Real.rpow_natCast] at h
  norm_num at h
  exact h

theorem KE_moments : Integrable KG R ∧ Integrable EG R ∧
    (∫ y, KG y ∂R) = 0 ∧ (∫ y, EG y ∂R) = √π/12 := by
  have K1 : KG = fun y => gauss 2 y - 9*gauss 4 y + 8*gauss 6 y - 4/3*gauss 8 y := by
    funext y; unfold KG K gauss; ring
  have E1 : EG = fun y => 1/3*gauss 2 y - 5/3*gauss 4 y + 2/3*gauss 6 y := by
    funext y; unfold EG E gauss; ring
  rw [K1,E1]
  have ik : Integrable (fun y => gauss 2 y - 9*gauss 4 y) R :=
    (gauss_int 2).sub ((gauss_int 4).const_mul _)
  have ik' : Integrable (fun y => gauss 2 y - 9*gauss 4 y + 8*gauss 6 y) R :=
    ik.add ((gauss_int 6).const_mul _)
  have ie : Integrable (fun y => 1/3*gauss 2 y - 5/3*gauss 4 y) R :=
    ((gauss_int 2).const_mul _).sub ((gauss_int 4).const_mul _)
  refine ⟨ik'.sub ((gauss_int 8).const_mul _), ie.add ((gauss_int 6).const_mul _),?_⟩
  rw [integral_sub ik' ((gauss_int 8).const_mul _),
    integral_add ik ((gauss_int 6).const_mul _),
    integral_sub (gauss_int 2) ((gauss_int 4).const_mul _),
    integral_add ie ((gauss_int 6).const_mul _),
    integral_sub ((gauss_int 2).const_mul _) ((gauss_int 4).const_mul _)]
  simp only [integral_const_mul, gauss_eval]
  norm_num
  have h1 := Gamma_add_one (s:=1/2) (by norm_num)
  have h2 := Gamma_add_one (s:=3/2) (by norm_num)
  have h3 := Gamma_add_one (s:=5/2) (by norm_num)
  have h4 := Gamma_add_one (s:=7/2) (by norm_num)
  norm_num at h1 h2 h3 h4
  rw [h4,h3,h2,h1,Gamma_one_half_eq]
  constructor <;> ring

def truncG (g H : ℝ → ℝ) (x : ℝ) :=
  (Iio x).indicator (fun y => H (y/x) * g y)

theorem scale_limit {g H : ℝ → ℝ} (hg : Integrable g R) (hc : Continuous H) :
    Tendsto (fun x : ℝ => x * ∫ v in (0:ℝ)..1, H v * g (x*v))
      atTop (𝓝 (H 0 * ∫ y, g y ∂R)) := by
  obtain ⟨b,hb⟩ := (isCompact_Icc (a:=(0:ℝ)) (b:=1)).exists_bound_of_continuousOn hc.continuousOn
  have hb0 : 0 ≤ b := (norm_nonneg _).trans (hb 0 ⟨le_rfl,zero_le_one⟩)
  have lim : Tendsto (fun x => ∫ y, truncG g H x y ∂R) atTop (𝓝 (∫ y, H 0 * g y ∂R)) := by
    apply tendsto_integral_filter_of_dominated_convergence _ _ _ (hg.norm.const_mul b)
    · apply Eventually.of_forall
      intro y
      have h : Tendsto (fun x : ℝ => y/x) atTop (𝓝 0) := tendsto_const_nhds.div_atTop tendsto_id
      apply (((hc.tendsto 0).comp h).mul (tendsto_const_nhds (x:=g y))).congr'
      filter_upwards [eventually_gt_atTop y] with x hx
      exact (Set.indicator_of_mem (show y ∈ Iio x from hx) (fun z => H (z/x)*g z)).symm
    · exact .of_forall fun x =>
        (((hc.comp (continuous_id.div_const x)).aestronglyMeasurable.mul
          hg.aestronglyMeasurable).indicator measurableSet_Iio)
    · filter_upwards [eventually_gt_atTop 0] with x hx
      filter_upwards [ae_restrict_mem (μ:=volume) measurableSet_Ioi] with y hy
      by_cases h : y ∈ Iio x
      · simp only [truncG, indicator_of_mem h,norm_mul]
        exact mul_le_mul_of_nonneg_right (hb _ ⟨div_nonneg (le_of_lt hy) hx.le,
          (div_le_one hx).mpr (le_of_lt h)⟩) (norm_nonneg _)
      · simp only [truncG, indicator_of_notMem h,norm_zero]
        exact mul_nonneg hb0 (norm_nonneg _)
  rw [integral_const_mul] at lim
  apply lim.congr'
  filter_upwards [eventually_gt_atTop 0] with x hx
  have h := intervalIntegral.integral_comp_mul_left
    (a:=0) (b:=1) (fun y => H (y/x) * g y) hx.ne'
  simp only [mul_div_cancel_left₀ _ hx.ne', mul_zero, mul_one, smul_eq_mul] at h
  rw [h, ← mul_assoc, mul_inv_cancel₀ hx.ne', one_mul, intervalIntegral.integral_of_le hx.le,
    integral_Ioc_eq_integral_Ioo, truncG, integral_indicator measurableSet_Iio, R,
    Measure.restrict_restrict measurableSet_Iio]
  congr 2
  ext z
  exact and_comm

end X6
