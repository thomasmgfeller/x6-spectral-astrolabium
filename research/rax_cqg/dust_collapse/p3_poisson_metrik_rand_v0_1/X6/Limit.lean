import X6.Majorant
/-! Dominated convergence and the signs of the limit integrals. -/
noncomputable section
open Real Set Filter MeasureTheory Topology
namespace X6

abbrev U : Measure ℝ := volume.restrict (Ioo 0 1)
abbrev R : Measure ℝ := volume.restrict (Ioi 0)
abbrev μ := U.prod R

theorem domain : ∀ᵐ z ∂μ, z.1 ∈ Ioo (0:ℝ) 1 ∧ 0 < z.2 := by
  unfold μ U R
  rw [Measure.prod_restrict]
  exact ae_restrict_mem (measurableSet_Ioo.prod measurableSet_Ioi)

def window (j : ℕ) (q : ℝ) := max (1-q^j) 0
def ang (n m : ℕ) (u : ℝ) := (1-u)^m * u^(-2*a n)
def core (n m : ℕ) (z : ℝ × ℝ) :=
  ang n m z.1 * (W n (C z.1) z.2 - W n (B z.1) z.2)
def bound (n : ℕ) (z : ℝ × ℝ) :=
  z.1 ^ (2-2*a n) * rad n z.2
def scaled (n m j : ℕ) (x : ℝ) (z : ℝ × ℝ) :=
  core n m z * window j (z.2 / (x * √z.1))
def coeff (n m : ℕ) := ∫ z, core n m z ∂μ

theorem core_bound (n m : ℕ) {z : ℝ × ℝ} (hz : z.1 ∈ Ioo (0:ℝ) 1 ∧ 0 < z.2) :
    ‖core n m z‖ ≤ bound n z := by
  rcases z with ⟨u,r⟩
  rcases hz with ⟨hu,hr⟩
  change u ∈ Ioo (0:ℝ) 1 at hu
  change 0 < r at hr
  have hu0 := hu.1
  have ht : 0 < 1-u := sub_pos.mpr hu.2
  have ha : (1-u)^m ≤ 1 := pow_le_one₀ ht.le (by linarith)
  change ‖ang n m u * (W n (C u) r - W n (B u) r)‖ ≤ u^(2-2*a n)*rad n r
  unfold ang W
  rw [Real.norm_eq_abs, ← mul_sub, abs_mul, abs_of_pos (by positivity), abs_mul,
      abs_of_pos (pow_pos hr n)]
  have h := kernelDiff (r := r) hu
  apply le_trans (mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left h
    (pow_pos hr n).le) (by positivity))
  apply le_trans (mul_le_mul_of_nonneg_right
    (mul_le_mul_of_nonneg_right ha (Real.rpow_nonneg hu0.le _)) (by unfold poly; positivity))
  unfold rad
  rw [sub_eq_add_neg, Real.rpow_add hu0, Real.rpow_two]
  ring_nf
  exact le_rfl

theorem bound_int {n : ℕ} (hn : n ≤ 4) : Integrable (bound n) μ := by
  have e : -1 < 2-2*a n := by
    unfold a
    have hn' : (n:ℝ) ≤ 4 := by exact_mod_cast hn
    linarith
  exact ((intervalIntegral.integrableOn_Ioo_rpow_iff zero_lt_one).2 e).mul_prod (rad_int n)

theorem core_meas (n m : ℕ) : Measurable (core n m) := by
  unfold core ang W K C F B
  fun_prop

theorem core_int {n : ℕ} (hn : n ≤ 4) (m : ℕ) : Integrable (core n m) μ := by
  exact (bound_int hn).mono' (core_meas n m).aestronglyMeasurable
    (domain.mono fun _ hz => core_bound n m hz)

theorem window_bound (j : ℕ) {q : ℝ} (h : 0 ≤ q) : |window j q| ≤ 1 := by
  rw [abs_of_nonneg (le_max_right _ _)]
  exact max_le (sub_le_self _ (pow_nonneg h _)) zero_le_one

theorem scaled_meas (n m j : ℕ) (x : ℝ) : Measurable (scaled n m j x) := by
  exact (core_meas n m).mul (show Measurable (fun z : ℝ × ℝ =>
    window j (z.2 / (x * √z.1))) by unfold window; fun_prop)

theorem scaled_bound (n m j : ℕ) {x : ℝ} (hx : 0 < x) :
    ∀ᵐ z ∂μ, ‖scaled n m j x z‖ ≤ bound n z := by
  filter_upwards [domain] with z hz
  unfold scaled
  rw [norm_mul, Real.norm_eq_abs (window _ _)]
  exact (mul_le_of_le_one_right (norm_nonneg _)
    (window_bound j (div_nonneg hz.2.le (by positivity)))).trans (core_bound n m hz)

