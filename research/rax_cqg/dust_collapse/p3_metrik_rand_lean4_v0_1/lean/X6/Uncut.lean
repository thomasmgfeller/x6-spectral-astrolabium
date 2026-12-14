import X6.Primitive
/-! The exact limits of the uncut reduced four-dimensional integrals. -/
noncomputable section
open Real MeasureTheory Filter Set Topology
namespace X6

theorem scale2 {g H : ℝ → ℝ} (hg : Integrable (fun y => y^2 * g (y^2)) R)
    (hc : Continuous H) :
    Tendsto (fun L : ℝ => L^((3:ℝ)/2) * ∫ v in (0:ℝ)..1, v^2 * H v * g (L*v^2))
      atTop (𝓝 (H 0 * ∫ y, y^2 * g (y^2) ∂R)) := by
  have hl : Tendsto (fun L : ℝ => √L) atTop atTop := by
    simp_rw [Real.sqrt_eq_rpow]
    exact tendsto_rpow_atTop (by norm_num)
  apply ((scale_limit hg hc).comp hl).congr'
  filter_upwards [eventually_gt_atTop 0] with L hL
  simp only [Function.comp_apply, mul_pow, Real.sq_sqrt hL.le]
  rw [show (3:ℝ)/2 = 1/2 + 1 by norm_num, Real.rpow_add hL, Real.rpow_one,
    ← Real.sqrt_eq_rpow, ← intervalIntegral.integral_const_mul,
    ← intervalIntegral.integral_const_mul]
  apply intervalIntegral.integral_congr
  intro v _
  ring

theorem faint (A B : ℝ) :
    Tendsto (fun L : ℝ => L^((3:ℝ)/2) * (exp (-L) * (A-B*L+2/3*L^2))) atTop (𝓝 0) := by
  have h (s : ℝ) : Tendsto (fun L : ℝ => L^s*exp (-L)) atTop (𝓝 0) := by
    simpa using tendsto_rpow_mul_exp_neg_mul_atTop_nhds_zero s 1 one_pos
  have l := (((h (3/2)).const_mul A).sub ((h (3/2+1)).const_mul B)).add
    ((h (3/2+↑(2:ℕ))).const_mul (2/3))
  simp only [mul_zero, sub_zero, add_zero] at l
  apply l.congr'
  filter_upwards [eventually_gt_atTop 0] with L hL
  rw [Real.rpow_add hL, Real.rpow_add hL, Real.rpow_one, Real.rpow_natCast]
  ring

def uncut (J : ℝ → ℝ) (L : ℝ) :=
  D * L^((3:ℝ)/2) / 2 * ∫ v in (0:ℝ)..1, J v * K (L*v^2)

theorem uncut_limit {H J : ℝ → ℝ} (a b c : ℝ) (hc : Continuous H)
    (hj : ∀ v ∈ Ioo (0:ℝ) 1, J v = logPart a b c v + v^2 * H v) :
    Tendsto (uncut J) atTop (𝓝 (D / 2 * (-(c * (√π/12))))) := by
  obtain ⟨ki,ei,km,em⟩ := KE_moments
  have limK := scale2 (g:=K) ki hc
  have limE := scale2 (g:=E) ei (continuous_const (y:=(1:ℝ)))
  unfold KG at km
  unfold EG at em
  simp only [km,mul_zero] at limK
  simp only [em,mul_one,one_mul] at limE
  have l := (((((faint 1 (7/3)).const_mul a).add
    ((faint (1/2) 2).const_mul b)).sub (limE.const_mul c)).add limK).const_mul (D/2)
  simp only [mul_zero,add_zero,zero_sub] at l
  apply l.congr'
  apply Eventually.of_forall
  intro L
  have eq : (∫ v in (0:ℝ)..1, J v * K (L*v^2)) =
      (∫ v in (0:ℝ)..1, logPart a b c v * K (L*v^2)) +
      (∫ v in (0:ℝ)..1, v^2*H v * K (L*v^2)) := by
    have hk : Continuous (fun v => K (L*v^2)) := by unfold K; fun_prop
    have i := ((logPart_cont a b c).mul hk).intervalIntegrable (μ:=volume) 0 1
    have j := (((continuous_id.pow 2).mul hc).mul hk).intervalIntegrable (μ:=volume) 0 1
    simp only [id_eq] at j
    rw [← intervalIntegral.integral_add i j]
    simp only [intervalIntegral.integral_of_le zero_le_one,integral_Ioc_eq_integral_Ioo]
    apply setIntegral_congr_fun measurableSet_Ioo
    intro v hv
    dsimp only
    rw [hj v hv,add_mul]
  unfold uncut
  rw [eq,eq_sub_of_add_eq (logPart_integral a b c L)]
  unfold U₀ U₁
  ring

