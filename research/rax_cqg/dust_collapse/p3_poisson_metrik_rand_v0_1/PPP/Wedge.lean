import PPP.Reduction
/-! Leading angular integral of a smooth radial wedge. d=false for full,
    d=true when intermediate points are confined to the source side. -/
noncomputable section
open Real Set Filter MeasureTheory Topology X6
namespace PPP.Wedge
open PPP.Square (shape)
def δ (d : Bool) : ℝ := if d then 1 else 0
def slope (d : Bool) (t : ℝ) := 1 - δ d * t
def response (d : Bool) (g : ℝ → ℝ) (L : ℝ) :=
  L^2 * ∫ t in (0:ℝ)..1, g t * exp (-(L*shape d t)) * (1-L*shape d t)
theorem shape_bounds (d : Bool) {t : ℝ} (ht : t ∈ Icc (0:ℝ) 1) :
    t/2 ≤ shape d t ∧ shape d t ≤ t := by
  cases d <;> simp only [shape,Bool.false_eq_true,↓reduceIte,f] <;>
    constructor <;> nlinarith [ht.1,ht.2]

theorem slope_limit (d : Bool) :
    Tendsto (response d (slope d)) atTop (𝓝 0) := by
  have hp : 0 < shape d 1 := lt_of_lt_of_le (by norm_num : (0:ℝ)<1/2)
    (shape_bounds d (right_mem_Icc.mpr zero_le_one)).1
  have h := (tendsto_rpow_mul_exp_neg_mul_atTop_nhds_zero 2 (shape d 1) hp).mul_const (shape d 1)
  rw [zero_mul] at h
  apply h.congr'
  filter_upwards with L
  have hd (t : ℝ) : HasDerivAt (shape d) (slope d t) t := by
    have i := hasDerivAt_id' t
    cases d
    · simpa [shape,slope,δ] using i
    · simpa [shape,slope,δ,f] using i.sub ((i.pow 2).div_const 2)
  have der (t : ℝ) : HasDerivAt (fun u => shape d u * exp (-(L * shape d u)))
      (slope d t * exp (-(L*shape d t)) * (1-L*shape d t)) t := by
    convert (hd t).mul (((hd t).const_mul L).neg.exp) using 1
    simp only [Pi.neg_apply]
    ring
  have hc : Continuous (shape d) := continuous_iff_continuousAt.mpr fun t => (hd t).continuousAt
  unfold response
  rw [intervalIntegral.integral_eq_sub_of_hasDerivAt (fun t _ => der t)
    ((show Continuous (fun t => slope d t * exp (-(L*shape d t)) * (1-L*shape d t)) by
      unfold slope; fun_prop).intervalIntegrable _ _)]
  rw [show shape d 0 = 0 by cases d <;> norm_num [shape,f],zero_mul,sub_zero,
    show (2:ℝ)=↑(2:ℕ) by norm_num,Real.rpow_natCast]
  rw [show -(L * shape d 1) = -shape d 1 * L by ring]
  ring

theorem shape_cont (d : Bool) : Continuous (shape d) := by
  cases d <;> change Continuous (fun t => shape _ t) <;> simp only [shape,Bool.false_eq_true,↓reduceIte,f] <;> fun_prop

