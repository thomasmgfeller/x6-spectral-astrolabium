import PPP.Draws
/-! The distinguished point and the other n independent positions. The
interval may vary measurably with the source and exclude any part of space. -/
noncomputable section
open MeasureTheory Set
namespace PPP
variable {X : Type*} [MeasurableSpace X]
def sectionAt (A : Set (X × X)) (x : X) := Prod.mk x ⁻¹' A
def one (A : Set (X × X)) (g : X → ℝ) (p : ℝ) (j : ℕ) {n : ℕ}
    (z : X × (Fin n → X)) :=
  bin p (count (sectionAt A z.1) z.2) j * g z.1

def extractPoint {n : ℕ} (i : Fin (n+1)) := MeasurableEquiv.piFinSuccAbove (fun _ : Fin (n+1) => X) i

def layer (A : Set (X × X)) (g : X → ℝ) (p : ℝ) (j : ℕ) :
    (n : ℕ) → (Fin n → X) → ℝ
  | 0 => fun _ => 0
  | n+1 => fun x => ∑ i : Fin (n+1), one A g p j (extractPoint i x)

theorem extractPoint_eq {n : ℕ} (i : Fin (n+1)) (x : Fin (n+1) → X) :
    extractPoint i x = (x i, fun k => x (i.succAbove k)) := rfl

variable (μ : Measure X) [IsProbabilityMeasure μ]
variable {A : Set (X × X)} {g : X → ℝ} {p : ℝ}
theorem one_int (hA : MeasurableSet A) (hg : Integrable g μ)
    (hp : p ∈ Icc (0:ℝ) 1) (j n : ℕ) :
    Integrable (one A g p j) (μ.prod (iid μ n)) := by
  have cm : Measurable (fun z : X × (Fin n → X) => count (sectionAt A z.1) z.2) := by
    apply Finset.measurable_fun_sum
    intro i _
    exact (measurable_const.indicator hA).comp (measurable_fst.prodMk
      ((measurable_pi_apply i).comp measurable_snd))
  apply (hg.comp_fst (iid μ n)).bdd_mul
  · exact ((measurable_of_countable (fun k => bin p k j)).comp cm).aestronglyMeasurable
  · refine ⟨1,fun z => ?_⟩
    rw [Real.norm_eq_abs,abs_of_nonneg (bin_range hp _ _).1]
    exact (bin_range hp _ _).2

def frac (μ : Measure X) (A : Set (X × X)) (p : ℝ) (x : X) :=
  μ.real (sectionAt A x) * p

theorem frac_mem (A : Set (X × X)) (hp : p ∈ Icc (0:ℝ) 1) (x : X) :
    frac μ A p x ∈ Icc (0:ℝ) 1 :=
  ⟨mul_nonneg measureReal_nonneg hp.1, mul_le_one₀ measureReal_le_one hp.1 hp.2⟩

theorem one_eval (hA : MeasurableSet A) (g : X → ℝ)
    (hp : p ∈ Icc (0:ℝ) 1) (j n : ℕ) (x : X) :
    (∫ y, one A g p j (x,y) ∂iid μ n) = bin (frac μ A p x) n j * g x := by
  simp only [one,sectionAt,frac]
  rw [integral_mul_const, mark_integral μ (hA.preimage measurable_prodMk_left) hp]

theorem marked_int (hA : MeasurableSet A) (hg : Integrable g μ)
    (hp : p ∈ Icc (0:ℝ) 1) (j n : ℕ) :
    Integrable (fun x => bin (frac μ A p x) n j * g x) μ := by
  have h := (one_int μ hA hg hp j n).integral_prod_left
  simp_rw [one_eval μ hA g hp j n] at h
  exact h

theorem layer_eval (hA : MeasurableSet A) (hg : Integrable g μ)
    (hp : p ∈ Icc (0:ℝ) 1) (j n : ℕ) :
    (∫ x, layer A g p j (n+1) x ∂iid μ (n+1)) =
       ((n:ℝ)+1) * ∫ x, bin (frac μ A p x) n j * g x ∂μ := by
  have he (i : Fin (n+1)) : MeasurePreserving (extractPoint (X:=X) i)
      (iid μ (n+1)) (μ.prod (iid μ n)) :=
    measurePreserving_piFinSuccAbove (fun _ => μ) i
  have hi := one_int μ hA hg hp j n
  have h (i : Fin (n+1)) : Integrable (fun x => one A g p j (extractPoint i x)) (iid μ (n+1)) :=
    (he i).integrable_comp_of_integrable hi
  have e (i : Fin (n+1)) :
      (∫ x, one A g p j (extractPoint i x) ∂iid μ (n+1)) =
      ∫ x, bin (frac μ A p x) n j * g x ∂μ := by
    rw [(he i).integral_comp',integral_prod _ hi]
    simp_rw [one_eval μ hA g hp j n]
  rw [layer,integral_finset_sum _ (fun i _ => h i)]
  simp_rw [e]
  simp
end PPP
