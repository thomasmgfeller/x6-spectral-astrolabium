import PPP.Process
/-! Integrability and expectation on the actual configuration probability space. -/
noncomputable section
open MeasureTheory Set X6
namespace PPP
variable {X : Type*} [MeasurableSpace X]
def readLayer (A : Set (X × X)) (g : X → ℝ) (p : ℝ) (j : ℕ) (c : Config X) :=
  p * layer A g p j c.1 c.2

variable {A : Set (X × X)} {g : X → ℝ} {p z C : ℝ}
theorem read_meas (hA : MeasurableSet A) (hg : Measurable g)
    (p : ℝ) (j : ℕ) : Measurable (readLayer A g p j) := by
  apply config_meas
  intro n
  change Measurable fun x => p * layer A g p j n x
  apply Measurable.const_mul
  cases n with
  | zero => exact measurable_const (a:=(0:ℝ))
  | succ n =>
    rw [layer]
    apply Finset.measurable_fun_sum
    intro i _
    have cm : Measurable (fun x : Fin (n+1) → X =>
        count (sectionAt A (x i)) (fun k => x (i.succAbove k))) := by
      apply Finset.measurable_fun_sum
      intro k _
      exact (measurable_const.indicator hA).comp ((measurable_pi_apply i).prodMk
        (measurable_pi_apply (i.succAbove k)))
    exact ((measurable_of_countable (fun k => bin p k j)).comp cm).mul
      (hg.comp (measurable_pi_apply i))

theorem read_bound (hC : ∀ x, ‖g x‖ ≤ C) (hp : p ∈ Icc (0:ℝ) 1)
    (A : Set (X × X)) (j : ℕ) (c : Config X) :
    ‖readLayer A g p j c‖ ≤ length c * C := by
  rcases c with ⟨_|n,x⟩
  · simp [readLayer,layer,length]
  simp only [readLayer,layer,length,norm_mul,Real.norm_eq_abs,abs_of_nonneg hp.1]
  apply le_trans (mul_le_of_le_one_left (abs_nonneg _) hp.2)
  rw [← Real.norm_eq_abs]
  refine (norm_sum_le _ _).trans ?_
  have b (i : Fin (n+1)) : ‖one A g p j (extractPoint i x)‖ ≤ C := by
    unfold one
    rw [norm_mul,Real.norm_eq_abs,abs_of_nonneg (bin_range hp _ _).1]
    exact (mul_le_of_le_one_left (norm_nonneg _) (bin_range hp _ _).2).trans (hC _)
  apply (Finset.sum_le_sum (s:=Finset.univ) (fun i _ => b i)).trans
  simp

variable (μ : Measure X) [IsProbabilityMeasure μ]
theorem read_int (hz : 0 ≤ z) (hA : MeasurableSet A) (hg : Measurable g)
    (hC : ∀ x, ‖g x‖ ≤ C) (hp : p ∈ Icc (0:ℝ) 1) (j : ℕ) :
    Integrable (readLayer A g p j) (process μ z) :=
  ((length_int μ hz).mul_const C).mono' (read_meas hA hg p j).aestronglyMeasurable
    (.of_forall (read_bound hC hp A j))

theorem layer_mean (hz : 0 ≤ z) (hA : MeasurableSet A) (hg : Measurable g)
    (hC : ∀ x, ‖g x‖ ≤ C) (hp : p ∈ Icc (0:ℝ) 1) (j : ℕ) :
    (∫ c, readLayer A g p j c ∂process μ z) =
      z*p * ∫ x, poissonTerm (z * frac μ A p x) j * g x ∂μ := by
  have hi := Integrable.of_bound (μ:=μ) hg.aestronglyMeasurable C (.of_forall hC)
  rw [expected μ hz (read_meas hA hg p j) (read_int μ hz hA hg hC hp j)]
  simp only [readLayer,pack,integral_const_mul]
  exact (mecke μ hz hA hi hp j).tsum_eq
end PPP
