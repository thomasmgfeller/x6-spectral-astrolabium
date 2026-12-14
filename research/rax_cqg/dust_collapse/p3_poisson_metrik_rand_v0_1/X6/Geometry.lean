import X6.Majorant
/-! Volume fraction from the two cap integrals and checks of the radial mass identities. -/
noncomputable section
open Real Set MeasureTheory
namespace X6

def cap (t b s : ℝ) := (b-t*s)^2*(2*b+t*s)

def cutFraction (t : ℝ) := 1 - 8 *
    ((∫ s in (0:ℝ)..(1/2), cap t s s) +
     (∫ s in (1/2:ℝ)..(1/(1+t)), cap t (1-s) s))

theorem cap_fraction {t : ℝ} (ht : t ∈ Icc (0:ℝ) 1) :
    cutFraction t = F (1-t) := by
  let h₁ := fun s : ℝ => s^4*(t^3/4-3*t/4+1/2)
  let h₂ := fun s : ℝ => s^4*(t^3/4-3*t/4-1/2) + s^3*(2*t+2) + s^2*(-3*t/2-3) + 2*s
  have d₁ : ∀ s : ℝ, HasDerivAt h₁ (cap t s s) s := by
    intro s
    convert ((hasDerivAt_id' s).pow 4).mul_const (t^3/4-3*t/4+1/2) using 1
    unfold cap
    ring
  have d₂ : ∀ s : ℝ, HasDerivAt h₂ (cap t (1-s) s) s := by
    intro s
    have i := hasDerivAt_id' s
    convert ((((i.pow 4).mul_const (t^3/4-3*t/4-1/2)).add
      ((i.pow 3).mul_const (2*t+2))).add ((i.pow 2).mul_const (-3*t/2-3))).add
        (i.const_mul 2) using 1
    unfold cap
    ring
  unfold cutFraction F
  rw [intervalIntegral.integral_eq_sub_of_hasDerivAt (fun s _ => d₁ s)
       ((show Continuous (fun s => cap t s s) by unfold cap; fun_prop).intervalIntegrable _ _),
      intervalIntegral.integral_eq_sub_of_hasDerivAt (fun s _ => d₂ s)
       ((show Continuous (fun s => cap t (1-s) s) by unfold cap; fun_prop).intervalIntegrable _ _)]
  dsimp only [h₁,h₂]
  rw [show (2:ℝ)-(1-t) = 1+t by ring]
  have ht' : 0 < 1+t := by linarith [ht.1]
  field_simp
  ring

/-- Integrations after parallel angle averaging. -/
theorem angular_weights (q t : ℝ) :
    (∫ v in q..1, q^2*v^2) = (q^2-q^5)/3 ∧
    (∫ _v in q..1, q^2*(t*q)^2) = t^2*q^4*(1-q) ∧
    (∫ v in q..1, q^2*((v^2-q^2)/2)) = q^2*(1-q^3)/6 - q^4*(1-q)/2 := by
  have h : IntervalIntegrable (fun v : ℝ => v^2) volume q 1 :=
    (by fun_prop : Continuous (fun v : ℝ => v^2)).intervalIntegrable _ _
  constructor
  · rw [intervalIntegral.integral_const_mul, integral_pow]
    norm_num
    ring
  constructor
  · rw [intervalIntegral.integral_const, smul_eq_mul]
    ring
  · rw [intervalIntegral.integral_const_mul, intervalIntegral.integral_div,
      intervalIntegral.integral_sub h intervalIntegrable_const, integral_pow,
      intervalIntegral.integral_const, smul_eq_mul]
    norm_num
    ring

/-- A counterexample to recovering even the sign of RR from the determinant alone. -/
theorem determinant_not_enough :
    ∃ (a b c d : ℝ), (-1)*a - b^2 = -1 ∧ (-1)*c - d^2 = -1 ∧ 0 < a ∧ c < 0 := by
  exact ⟨1,0,-3,2,by norm_num⟩

def mass (r rr : ℝ) := r/2 * (1-rr)
def nullEq (tt tr rr v : ℝ) := rr - 2*v*tr + v^2*tt = 0

theorem cone_identity {tt tr rr vm vp : ℝ} (h : vm ≠ vp)
    (hm : nullEq tt tr rr vm) (hp : nullEq tt tr rr vp) :
    rr = tt * vm * vp := by
  unfold nullEq at *
  apply (mul_left_cancel₀ (sub_ne_zero.mpr h) : ∀ {x y : ℝ}, (vm-vp)*x = (vm-vp)*y → x=y)
  linear_combination vm * hp - vp * hm

theorem unit_mass {tr rr vm vp : ℝ} (r : ℝ) (h : vm ≠ vp)
    (hm : nullEq (-1) tr rr vm) (hp : nullEq (-1) tr rr vp) :
    mass r rr = r/2 * (1+vm*vp) := by
  unfold mass
  rw [cone_identity h hm hp]
  ring

theorem matched_mass {r M : ℝ} (hr : 0 < r) (hM : 0 ≤ M) :
    mass r (1-(√(2*M/r))^2) = M := by
  unfold mass
  rw [Real.sq_sqrt (by positivity)]
  field_simp
  ring

theorem buffer_safe {x y τ : ℝ} (hy : 0 ≤ y) (hl : (x+y)/2 ≤ τ) (hs : τ ≤ 0.24) :
    x-y ≤ 0.48 ∧ x-y < 0.5 := by constructor <;> linarith

end X6