theorem residual_limit (d : Bool) :
    Tendsto (response d (fun t => t^2)) atTop (𝓝 0) := by
  let G := fun L t : ℝ => L^2 * (t^2 * exp (-(L*shape d t)) * (1-L*shape d t))
  have hc := shape_cont d
  have h : Tendsto (fun L => ∫ t, G L t ∂U) atTop (𝓝 (∫ _t, (0:ℝ) ∂U)) := by
    apply tendsto_integral_filter_of_dominated_convergence (fun _ => (32:ℝ))
    · filter_upwards with L
      exact (show Continuous (G L) by unfold G; fun_prop).aestronglyMeasurable
    · filter_upwards [eventually_gt_atTop 0] with L hL
      filter_upwards [ae_restrict_mem (μ:=volume) measurableSet_Ioo] with t ht
      have hf := (shape_bounds d (Ioo_subset_Icc_self ht)).1
      let x := L*shape d t
      have ht0 : 0 < t := ht.1
      have hx : 0 ≤ x := mul_nonneg hL.le (by linarith)
      have he : L^2*t^2 ≤ 4*x^2 := by
        have hh : L*t ≤ 2*x := by unfold x; nlinarith
        nlinarith [sq_nonneg (2*x-L*t),mul_nonneg (show 0 ≤ L*t by positivity)
          (sub_nonneg.mpr hh)]
      have p₂ := Real.pow_div_factorial_le_exp x hx 2
      have p₃ := Real.pow_div_factorial_le_exp x hx 3
      norm_num [Nat.factorial] at p₂ p₃
      unfold G
      rw [Real.norm_eq_abs,abs_mul,abs_of_nonneg (sq_nonneg _),abs_mul,
          abs_of_nonneg (mul_nonneg (sq_nonneg _) (exp_pos _).le),exp_neg]
      change L^2 * (t^2 * (exp x)⁻¹ * |1-x|) ≤ 32
      rw [show L^2 * (t^2 * (exp x)⁻¹ * |1-x|) = L^2*t^2*|1-x| / exp x by ring,
          div_le_iff₀ (exp_pos _)]
      calc
        _ ≤ 4*x^2*(1+x) := mul_le_mul he (abs_le.mpr ⟨by linarith,by linarith⟩)
            (abs_nonneg _) (by positivity)
        _ ≤ _ := by linarith
    · exact integrable_const _
    · filter_upwards [ae_restrict_mem (μ:=volume) measurableSet_Ioo] with t ht
      have hp : 0 < shape d t := lt_of_lt_of_le (half_pos ht.1)
        (shape_bounds d (Ioo_subset_Icc_self ht)).1
      have aux (n : ℕ) := tendsto_rpow_mul_exp_neg_mul_atTop_nhds_zero n (shape d t) hp
      simp only [Real.rpow_natCast] at aux
      have l := ((aux 2).mul_const (t^2)).sub ((aux 3).mul_const (t^2*shape d t))
      simp only [zero_mul,sub_zero] at l
      apply l.congr'
      filter_upwards with L
      unfold G
      rw [show -(L * shape d t) = -shape d t * L by ring]
      ring
  simp only [integral_zero] at h
  apply h.congr'
  filter_upwards with L
  unfold response U G
  rw [intervalIntegral.integral_of_le zero_le_one,integral_Ioc_eq_integral_Ioo,integral_const_mul]

theorem base_limit (d : Bool) :
    Tendsto (response d (fun t => (1-t)^2)) atTop (𝓝 (2-δ d)) := by
  cases d
  · have h := full_limit.const_mul 2
    rw [mul_one] at h
    rw [show 2-δ false = 2 by norm_num [δ]]
    apply h.congr'
    filter_upwards with L
    simp only [response,rrFull,shape,weight,Bool.false_eq_true,↓reduceIte]
    ring
  · have h := split_limit.const_mul 2
    rw [show 2*((1:ℝ)/2) = 2 - δ true by norm_num [δ]] at h
    apply h.congr'
    filter_upwards with L
    simp only [response,rrSplit,shape,weight,↓reduceIte]
    ring

theorem linearity (d : Bool) (u v : ℝ → ℝ) (hu : Continuous u) (hv : Continuous v)
    (a L : ℝ) :
    response d (fun t => a*u t + v t) L =
      a*response d u L + response d v L := by
  have hc := shape_cont d
  unfold response
  have i (f : ℝ → ℝ) (hf : Continuous f) :
      IntervalIntegrable (fun t => f t * exp (-(L*shape d t)) * (1-L*shape d t)) volume 0 1 :=
    (show Continuous _ by fun_prop).intervalIntegrable _ _
  simp_rw [add_mul,mul_assoc a]
  rw [intervalIntegral.integral_add ((i u hu).const_mul a) (i v hv),
    intervalIntegral.integral_const_mul]
  ring

