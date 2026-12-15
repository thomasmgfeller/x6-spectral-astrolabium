-- SPDX-License-Identifier: Apache-2.0
import X6.Ansatz

/-! Vom vollständigen gewichteten Moment zum Ausschluss einer Raumrichtung. -/
namespace X6.Anfang
open X6.Ansatz X6.Ordnung X6.Frueh X6.FruehDaten

set_option maxHeartbeats 3000000
set_option maxRecDepth 8192
noncomputable section

theorem pivot_mem {g : Positiv.Serie} {n j : ℕ} (hj : (n,j) ∈ casesEarly) :
    (data (site g j)).pivot ∈ past n j ∧ 0 < coeff n (data (site g j)).pivot j := by
  have check : casesEarly.all (fun p =>
      decide ((data (site g p.2)).pivot ∈ past p.1 p.2 ∧
        0 < coeff p.1 (data (site g p.2)).pivot p.2)) = true := by
    cases g <;> decide +kernel
  exact of_decide_eq_true (List.all_eq_true.mp check (n,j) hj)

theorem split {n j h : ℕ} (hp : h ∈ past n j ∧ 0 < coeff n h j) (f : ℕ → ℝ)
    (hf : ∀ i, coeff n i j = 0 → f i = 0) :
    (∑ i ∈ (past n j).toFinset, f i) =
      f h + (∑ i ∈ (rest n j h).toFinset, f i) - (∑ i ∈ (neg n j).toFinset, -f i) := by
  let s := (past n j).toFinset
  let P := s.filter fun i => 0 < coeff n i j
  have ph : h ∈ P := Finset.mem_filter.mpr ⟨List.mem_toFinset.mpr hp.1,hp.2⟩
  have rem : P.erase h = (rest n j h).toFinset := by
    ext i
    simp only [P,s,Finset.mem_erase,Finset.mem_filter,List.mem_toFinset,
      rest,List.mem_filter,Bool.and_eq_true,decide_eq_true_eq,bne_iff_ne]
    tauto
  have ni : (neg n j).toFinset = (s.filter fun i => coeff n i j < 0) := by
    ext i
    simp [neg,s]
  have eq : (∑ i ∈ s with coeff n i j < 0, f i) =
      ∑ i ∈ s with ¬ 0 < coeff n i j, f i := by
    apply Finset.sum_subset
    · intro i hi
      obtain ⟨a,b⟩ := Finset.mem_filter.mp hi
      exact Finset.mem_filter.mpr ⟨a,not_lt.mpr b.le⟩
    · intro i hi hn
      obtain ⟨a,b⟩ := Finset.mem_filter.mp hi
      exact hf i (le_antisymm (le_of_not_gt b)
        (le_of_not_gt fun h' => hn (Finset.mem_filter.mpr ⟨a,h'⟩)))
  rw [Finset.sum_neg_distrib,sub_neg_eq_add,ni,eq,← rem,Finset.add_sum_erase _ _ ph]
  exact (Finset.sum_filter_add_sum_filter_not s (fun i => 0 < coeff n i j) f).symm

theorem moment {n j h : ℕ} (hp : h ∈ past n j ∧ 0 < coeff n h j) (u v : Field) :
    19 * B n j u v = link n j h * u h * v h +
      (∑ i ∈ (rest n j h).toFinset, link n j i * u i * v i) -
      ∑ i ∈ (neg n j).toFinset, -link n j i * u i * v i := by
  unfold B Variation.G
  rw [mul_div_cancel₀ _ (by norm_num : (19:ℝ) ≠ 0)]
  simpa only [neg_mul] using split hp (fun i => link n j i * u i * v i)
    (fun i e => by simp [link,e])

theorem bound {g : Positiv.Serie} {n j : ℕ} {t x y : Field} (hj : (n,j) ∈ casesEarly)
    (ht : box g t n j) (order : ∀ k, k ∈ (j :: past n j) → ∀ i, i ∈ past n k → t i < t k)
    (ox : x j = 0) (clock : B n j (diff t j) (diff t j) = -1)
    (ux : B n j (diff t j) x = 0) (hc : cone n j t x y) :
    B n j x x < 0.926 := by
  let h := (data (site g j)).pivot
  have hp : h ∈ past n j ∧ 0 < coeff n h j := pivot_mem (g := g) hj
  have rs : ∀ i ∈ (rest n j h).toFinset, i ∈ past n j ∧ 0 < coeff n i j := by
    intro i hi
    simp only [List.mem_toFinset, rest, List.mem_filter, Bool.and_eq_true,
      decide_eq_true_eq] at hi
    exact ⟨hi.1,hi.2.2⟩
  have ns : ∀ i ∈ (neg n j).toFinset, i ∈ past n j ∧ coeff n i j < 0 := by
    simp [neg]
  have pos : ∀ i, 0 < coeff n i j → 0 ≤ link n j i := by
    intro i hi
    unfold link
    positivity
  have good := order j (by simp)
  have on : ∀ i ∈ past n j, x i ^ 2 ≤ diff t j i ^ 2 := by
    intro i hi
    have a := hc j (by simp) i hi
    rw [ox,sub_zero] at a
    exact le_trans (le_add_of_nonneg_right (sq_nonneg _)) a
  let c : Component ℕ := {
    s := (rest n j h).toFinset
    n := (neg n j).toFinset
    near := (receivers n j h).toFinset
    p := link n j h
    X := x h
    D := diff t j h
    a := link n j
    b := fun i => -link n j i
    d := diff t j
    x := x
    hp := pos h hp.2
    ha := fun i hi => pos i (rs i hi).2
    hb := by
      intro i hi
      have a := (ns i hi).2
      unfold link
      exact neg_nonneg.mpr (div_nonpos_of_nonpos_of_nonneg (by exact_mod_cast a.le) (by norm_num))
    hD := sub_pos.mpr (good h hp.1)
    hd := fun i hi => sub_pos.mpr (good i (rs i hi).1)
    hd' := fun i hi => sub_pos.mpr (good i (ns i hi).1)
    cone := on h hp.1
    others := fun i hi => on i (rs i hi).1
    close := by
      intro i hi hn
      have im := (rs i hi).1
      have rel := (List.mem_filter.mp (List.mem_toFinset.mp hn)).2
      have hm : h ∈ past n i := List.mem_filter.mpr ⟨(List.mem_filter.mp hp.1).1,rel⟩
      have lt := order i (List.mem_cons_of_mem _ im) h hm
      have a := hc i (List.mem_cons_of_mem _ im) h hm
      unfold diff
      rw [show t j - t h - (t j - t i) = t i - t h by ring]
      exact ⟨sub_lt_sub_left lt _, le_trans (le_add_of_nonneg_right (sq_nonneg _)) a⟩
    clock := by
      have eq := moment hp (diff t j) (diff t j)
      rw [clock] at eq
      simp only [sq, ← mul_assoc]
      linarith only [eq]
    mixed := by
      have eq := moment hp (diff t j) x
      rw [ux,mul_zero] at eq
      exact eq.symm }
  have z := all_early _ c (fit hj ht c rfl rfl rfl rfl (fun _ _ => rfl) (fun _ _ => rfl))
  have id : c.space = B n j x x := by
    change (link n j h * x h ^ 2 + (∑ i ∈ (rest n j h).toFinset, link n j i * x i ^ 2) -
      (∑ i ∈ (neg n j).toFinset, -link n j i * x i ^ 2)) / 19 = _
    simp only [sq, ← mul_assoc]
    rw [← moment hp x x]
    ring
  exact id ▸ z
end
end X6.Anfang
