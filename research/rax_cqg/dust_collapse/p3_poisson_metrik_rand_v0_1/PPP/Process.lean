import PPP.Mecke
/-! A probability measure on the disjoint union of all finite ordered samples.
All physical scores are invariant under permutations of the sample. -/
noncomputable section
open MeasureTheory Set X6
open scoped ENNReal
namespace PPP
abbrev Config (X : Type*) := Σ n : ℕ, Fin n → X
variable {X : Type*} [MeasurableSpace X]
def pack (n : ℕ) (x : Fin n → X) : Config X := ⟨n,x⟩

theorem pack_meas (n : ℕ) : Measurable (pack (X:=X) n) :=
  measurable_iff_le_map.mpr (iInf_le (fun i : ℕ =>
    MeasurableSpace.map (pack i) (inferInstance : MeasurableSpace (Fin i → X))) n)

theorem config_meas {f : Config X → ℝ} (hf : ∀ n, Measurable fun x => f (pack n x)) :
    Measurable f := by
  intro s hs
  exact MeasurableSpace.measurableSet_iInf.mpr fun n => hf n hs

variable (μ : Measure X) [IsProbabilityMeasure μ] {z : ℝ}
def process (μ : Measure X) (z : ℝ) : Measure (Config X) :=
  Measure.sum fun n => ENNReal.ofReal (poissonTerm z n) • (iid μ n).map (pack n)

theorem process_prob (hz : 0 ≤ z) : IsProbabilityMeasure (process μ z) := by
  constructor
  rw [process,Measure.sum_apply _ MeasurableSet.univ]
  simp only [Measure.smul_apply,Measure.map_apply (pack_meas _) MeasurableSet.univ,
    preimage_univ,measure_univ,smul_eq_mul,mul_one]
  rw [← ENNReal.ofReal_tsum_of_nonneg (pois_nonneg hz) (pois_norm z).summable,
    (pois_norm z).tsum_eq,ENNReal.ofReal_one]

theorem pois_first (z : ℝ) : HasSum (fun n => poissonTerm z n * n) z := by
  rw [← hasSum_nat_add_iff' 1]
  simp only [Finset.sum_range_one,Nat.cast_zero,mul_zero,sub_zero,Nat.cast_add,Nat.cast_one]
  have h := (pois_norm z).mul_left z
  rw [mul_one] at h
  exact h.congr_fun (size_bias z)

def length (x : Config X) : ℝ := x.1

theorem length_meas : Measurable (length (X:=X)) :=
  config_meas fun n => measurable_const (a:=(n:ℝ))

theorem length_int (hz : 0 ≤ z) : Integrable length (process μ z) := by
  refine ⟨length_meas.aestronglyMeasurable, ?_⟩
  rw [hasFiniteIntegral_iff_norm,process,lintegral_sum_measure]
  have h (n : ℕ) :
      (∫⁻ c, ENNReal.ofReal ‖length c‖ ∂(ENNReal.ofReal (poissonTerm z n) •
        (iid μ n).map (pack n))) = ENNReal.ofReal (poissonTerm z n * n) := by
    rw [lintegral_smul_measure,lintegral_map (length_meas.norm.ennreal_ofReal) (pack_meas n)]
    simp [length,pack,ENNReal.ofReal_mul (pois_nonneg hz n)]
  simp_rw [h]
  rw [← ENNReal.ofReal_tsum_of_nonneg (fun n => mul_nonneg (pois_nonneg hz n)
      (Nat.cast_nonneg n)) (pois_first z).summable]
  exact ENNReal.ofReal_lt_top

omit [IsProbabilityMeasure μ] in
theorem expected (hz : 0 ≤ z) {f : Config X → ℝ} (hm : Measurable f)
    (hi : Integrable f (process μ z)) :
    (∫ c, f c ∂process μ z) =
      ∑' n, poissonTerm z n * ∫ x, f (pack n x) ∂iid μ n := by
  rw [process] at hi ⊢
  rw [integral_sum_measure hi]
  apply tsum_congr
  intro n
  rw [integral_smul_measure,integral_map (pack_meas n).aemeasurable hm.aestronglyMeasurable,
    ENNReal.toReal_ofReal (pois_nonneg hz n),smul_eq_mul]
end PPP
