import PPP.Reduction
/-! From a Poisson cloud on the actual square to the mean mass at r=10. -/
noncomputable section
open MeasureTheory Set Real Filter Topology X6
namespace PPP.Square
attribute [local instance] unif

def radialField := cube.indicator (fun p : Pt => ((p.1-p.2)/2)^2)
theorem fields_meas : Measurable radialField :=
  (show Measurable (fun p : Pt => ((p.1-p.2)/2)^2) by fun_prop).indicator
    (measurableSet_Ioo.prod measurableSet_Ioo)
theorem fields_bound (x : Pt) : ‖radialField x‖ ≤ 1 := by
  unfold radialField
  by_cases h : x ∈ cube
  · rw [indicator_of_mem h, Real.norm_eq_abs,abs_of_nonneg (sq_nonneg _)]
    have h₁ : ((x.1-x.2)/2) ≤ 1 := by linarith [h.1.2,h.2.1]
    have h₂ : -1 ≤ ((x.1-x.2)/2) := by linarith [h.1.1,h.2.2]
    nlinarith
  · simp [h]

def rr (s : Bool) (N L : ℝ) (c : Config Pt) :=
  (4*L) * weighted (cut s) radialField (L/N) b₂ c

theorem rr_mean {N L : ℝ} (hn : 0 < N) (hl : 0 < L) (h : L ≤ N) (s : Bool) :
    (∫ c, rr s N L c ∂process law N) = radialMean (shape s) L := by
  have H := bd2_mean law hn hl h (W:=1/2) (by norm_num) (cut_meas s) fields_meas fields_bound
  rw [show 2*N*(1/2) = N by ring,show (2:ℝ)*(1/2) = 1 by norm_num,one_mul] at H
  have a : ∀ᵐ z ∂law, z ∈ cube := by
    rw [law,U,Measure.prod_restrict]
    exact ae_restrict_mem (measurableSet_Ioo.prod measurableSet_Ioo)
  have eq : (∫ x, K₂ (2*L*vol law (cut s) (1/2) x) * radialField x ∂law) =
      ∫ x, kernelField s L x ∂law := by
    apply integral_congr_ae
    filter_upwards [a] with x hx
    rcases x with ⟨u,v⟩
    unfold radialField kernelField vol
    rw [indicator_of_mem hx,area_eq s hx.1 hx.2]
    rw [show 2*L*(1/2*area s u v) = L*area s u v by ring]
  rw [eq,diagonal] at H
  unfold rr radialMean
  simp_rw [intervalIntegral.integral_of_le zero_le_one,integral_Ioc_eq_integral_Ioo]
  rw [H]
  unfold U
  ring

def sampledMass (s : Bool) (N L : ℝ) (c : Config Pt) := mass 10 (rr s N L c)
def meanMass (s : Bool) (N L : ℝ) := ∫ c, sampledMass s N L c ∂process law N

theorem exact_mass {N L : ℝ} (hn : 0 < N) (hl : 0 < L) (h : L ≤ N) (s : Bool) :
    meanMass s N L = mass 10 (radialMean (shape s) L) := by
  haveI := process_prob law hn.le
  have hp : L/N ∈ Icc (0:ℝ) 1 := ⟨(div_pos hl hn).le,(div_le_one hn).mpr h⟩
  have hi : Integrable (rr s N L) (process law N) := by
    unfold rr weighted
    apply Integrable.const_mul
    apply integrable_finset_sum
    intro j _
    exact (read_int law hn.le (cut_meas s) fields_meas fields_bound hp j).const_mul _
  unfold meanMass sampledMass mass
  rw [integral_const_mul,integral_sub (integrable_const _) hi,rr_mean hn hl h]
  simp

theorem mass_limit (N : ℝ → ℝ) (hN : ∀ᶠ L in atTop, L ≤ N L) :
    Tendsto (fun L => meanMass false (N L) L) atTop (𝓝 0) ∧
    Tendsto (fun L => meanMass true (N L) L) atTop (𝓝 (5/2)) := by
  constructor
  · apply mass_control.1.congr'
    filter_upwards [eventually_gt_atTop 0,hN] with L hL h
    exact (exact_mass (hL.trans_le h) hL h false).symm
  · apply mass_control.2.congr'
    filter_upwards [eventually_gt_atTop 0,hN] with L hL h
    exact (exact_mass (hL.trans_le h) hL h true).symm
end PPP.Square
