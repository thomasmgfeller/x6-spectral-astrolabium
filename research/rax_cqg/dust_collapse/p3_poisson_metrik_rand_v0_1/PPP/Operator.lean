import PPP.Readout
/-! Expected quadratic readouts for the two specified BD operators. -/
noncomputable section
open MeasureTheory Set X6 Real
namespace PPP
variable {X : Type*} [MeasurableSpace X]
def weighted (A : Set (X × X)) (g : X → ℝ) (p : ℝ) (b : ℕ → ℝ) (c : Config X) :=
  ∑ j ∈ Finset.range 4, b j * readLayer A g p j c

def kernel (b : ℕ → ℝ) (w : ℝ) :=
  ∑ j ∈ Finset.range 4, b j * poissonTerm w j

def b₄ : ℕ → ℝ
  | 0 => 1
  | 1 => -9
  | 2 => 16
  | 3 => -8
  | _ => 0

def b₂ : ℕ → ℝ
  | 0 => 1
  | 1 => -2
  | 2 => 1
  | _ => 0

theorem kd (w : ℝ) : kernel b₄ w = K w ∧ kernel b₂ w = K₂ w := by
  unfold kernel
  simp only [Finset.sum_range_succ,Finset.sum_range_zero,b₄,b₂]
  rw [← (poisson_layers w).1, ← (poisson_layers w).2]
  constructor <;> ring

variable (μ : Measure X) [IsProbabilityMeasure μ]
variable {A : Set (X × X)} {g : X → ℝ} {p z C : ℝ}
theorem density_int (hz : 0 ≤ z) (hA : MeasurableSet A) (hg : Measurable g)
    (hC : ∀ x, ‖g x‖ ≤ C) (hp : p ∈ Icc (0:ℝ) 1) (j : ℕ) :
    Integrable (fun x => poissonTerm (z * frac μ A p x) j * g x) μ := by
  have h : Measurable (frac μ A p) :=
    (measurable_measure_prodMk_left (ν:=μ) hA).ennreal_toReal.mul_const _
  refine (Integrable.of_bound hg.aestronglyMeasurable C (.of_forall hC)).bdd_mul ?_ ⟨1,?_⟩
  · apply Measurable.aestronglyMeasurable
    unfold poissonTerm
    fun_prop
  · intro x
    have hw := mul_nonneg hz (frac_mem μ A hp x).1
    rw [Real.norm_eq_abs,abs_of_nonneg (pois_nonneg hw _)]
    exact ((pois_norm _).summable.le_tsum j (fun k _ => pois_nonneg hw k)).trans_eq
      (pois_norm _).tsum_eq

theorem weighted_mean (hz : 0 ≤ z) (hA : MeasurableSet A) (hg : Measurable g)
    (hC : ∀ x, ‖g x‖ ≤ C) (hp : p ∈ Icc (0:ℝ) 1) (b : ℕ → ℝ) :
    (∫ c, weighted A g p b c ∂process μ z) =
      z*p * ∫ x, kernel b (z * frac μ A p x) * g x ∂μ := by
  unfold weighted kernel
  simp_rw [Finset.sum_mul,mul_assoc]
  rw [integral_finset_sum _ (fun j _ => (read_int μ hz hA hg hC hp j).const_mul (b j)),
      integral_finset_sum _ (fun j _ => (density_int μ hz hA hg hC hp j).const_mul (b j)),
      Finset.mul_sum,Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro j _
  rw [integral_const_mul,layer_mean μ hz hA hg hC hp,integral_const_mul]
  ring

/-- Unnormalised physical volume of the relation section. W is the window volume. -/
def vol (μ : Measure X) (A : Set (X × X)) (W : ℝ) (x : X) :=
  W * μ.real (sectionAt A x)

theorem bd4_mean {ρ W : ℝ} (hr : 0 < ρ) (hw : 0 < W)
    (hA : MeasurableSet A) (hg : Measurable g) (hC : ∀ x, ‖g x‖ ≤ C)
    (hp : p ∈ Icc (0:ℝ) 1) (hp0 : 0 < p) :
    (∫ c, (2 * √(ρ*p) / √6) * weighted A g p b₄ c ∂process μ (ρ*W)) =
    2*(ρ*p)^((3:ℝ)/2)/√6 * (W * ∫ x, K ((ρ*p)*vol μ A W x) * g x ∂μ) := by
  rw [integral_const_mul,weighted_mean μ (mul_pos hr hw).le hA hg hC hp]
  have e (x : X) : kernel b₄ (ρ*W * frac μ A p x) = K (ρ*p * vol μ A W x) := by
    rw [(kd _).1]
    unfold frac vol
    congr 1
    ring
  simp_rw [e]
  rw [show (3:ℝ)/2 = 1/2 + 1 by norm_num,Real.rpow_add (mul_pos hr hp0),
    Real.rpow_one,← Real.sqrt_eq_rpow]
  ring

theorem bd2_mean {N L W : ℝ} (hn : 0 < N) (hl : 0 < L) (hln : L ≤ N) (hw : 0 < W)
    (hA : MeasurableSet A) (hg : Measurable g) (hC : ∀ x, ‖g x‖ ≤ C) :
    (∫ c, (4*L) * weighted A g (L/N) b₂ c ∂process μ (2*N*W)) =
    4*L^2 * (2*W * ∫ x, K₂ (2*L*vol μ A W x) * g x ∂μ) := by
  have hp : L/N ∈ Icc (0:ℝ) 1 := ⟨(div_pos hl hn).le,(div_le_one hn).mpr hln⟩
  rw [integral_const_mul,weighted_mean μ (by positivity) hA hg hC hp]
  have e (x : X) : kernel b₂ (2*N*W * frac μ A (L/N) x) = K₂ (2*L * vol μ A W x) := by
    rw [(kd _).2]
    unfold frac vol
    congr 1
    field_simp
  simp_rw [e]
  field_simp
end PPP
