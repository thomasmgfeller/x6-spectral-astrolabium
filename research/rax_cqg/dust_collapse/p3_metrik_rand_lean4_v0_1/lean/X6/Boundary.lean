import X6.Limit

/-! The actual unscaled reduced integral, over u in (0,1) and q in (0,1).
    λ is written L. The positive-part window is used only in the proof. -/
noncomputable section
open Real Set Filter MeasureTheory Topology
namespace X6

def integrand (n m j : ℕ) (L u q : ℝ) :=
  let z := L * q^4 * (1 - (1-u)^2)^2
  (1-u)^m * q^n * (K (F u * z) - K z) * (1-q^j)
def moment (n m j : ℕ) (L : ℝ) :=
  ∫ u in Ioo (0:ℝ) 1, ∫ q in Ioo (0:ℝ) 1, integrand n m j L u q
def D := 8 * π * ((24 : ℝ)/π)^((3:ℝ)/2) / √6
def deltaTT (L : ℝ) := D * L^((3:ℝ)/2) * (moment 2 0 3 L / 3)
def deltaZZ (L : ℝ) := D * L^((3:ℝ)/2) * moment 4 2 1 L
def deltaXX (L : ℝ) :=
  D * L^((3:ℝ)/2) * (moment 2 0 3 L / 6 - moment 4 0 1 L / 2)

theorem D_pos : 0 < D := by unfold D; positivity

theorem sqrt_cancel {u : ℝ} (hu : 0 < u) (n : ℕ) :
    u^(-2*a n) * (√u)^(n+1) = 1 := by
  rw [sqrt_eq_rpow, ← Real.rpow_mul_natCast hu.le, ← Real.rpow_add hu]
  rw [show -2*a n + 1/2*((↑(n+1 : ℕ)) : ℝ) = 0 by unfold a; push_cast; ring,
    Real.rpow_zero]

