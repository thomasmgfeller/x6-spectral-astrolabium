import PPP.Source
/-! The reduced Mecke identity for strict interval scores. No independence
between the layers of two different sources is imposed. -/
noncomputable section
open MeasureTheory Set X6
namespace PPP
variable {X : Type*} [MeasurableSpace X] (μ : Measure X) [IsProbabilityMeasure μ]
variable {A : Set (X × X)} {g : X → ℝ} {p z : ℝ}
def term (μ : Measure X) (z : ℝ) (A : Set (X × X)) (g : X → ℝ) (p : ℝ) (j n : ℕ) (x : X) :=
  poissonTerm z n * (bin (frac μ A p x) n j * g x)

theorem term_abs (hz : 0 ≤ z) (hA : MeasurableSet A) (hg : Integrable g μ)
    (hp : p ∈ Icc (0:ℝ) 1) (j : ℕ) :
    Summable fun n => ∫ x, ‖term μ z A g p j n x‖ ∂μ := by
  have hs := (pois_norm z).summable.mul_right (∫ x, ‖g x‖ ∂μ)
  refine Summable.of_nonneg_of_le (fun n => integral_nonneg fun _ => norm_nonneg _) ?_ hs
  intro n
  rw [← integral_const_mul]
  apply integral_mono (((marked_int μ hA hg hp j n).const_mul _).norm) (hg.norm.const_mul _)
  intro x
  have hx := bin_range (frac_mem μ A hp x) n j
  simp only [norm_mul,Real.norm_eq_abs,abs_of_nonneg (pois_nonneg hz n),abs_of_nonneg hx.1]
  exact mul_le_mul_of_nonneg_left (mul_le_of_le_one_left (abs_nonneg _) hx.2) (pois_nonneg hz n)

theorem mixed (hz : 0 ≤ z) (hA : MeasurableSet A) (hg : Integrable g μ)
    (hp : p ∈ Icc (0:ℝ) 1) (j : ℕ) :
    HasSum (fun n => poissonTerm z n * ∫ x, bin (frac μ A p x) n j * g x ∂μ)
      (∫ x, poissonTerm (z * frac μ A p x) j * g x ∂μ) := by
  have h := hasSum_integral_of_summable_integral_norm (F:=term μ z A g p j)
    (fun n => (marked_int μ hA hg hp j n).const_mul _) (term_abs μ hz hA hg hp j)
  have e (x : X) : (∑' n, term μ z A g p j n x) = poissonTerm (z * frac μ A p x) j * g x :=
    (((pois_bin z (frac μ A p x) j).mul_right (g x)).congr_fun
      (g:=fun n => term μ z A g p j n x) (fun _ => by unfold term; ring)).tsum_eq
  simp_rw [e] at h
  exact h.congr_fun fun n => by simp only [term,integral_const_mul]

/-- Conditional mean given the total count. The distinguished source has
its own retention factor p, independently of its interior count. -/
def conditional (μ : Measure X) (A : Set (X × X)) (g : X → ℝ) (p : ℝ) (j n : ℕ) :=
  p * ∫ x, layer A g p j n x ∂iid μ n

theorem mecke (hz : 0 ≤ z) (hA : MeasurableSet A) (hg : Integrable g μ)
    (hp : p ∈ Icc (0:ℝ) 1) (j : ℕ) :
    HasSum (fun n => poissonTerm z n * conditional μ A g p j n)
      (z*p * ∫ x, poissonTerm (z * frac μ A p x) j * g x ∂μ) := by
  rw [← hasSum_nat_add_iff' 1]
  have h0 : conditional μ A g p j 0 = 0 := by simp [conditional,layer]
  simp only [Finset.sum_range_one,h0,mul_zero,sub_zero]
  unfold conditional
  apply ((mixed μ hz hA hg hp j).mul_left (z*p)).congr_fun
  intro n
  rw [layer_eval μ hA hg hp]
  linear_combination (p * ∫ x, bin (frac μ A p x) n j * g x ∂μ) * size_bias z n
end PPP
