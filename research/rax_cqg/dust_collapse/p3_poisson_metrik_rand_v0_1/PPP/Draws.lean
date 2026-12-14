import PPP.Weights
/-! Given N=n, the positions are independent with law μ. A binomial window
score is the conditional probability of a marked count, given these points. -/
noncomputable section
open MeasureTheory Set
namespace PPP
variable {X : Type*} [MeasurableSpace X]
abbrev iid (μ : Measure X) (n : ℕ) := Measure.pi (fun _ : Fin n => μ)
def count (I : Set X) {n : ℕ} (x : Fin n → X) :=
  ∑ i, I.indicator (fun _ => (1:ℕ)) (x i)

theorem count_meas {I : Set X} (h : MeasurableSet I) (n : ℕ) :
    Measurable (fun x : Fin n → X => count I x) := by
  exact Finset.measurable_fun_sum _ (fun i _ =>
    (measurable_const.indicator h).comp (measurable_pi_apply i))

variable (μ : Measure X) [IsProbabilityMeasure μ]
theorem bin_int {I : Set X} (h : MeasurableSet I)
    {p : ℝ} (hp : p ∈ Icc (0:ℝ) 1) (n j : ℕ) :
    Integrable (fun x => bin p (count I x) j) (iid μ n) := by
  apply Integrable.of_bound
    (((measurable_of_countable (fun k => bin p k j)).comp (count_meas h n)).aestronglyMeasurable) 1
  exact .of_forall fun x => by
    simp only [Function.comp_apply]
    rw [Real.norm_eq_abs,abs_of_nonneg (bin_range hp _ _).1]
    exact (bin_range hp _ _).2

theorem add_point {I : Set X} (h : MeasurableSet I) (g : ℕ → ℝ) (k : ℕ) :
    (∫ y, g (I.indicator (fun _ => (1:ℕ)) y + k) ∂μ) =
      (1-μ.real I)*g k + μ.real I*g (k+1) := by
  have eq : (fun y => g (I.indicator (fun _ => (1:ℕ)) y + k)) =
      fun y => g k + I.indicator (fun _ => g (k+1)-g k) y := by
    funext y
    by_cases hy : y ∈ I
    · simp [hy,Nat.add_comm]
    · simp [hy]
  rw [eq,integral_add (integrable_const _) ((integrable_const _).indicator h),
    integral_indicator_const _ h,integral_const]
  simp [smul_eq_mul]
  ring

theorem mark_integral {I : Set X} (h : MeasurableSet I)
    {p : ℝ} (hp : p ∈ Icc (0:ℝ) 1) (n j : ℕ) :
    (∫ x, bin p (count I x) j ∂iid μ n) = bin (μ.real I*p) n j := by
  induction n generalizing j with
  | zero =>
    simp [count, bin]
    cases j <;> simp
  | succ n ih =>
    let e := MeasurableEquiv.piFinSuccAbove (fun _ : Fin (n+1) => X) 0
    have he : MeasurePreserving e (iid μ (n+1)) (μ.prod (iid μ n)) :=
      measurePreserving_piFinSuccAbove (fun _ => μ) 0
    let f := fun z : X × (Fin n → X) =>
      bin p (I.indicator (fun _ => (1:ℕ)) z.1 + count I z.2) j
    have hf : (fun x : Fin (n+1) → X => bin p (count I x) j) = f ∘ e := by
      funext x
      simp only [count,Fin.sum_univ_succ,Function.comp_apply,f,e,
        MeasurableEquiv.piFinSuccAbove_apply]
      change _ = bin p (I.indicator (fun _ => (1:ℕ)) (x 0) + ∑ i : Fin n, I.indicator (fun _ => (1:ℕ)) (x ((0:Fin (n+1)).succAbove i))) j
      simp
    have i := bin_int μ h hp (n+1) j
    rw [hf] at i ⊢
    have fi := he.symm.integrable_comp_of_integrable i
    have hfi : Integrable f (μ.prod (iid μ n)) := by
      simpa [Function.comp_def] using fi
    change (∫ x, f (e x) ∂iid μ (n+1)) = _
    rw [he.integral_comp',integral_prod_symm f hfi]
    have hstep (x : Fin n → X) :
        (∫ y, f (y,x) ∂μ) = (1-μ.real I)*bin p (count I x) j +
          μ.real I*bin p (count I x+1) j :=
      add_point μ h (fun k => bin p k j) (count I x)
    simp_rw [hstep]
    cases j with
    | zero =>
      simp_rw [bin_step0 p]
      rw [integral_add ((bin_int μ h hp n 0).const_mul _)
        (((bin_int μ h hp n 0).const_mul _).const_mul _)]
      simp_rw [integral_const_mul,ih]
      rw [bin_step0]
      ring
    | succ j =>
      simp_rw [bin_step p]
      have i1 := bin_int μ h hp n (j+1)
      have i2 := bin_int μ h hp n j
      have i3 : Integrable (fun x => (1-p)*bin p (count I x) (j+1) + p*bin p (count I x) j) (iid μ n) :=
        (i1.const_mul _).add (i2.const_mul _)
      rw [integral_add (i1.const_mul _) (i3.const_mul _),
        integral_const_mul,integral_const_mul,integral_add (i1.const_mul _) (i2.const_mul _)]
      simp_rw [integral_const_mul,ih]
      rw [bin_step]
      ring
end PPP