theorem rescale_point (n m j : ℕ) {x u q : ℝ}
    (hx : 0 < x) (hu : 0 < u) (hq : q ∈ Ioo (0:ℝ) 1) :
    (x*√u) * scaled n m j x (u,(x*√u)*q) =
    x^(n+1) * integrand n m j (x^4) u q := by
  have h : 0 < x*√u := by positivity
  have he : (√u)^4 = u^2 := by rw [show 4 = 2*2 from rfl, pow_mul, sq_sqrt hu.le]
  have e : B u * ((x*√u)*q)^4 = x^4*q^4*(1-(1-u)^2)^2 := by
    unfold B
    rw [mul_pow, mul_pow, he]
    ring
  have ew : window j ((x*√u*q)/(x*√u)) = 1-q^j := by
    rw [window, mul_div_cancel_left₀ _ h.ne', max_eq_left]
    exact sub_nonneg.mpr (pow_le_one₀ hq.1.le hq.2.le)
  simp only [scaled, core, W, ang, C, ew, mul_assoc (F u) (B u), e, integrand]
  rw [mul_pow _ q n, mul_pow _ (√u) n]
  conv_rhs => rw [← one_mul (x^(n+1)*_)]; lhs; rw [← sqrt_cancel hu n]
  ring

theorem rescale_inner (n m : ℕ) {j : ℕ} (_hj : 0 < j) {x u : ℝ}
    (hx : 0 < x) (hu : 0 < u) :
    (∫ r, scaled n m j x (u,r) ∂R) =
      x^(n+1) * ∫ q in Ioo (0:ℝ) 1, integrand n m j (x^4) u q := by
  let b := x*√u
  have hb : 0 < b := by unfold b; positivity
  have hi := integral_comp_mul_left_Ioi (fun r => scaled n m j x (u,r)) 0 hb
  simp only [mul_zero, smul_eq_mul] at hi
  have hs : (∫ q in Ioi (0:ℝ), scaled n m j x (u,b*q)) =
      ∫ q in Ioo (0:ℝ) 1, scaled n m j x (u,b*q) := by
    apply setIntegral_eq_of_subset_of_forall_diff_eq_zero measurableSet_Ioi
      (fun _ h => h.1)
    intro q hq
    have h1 : 1 ≤ q := le_of_not_gt fun h => hq.2 ⟨hq.1,h⟩
    have h2 : 1 ≤ q^j := one_le_pow₀ h1
    change core n m (u,b*q) * max (1-(b*q/b)^j) 0 = 0
    rw [mul_div_cancel_left₀ _ hb.ne', max_eq_right (sub_nonpos.mpr h2), mul_zero]
  rw [hs] at hi
  unfold R
  have hi2 := congrArg (fun v => b*v) hi
  simp only [← mul_assoc, mul_inv_cancel₀ hb.ne', one_mul] at hi2
  rw [← hi2, ← integral_const_mul, ← integral_const_mul]
  exact setIntegral_congr_fun measurableSet_Ioo (fun _ h => rescale_point n m j hx hu h)

theorem rescale {n : ℕ} (hn : n ≤ 4) (m j : ℕ) (hj : 0 < j) {x : ℝ} (hx : 0 < x) :
    (∫ z, scaled n m j x z ∂μ) = x^(n+1) * moment n m j (x^4) := by
  rw [integral_prod _ (scaled_int hn m j hx), moment, ← integral_const_mul]
  exact setIntegral_congr_fun measurableSet_Ioo fun _ h => rescale_inner n m hj hx h.1

theorem moment_limit {n j : ℕ} (hn : n ≤ 4) (m : ℕ) (hj : 0 < j) :
    Tendsto (fun L : ℝ => L^(a n) * moment n m j L) atTop (𝓝 (coeff n m)) := by
  have ht := (scaled_limit hn m hj).comp (tendsto_rpow_atTop (y := 1/4) (by norm_num))
  apply ht.congr'
  filter_upwards [eventually_gt_atTop 0] with L hL
  simp only [Function.comp_apply, rescale hn m j hj (Real.rpow_pos_of_pos hL (1/4))]
  rw [← Real.rpow_mul_natCast hL.le, ← Real.rpow_mul_natCast hL.le]
  rw [show (1:ℝ)/4 * (↑(n+1 : ℕ) : ℝ) = a n by unfold a; push_cast; ring,
    show (1:ℝ)/4 * (↑(4:ℕ) : ℝ) = 1 by norm_num, Real.rpow_one]

end X6

namespace X6

def cT := D * coeff 2 0 / 3
def cZ := D * coeff 4 2
theorem signs : cT < 0 ∧ 0 < cZ :=
  ⟨div_neg_of_neg_of_pos (mul_neg_of_pos_of_neg D_pos (coeff2_neg 0)) (by norm_num),
   mul_pos D_pos (coeff4_pos 2)⟩

theorem limitTT :
    Tendsto (fun L : ℝ => deltaTT L / L^((3:ℝ)/4)) atTop (𝓝 cT) := by
  have h := moment_limit (n:=2) (j:=3) (by decide) 0 (by decide)
  apply (((tendsto_const_nhds (x:=D)).mul h).div_const 3).congr'
  filter_upwards [eventually_gt_atTop 0] with L hL
  dsimp [deltaTT]
  rw [show (3:ℝ)/2 = a 2 + 3/4 by norm_num [a], Real.rpow_add hL]
  have hn := (Real.rpow_pos_of_pos hL ((3:ℝ)/4)).ne'
  field_simp

theorem limitZZ :
    Tendsto (fun L : ℝ => deltaZZ L / L^((1:ℝ)/4)) atTop (𝓝 cZ) := by
  have h := moment_limit (n:=4) (j:=1) (by decide) 2 (by decide)
  apply ((tendsto_const_nhds (x:=D)).mul h).congr'
  filter_upwards [eventually_gt_atTop 0] with L hL
  dsimp [deltaZZ]
  rw [show (3:ℝ)/2 = a 4 + 1/4 by norm_num [a], Real.rpow_add hL]
  have hn := (Real.rpow_pos_of_pos hL ((1:ℝ)/4)).ne'
  field_simp

theorem limitXX :
    Tendsto (fun L : ℝ => deltaXX L / L^((3:ℝ)/4)) atTop (𝓝 (cT / 2)) := by
  have h := moment_limit (n:=4) (j:=1) (by decide) 0 (by decide)
  have ht := tendsto_rpow_atTop (y:=(1:ℝ)/2) (by norm_num)
  have hh := ((tendsto_const_nhds (x:=D)).mul h).div_atTop ht
  have hl := (limitTT.div_const 2).sub (hh.div_const 2)
  rw [zero_div, sub_zero] at hl
  apply hl.congr'
  filter_upwards [eventually_gt_atTop 0] with L hL
  dsimp only [deltaXX,deltaTT]
  rw [show (3:ℝ)/2 = 3/4 + 3/4 by norm_num, show a 4 = 3/4 + 1/2 by norm_num [a],
    Real.rpow_add hL, Real.rpow_add hL]
  have hn := (Real.rpow_pos_of_pos hL ((3:ℝ)/4)).ne'
  have hm := (Real.rpow_pos_of_pos hL ((1:ℝ)/2)).ne'
  field_simp
  ring

/-- Three divergences for the difference split minus full, with fixed cone depth. -/
theorem boundary_divergence :
    Tendsto deltaTT atTop atBot ∧ Tendsto deltaZZ atTop atTop ∧ Tendsto deltaXX atTop atBot := by
  have a3 := tendsto_rpow_atTop (y:=(3:ℝ)/4) (by norm_num)
  have a1 := tendsto_rpow_atTop (y:=(1:ℝ)/4) (by norm_num)
  refine ⟨(a3.atTop_mul_neg signs.1 limitTT).congr' ?_,
          (a1.atTop_mul_pos signs.2 limitZZ).congr' ?_,
          (a3.atTop_mul_neg (div_neg_of_neg_of_pos signs.1 (by norm_num)) limitXX).congr' ?_⟩
  all_goals
    filter_upwards [eventually_gt_atTop 0] with L hL
    exact mul_div_cancel₀ _ (Real.rpow_pos_of_pos hL _).ne'

end X6