theorem polynomial_limit (d : Bool) (a b c : ℝ) :
    Tendsto (response d (fun t => a+b*t+c*t^2)) atTop (𝓝 (-b-δ d*a)) := by
  let A := (-b-δ d*a)/(2-δ d)
  have hl : A*(2-δ d) = -b-δ d*a := by
    exact div_mul_cancel₀ _ (by cases d <;> norm_num [δ])
  have ha := ((base_limit d).const_mul A).add
    (((slope_limit d).const_mul (a-A)).add ((residual_limit d).const_mul (c-A)))
  rw [hl,mul_zero,mul_zero,add_zero,add_zero] at ha
  apply ha.congr'
  filter_upwards with L
  have hs : Continuous (slope d) := by unfold slope; fun_prop
  have hp : (fun t : ℝ => a+b*t+c*t^2) =
      fun t => A*(1-t)^2 + ((a-A)*slope d t + (c-A)*t^2) := by
    funext t
    unfold slope
    linear_combination t * hl
  rw [hp,linearity d _ _ (by fun_prop) (by fun_prop),linearity d _ _ hs (by fun_prop)]
  have h := linearity d (fun t => t^2) (fun _ => 0) (by fun_prop) continuous_const (c-A) L
  have zero : response d (fun _ => 0) L = 0 := by simp [response]
  simp only [zero,add_zero] at h
  rw [h]

/-- The two tangent polynomials obtained from the gradients (a,b),(c,e). -/
def two (d : Bool) (a b c e L : ℝ) :=
  response d (fun t => a*c+(a*e+b*c)*t+b*e*t^2) L +
  response d (fun t => b*e+(a*e+b*c)*t+a*c*t^2) L

theorem tangent_limit (d : Bool) (a b c e : ℝ) :
    Tendsto (two d a b c e) atTop (𝓝 (-2*(a*e+b*c)-δ d*(a*c+b*e))) := by
  have h := (polynomial_limit d (a*c) (a*e+b*c) (b*e)).add
    (polynomial_limit d (b*e) (a*e+b*c) (a*c))
  convert h using 2
  ring

theorem defect (a b : ℝ) :
    (-2*(a*b+b*a)-δ true*(a*a+b*b)) - (-2*(a*b+b*a)-δ false*(a*a+b*b)) =
      -(a^2+b^2) := by
  norm_num [δ]
  ring

theorem os_components (d : Bool) (s : ℝ) :
    Tendsto (two d (-1/2) (-1/2) (-1/2) (-1/2)) atTop (𝓝 (-1-δ d/2)) ∧
    Tendsto (two d (-1/2) (-1/2) ((s+1)/2) ((s-1)/2)) atTop (𝓝 (s+δ d*s/2)) ∧
    Tendsto (two d ((s+1)/2) ((s-1)/2) ((s+1)/2) ((s-1)/2))
      atTop (𝓝 (1-s^2-δ d*(1+s^2)/2)) := by
  refine ⟨?_,?_,?_⟩
  · convert tangent_limit d (-1/2) (-1/2) (-1/2) (-1/2) using 2
    ring
  · convert tangent_limit d (-1/2) (-1/2) ((s+1)/2) ((s-1)/2) using 2
    ring
  · convert tangent_limit d ((s+1)/2) ((s-1)/2) ((s+1)/2) ((s-1)/2) using 2
    ring

/-- Conditional transfer. The vanishing curved-minus-tangent remainder
    is established analytically in the report. -/
theorem os_mass (d : Bool) {r s M : ℝ} (hm : r*s^2 = 2*M) (rr : ℝ → ℝ)
    (h : Tendsto (fun L => rr L - two d ((s+1)/2) ((s-1)/2) ((s+1)/2) ((s-1)/2) L)
      atTop (𝓝 0)) :
    Tendsto (fun L => mass r (rr L)) atTop (𝓝 (M+δ d*(r/4+M/2))) := by
  have hx := h.add (os_components d s).2.2
  simp only [sub_add_cancel,zero_add] at hx
  have ha := ((tendsto_const_nhds (x:=(1:ℝ))).sub hx).const_mul (r/2)
  unfold mass
  convert ha using 2
  linear_combination -(1/2+δ d/4) * hm
end PPP.Wedge