def fullWeight (d e n v : ℝ) :=
  ((2-d*v)*√(1-v) + e*v^2*log ((1+√(1-v))/√v))/n

def rest (d e n v : ℝ) :=
  (d/2 - (2-d*v)/(2*(1+√(1-v))^2) + e*log (1+√(1-v)))/n

theorem rest_cont (d e n : ℝ) : Continuous (rest d e n) := by
  unfold rest
  fun_prop (disch := intros; positivity)

theorem decompose (d e n : ℝ) {v : ℝ} (hv : v ∈ Ioo (0:ℝ) 1) :
    fullWeight d e n v = logPart (2/n) (-(1+d)/n) (-e/(2*n)) v + v^2 * rest d e n v := by
  obtain ⟨h0,h1⟩ := hv
  have h : √(1-v) = 1-v/2-v^2/(2*(1+√(1-v))^2) := by
    have aux : v = (1-√(1-v))*(1+√(1-v)) := by
      nlinarith [Real.sq_sqrt (sub_nonneg.mpr h1.le)]
    have hh : v^2/(2*(1+√(1-v))^2) = (1-√(1-v))^2 / 2 := by
      nth_rw 1 [aux]
      field_simp
    rw [hh]
    nlinarith [Real.sq_sqrt (sub_nonneg.mpr h1.le)]
  unfold fullWeight logPart rest
  rw [Real.log_div (by positivity) (by positivity), Real.log_sqrt h0.le]
  nth_rw 1 [h]
  ring

theorem normD : D * √π = 384 := by
  have h : √(24:ℝ) = 2 * √6 := by
    rw [show (24:ℝ) = 4*6 by norm_num, Real.sqrt_mul (by norm_num)]
    rw [show (4:ℝ) = 2^2 by norm_num, Real.sqrt_sq (by norm_num : (0:ℝ) ≤ 2)]
  unfold D
  rw [show (3:ℝ)/2 = 1/2 + 1 by norm_num, Real.rpow_add (by positivity),
    Real.rpow_one, ← Real.sqrt_eq_rpow, Real.sqrt_div (by norm_num), h]
  field_simp
  ring

theorem uncut_control :
    Tendsto (uncut (fullWeight 1 (-1) 8)) atTop (𝓝 (-1)) ∧
    Tendsto (uncut (fullWeight 5 3 24)) atTop (𝓝 1) := by
  have hh (d e n : ℝ) := uncut_limit (J:=fullWeight d e n) (2/n) (-(1+d)/n) (-e/(2*n))
    (rest_cont d e n) (fun _ hv => decompose d e n hv)
  constructor
  · convert hh 1 (-1) 8 using 2
    linear_combination normD / 384
  · convert hh 5 3 24 using 2
    linear_combination -normD / 384

theorem split_divergence :
    Tendsto (fun L => uncut (fullWeight 1 (-1) 8) L + deltaTT L) atTop atBot ∧
    Tendsto (fun L => uncut (fullWeight 5 3 24) L + deltaZZ L) atTop atTop ∧
    Tendsto (fun L => uncut (fullWeight 5 3 24) L + deltaXX L) atTop atBot :=
  ⟨uncut_control.1.add_atBot boundary_divergence.1,
    uncut_control.2.add_atTop boundary_divergence.2.1,
    uncut_control.2.add_atBot boundary_divergence.2.2⟩
end X6