theorem scaled_int {n : ℕ} (hn : n ≤ 4) (m j : ℕ) {x : ℝ} (hx : 0 < x) :
    Integrable (scaled n m j x) μ :=
  (bound_int hn).mono' (scaled_meas n m j x).aestronglyMeasurable (scaled_bound n m j hx)

theorem scaled_limit {n j : ℕ} (hn : n ≤ 4) (m : ℕ) (hj : 0 < j) :
    Tendsto (fun x => ∫ z, scaled n m j x z ∂μ) atTop (𝓝 (coeff n m)) := by
  apply tendsto_integral_filter_of_dominated_convergence (bound n)
    (.of_forall fun x => (scaled_meas n m j x).aestronglyMeasurable)
    ((eventually_gt_atTop 0).mono fun _ hx => scaled_bound n m j hx) (bound_int hn)
  filter_upwards [domain] with z hz
  have he : Tendsto (fun x : ℝ => x * √z.1) atTop atTop :=
    tendsto_id.atTop_mul_const (sqrt_pos_of_pos hz.1.1)
  have hq : Tendsto (fun x : ℝ => z.2 / (x * √z.1)) atTop (𝓝 0) :=
    tendsto_const_nhds.div_atTop he
  have hc := ((tendsto_const_nhds (x := (1:ℝ))).sub (hq.pow j)).max
    (tendsto_const_nhds (x := (0:ℝ)))
  simpa only [scaled, window, zero_pow hj.ne', sub_zero, max_eq_left zero_le_one, mul_one]
    using (tendsto_const_nhds (x := core n m z)).mul hc

end X6

namespace X6

def slice (n m : ℕ) (u : ℝ) := ∫ r, core n m (u,r) ∂R

theorem slice_val {u : ℝ} (hu : u ∈ Ioo (0:ℝ) 1) (n m : ℕ) :
    slice n m u = P (a n) * (ang n m u * (J n (C u) - J n (B u))) := by
  obtain ⟨hc,hcb,_⟩ := factors hu
  have cp : 0 < C u := by linarith
  have bp := cp.trans hcb
  simp only [slice, core, R]
  rw [integral_const_mul, integral_sub (W_int n cp) (W_int n bp),
    kernelMoment n cp, kernelMoment n bp]
  ring

theorem slice_factor_pos {u : ℝ} (hu : u ∈ Ioo (0:ℝ) 1) (n m : ℕ) :
    0 < ang n m u * (J n (C u) - J n (B u)) := by
  obtain ⟨hc,hcb,_⟩ := factors hu
  exact mul_pos (mul_pos (pow_pos (sub_pos.mpr hu.2) _) (Real.rpow_pos_of_pos hu.1 _))
    (sub_pos.mpr (J_strict n (by linarith) hcb))

theorem strictIntegral {f : ℝ → ℝ} (hi : Integrable f U)
    (hp : ∀ u ∈ Ioo (0:ℝ) 1, 0 < f u) : 0 < ∫ u, f u ∂U := by
  have hn : 0 ≤ᶠ[ae U] f := by
    filter_upwards [ae_restrict_mem (μ := volume) measurableSet_Ioo] with u hu
    exact (hp u hu).le
  apply (setIntegral_pos_iff_support_of_nonneg_ae hn hi).2
  have e : Function.support f ∩ Ioo 0 1 = Ioo 0 1 :=
    inter_eq_right.mpr fun u hu => (hp u hu).ne'
  rw [e, Real.volume_Ioo, sub_zero]
  exact ENNReal.ofReal_pos.mpr zero_lt_one

theorem coeff_formula {n : ℕ} (hn : n ≤ 4) (m : ℕ) :
    coeff n m = P (a n) * ∫ u in Ioo (0:ℝ) 1,
      ang n m u * (J n (C u) - J n (B u)) := by
  rw [coeff, integral_prod _ (core_int hn m), ← integral_const_mul]
  exact setIntegral_congr_fun measurableSet_Ioo (fun _ h => slice_val h _ _)

theorem coeff2_neg (m : ℕ) : coeff 2 m < 0 := by
  have hi := core_int (n:=2) (by decide) m
  rw [coeff, integral_prod _ hi]
  have h : 0 < ∫ u, -slice 2 m u ∂U := by
    apply strictIntegral (f:=fun u => -slice 2 m u) hi.integral_prod_left.neg
    intro u hu
    rw [slice_val hu]
    exact neg_pos.mpr (mul_neg_of_neg_of_pos (by norm_num [P,a]) (slice_factor_pos hu _ _))
  rw [integral_neg] at h
  exact neg_pos.mp h

theorem coeff4_pos (m : ℕ) : 0 < coeff 4 m := by
  have hi := core_int (n:=4) (by decide) m
  rw [coeff, integral_prod _ hi]
  apply strictIntegral (f:=slice 4 m) hi.integral_prod_left
  intro u hu
  rw [slice_val hu]
  exact mul_pos (by norm_num [P,a]) (slice_factor_pos hu _ _)

end X6
