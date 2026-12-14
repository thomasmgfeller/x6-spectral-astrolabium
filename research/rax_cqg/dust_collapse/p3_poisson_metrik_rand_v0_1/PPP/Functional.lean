import PPP.Process
/-! Identification of the finite process by its probability generating functional. -/
noncomputable section
open Real Set MeasureTheory X6
namespace PPP
variable {X : Type*} [MeasurableSpace X] (μ : Measure X) [IsProbabilityMeasure μ]

theorem iid_product (f : X → ℝ) (n : ℕ) :
    (∫ x, ∏ i, f (x i) ∂iid μ n) = (∫ z, f z ∂μ)^n := by
  induction n with
  | zero => simp
  | succ n ih =>
    have he : MeasurePreserving (extractPoint (X:=X) (0:Fin (n+1))) (iid μ (n+1))
        (μ.prod (iid μ n)) := measurePreserving_piFinSuccAbove (fun _ => μ) 0
    let g := fun x : Fin n → X => ∏ i, f (x i)
    have eq (x : Fin (n+1) → X) : (∏ i, f (x i)) =
        (fun y : X × (Fin n → X) => f y.1 * g y.2) (extractPoint 0 x) := by
      rw [Fin.prod_univ_succ,extractPoint_eq]
      simp [g]
    simp_rw [eq]
    rw [he.integral_comp' (fun y => f y.1 * g y.2),integral_prod_mul]
    unfold g
    rw [ih,pow_succ']

def functional (f : X → ℝ) (c : Config X) := ∏ i, f (c.2 i)

theorem pgfl {z : ℝ} (hz : 0 ≤ z) {f : X → ℝ} (hf : Measurable f)
    (hb : ∀ x, f x ∈ Icc (0:ℝ) 1) :
    (∫ c, functional f c ∂process μ z) = exp (z * ((∫ x, f x ∂μ)-1)) := by
  haveI := process_prob μ hz
  have m : Measurable (functional f) := by
    apply config_meas
    intro n
    change Measurable (fun x : Fin n → X => ∏ i, f (x i))
    apply Finset.measurable_fun_prod
    exact fun i _ => hf.comp (measurable_pi_apply i)
  have i : Integrable (functional f) (process μ z) := by
    apply Integrable.of_bound m.aestronglyMeasurable 1
    apply Filter.Eventually.of_forall
    intro c
    unfold functional
    rw [norm_prod]
    apply Finset.prod_le_one (fun _ _ => norm_nonneg _)
    intro k _
    rw [Real.norm_eq_abs,abs_of_nonneg (hb _).1]
    exact (hb _).2
  rw [expected μ hz m i]
  simp only [functional,pack,iid_product]
  have h := (exp_series (z * ∫ x, f x ∂μ)).mul_left (exp (-z))
  rw [← Real.exp_add,show -z+z*(∫ x, f x ∂μ) = z*((∫ x, f x ∂μ)-1) by ring] at h
  exact (h.congr_fun (g:=fun n => poissonTerm z n * (∫ x, f x ∂μ)^n)
    (fun n => by unfold poissonTerm; rw [mul_pow]; ring)).tsum_eq

theorem binomial_marks {I : Set X} (hi : MeasurableSet I) (n j : ℕ) :
    (∫ x, (if count I x = j then (1:ℝ) else 0) ∂iid μ n) = bin (μ.real I) n j := by
  have h := mark_integral μ hi (show (1:ℝ) ∈ Icc (0:ℝ) 1 by simp) n j
  simp_rw [bin_raw,mul_one] at h
  exact h

theorem point_count {z : ℝ} (hz : 0 ≤ z) {I : Set X} (hi : MeasurableSet I) (j : ℕ) :
    (∫ c, (if count I c.2 = j then (1:ℝ) else 0) ∂process μ z) =
      poissonTerm (z * μ.real I) j := by
  haveI := process_prob μ hz
  let f := fun c : Config X => if count I c.2 = j then (1:ℝ) else 0
  have m : Measurable f := by
    apply config_meas
    intro n
    exact (measurable_of_countable (fun k : ℕ => if k=j then (1:ℝ) else 0)).comp
      (count_meas hi n)
  have i : Integrable f (process μ z) := by
    apply Integrable.of_bound m.aestronglyMeasurable 1
    apply Filter.Eventually.of_forall
    intro c
    unfold f
    split <;> simp
  change (∫ c, f c ∂process μ z) = _
  rw [expected μ hz m i]
  simp only [f,pack,binomial_marks μ hi]
  exact (pois_bin z (μ.real I) j).tsum_eq
end PPP
