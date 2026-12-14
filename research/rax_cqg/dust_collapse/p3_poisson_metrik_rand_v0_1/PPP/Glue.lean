import PPP.Operator
/-! Exact reconstruction on a single configuration, before expectation. -/
noncomputable section
open Set
namespace PPP
variable {X : Type*} {n : ℕ}
theorem union_count (S T : Set X) (h : Disjoint S T) (x : Fin n → X) :
    count (S ∪ T) x = count S x + count T x := by
  unfold count
  rw [← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro i _
  by_cases hi : x i ∈ S
  · have ht := Set.disjoint_left.mp h hi
    simp [hi,ht]
  · by_cases ht : x i ∈ T <;> simp [hi,ht]

theorem glue (S T : Set X) (h : Disjoint S T) (x : Fin n → X)
    (b : ℕ → ℝ) (p : ℝ) :
    (∑ j ∈ Finset.range 4, b j * bin p (count (S ∪ T) x) j) =
    ∑ j ∈ Finset.range 4, b j * bin p (count S x + count T x) j := by
  rw [union_count S T h x]

variable [MeasurableSpace X] (A : Set (X × X)) (g : X → ℝ) (p : ℝ) (S : Set X)
theorem mask_layer (j : ℕ) (c : Config X) :
    readLayer A (S.indicator g) p j c + readLayer A (Sᶜ.indicator g) p j c =
    readLayer A g p j c := by
  obtain ⟨n,x⟩ := c
  cases n with
  | zero => simp [readLayer,layer]
  | succ n =>
    simp only [readLayer,layer,← mul_add,← Finset.sum_add_distrib]
    congr 1
    apply Finset.sum_congr rfl
    intro i _
    unfold one
    rw [← mul_add]
    by_cases h : (extractPoint i x).1 ∈ S <;> simp [h]

theorem mask_sum (b : ℕ → ℝ) (c : Config X) :
    weighted A (S.indicator g) p b c + weighted A (Sᶜ.indicator g) p b c =
    weighted A g p b c := by
  unfold weighted
  rw [← Finset.sum_add_distrib]
  simp_rw [← mul_add,mask_layer]
end PPP
