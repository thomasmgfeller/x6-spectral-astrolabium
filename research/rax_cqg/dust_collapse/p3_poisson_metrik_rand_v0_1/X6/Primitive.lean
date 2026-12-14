import X6.Gauss
/-! The sole surviving logarithmic term of the uncut cone. -/
noncomputable section
open Real MeasureTheory Filter Set Topology
namespace X6

def U₀ (z : ℝ) := exp (-z) * (1 - 7/3*z + 2/3*z^2)
def U₁ (z : ℝ) := exp (-z) * (1/2 - 2*z + 2/3*z^2)

theorem prim1 (L v : ℝ) :
    HasDerivAt (fun t => t^1 * U₀ (L*t^2)) (v^0 * K (L*v^2)) v := by
  have i := hasDerivAt_id' v
  have z := (i.pow 2).const_mul L
  have p := ((hasDerivAt_const v (1:ℝ)).sub (z.const_mul (7/3))).add
    ((z.pow 2).const_mul (2/3))
  convert (i.pow 1).mul (z.neg.exp.mul p) using 1
  simp only [K, Pi.neg_apply, Pi.mul_apply, Pi.add_apply, Pi.sub_apply, Pi.pow_apply]
  norm_num
  ring

theorem prim2 (L v : ℝ) :
    HasDerivAt (fun t => t^2 * U₁ (L*t^2)) (v^1 * K (L*v^2)) v := by
  have i := hasDerivAt_id' v
  have z := (i.pow 2).const_mul L
  have p := ((hasDerivAt_const v (1/2:ℝ)).sub (z.const_mul (2))).add
    ((z.pow 2).const_mul (2/3))
  convert (i.pow 2).mul (z.neg.exp.mul p) using 1
  simp only [K, Pi.neg_apply, Pi.mul_apply, Pi.add_apply, Pi.sub_apply, Pi.pow_apply]
  norm_num
  ring

theorem prim3 (L v : ℝ) :
    HasDerivAt (fun t => t^3 * E (L*t^2)) (v^2 * K (L*v^2)) v := by
  have i := hasDerivAt_id' v
  have z := (i.pow 2).const_mul L
  have p := ((hasDerivAt_const v (1/3:ℝ)).sub (z.const_mul (5/3))).add
    ((z.pow 2).const_mul (2/3))
  convert (i.pow 3).mul (z.neg.exp.mul p) using 1
  simp only [K, Pi.neg_apply, Pi.mul_apply, Pi.add_apply, Pi.sub_apply, Pi.pow_apply]
  norm_num
  ring

def logPart (a b c v : ℝ) := a + b*v + c*v*(v*log v)
def prim (a b c L v : ℝ) :=
  a*(v^1 * U₀ (L*v^2)) + b*(v^2 * U₁ (L*v^2)) + c*((v^3 * E (L*v^2))*log v)

theorem logPart_cont (a b c : ℝ) : Continuous (logPart a b c) :=
  (continuous_const.add (continuous_const.mul continuous_id)).add
    ((continuous_const.mul continuous_id).mul Real.continuous_mul_log)

theorem prim_cont (a b c L : ℝ) : Continuous (prim a b c L) := by
  have h : prim a b c L = fun v =>
      a*(v^1 * U₀ (L*v^2)) + b*(v^2 * U₁ (L*v^2)) + c*(v^2*E (L*v^2)*(v*log v)) := by
    funext v; unfold prim; ring
  rw [h]
  apply Continuous.add
  · unfold U₀ U₁; fun_prop
  · apply Continuous.mul continuous_const
    apply Continuous.mul _ Real.continuous_mul_log
    unfold E; fun_prop

theorem prim_deriv (a b c L : ℝ) {v : ℝ} (hv : 0 < v) :
    HasDerivAt (prim a b c L) (logPart a b c v * K (L*v^2) + c * (v^2 * E (L*v^2))) v := by
  convert (((prim1 L v).const_mul a).add ((prim2 L v).const_mul b)).add
    (((prim3 L v).mul (Real.hasDerivAt_log hv.ne')).const_mul c) using 1
  unfold logPart
  field_simp
  ring

theorem logPart_integral (a b c L : ℝ) :
    (∫ v in (0:ℝ)..1, logPart a b c v * K (L*v^2)) +
    c * (∫ v in (0:ℝ)..1, v^2 * E (L*v^2)) = a*U₀ L + b*U₁ L := by
  have i := ((logPart_cont a b c).mul (show Continuous (fun v => K (L*v^2)) by
    unfold K; fun_prop)).intervalIntegrable (μ:=volume) 0 1
  have j := (show Continuous (fun v : ℝ => v^2 * E (L*v^2)) by
    unfold E; fun_prop).intervalIntegrable (μ:=volume) 0 1
  have h := intervalIntegral.integral_eq_sub_of_hasDerivAt_of_le
    (f':=fun v => logPart a b c v * K (L*v^2) + c * (v^2 * E (L*v^2)))
    zero_le_one (prim_cont a b c L).continuousOn
    (fun _ hv => prim_deriv a b c L hv.1) (i.add (j.const_mul c))
  rw [intervalIntegral.integral_add i (j.const_mul c),intervalIntegral.integral_const_mul] at h
  simpa [prim] using h
end X6
