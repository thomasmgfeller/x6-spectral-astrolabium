-- SPDX-License-Identifier: Apache-2.0
import X6.Ansatz
import X6.Traegheit

/-!
Die drei späten Zeilen der X6-Ordnung werden an die Form von §4.1
angeschlossen. Eingangsgewichte und Kegelpaare folgen aus den Masken.
-/
namespace X6.Spaet
open Ansatz Ordnung
set_option maxHeartbeats 4000000
set_option maxRecDepth 8192

/-- Die mit den Schichten und den Korrekturen neu berechnete Form. -/
theorem row {n j : ℕ} (hj : (n,j) ∈ late) (x y : Ansatz.Field) :
    B n j x y = Traegheit.C x y / 19 := by
  have ok := List.all_eq_true.mp late_rows (n,j) hj
  simp only [lateOK, decide_eq_true_eq] at ok
  have hd : (past n j).Nodup := List.nodup_range.filter _
  let f : ℕ × ℤ → ℝ := fun z => (z.2 : ℝ) / 100000000000 * x z.1 * y z.1
  unfold B Variation.G
  rw [List.sum_toFinset _ hd]
  change (((past n j).map (f ∘ (fun i => (i, coeff n i j)))).sum)/19 = _
  rw [← List.map_map, ok.2]
  norm_num [List.sum_cons, f, Traegheit.C]
  ring

theorem inputs {n j : ℕ} (hj : (n,j) ∈ late) :
    past n j = [0,1,2,3,4,5,6,15,16,17,19,20,21,22] ∧
    (j = 23 ∨ j = 24) ∧
    3 ∈ past n 4 ∧ 3 ∈ past n 5 ∧ 3 ∈ past n 6 ∧
    16 ∈ past n 19 ∧ 17 ∈ past n 22 ∧ 20 ∈ past n 22 ∧
    19 ∈ past n 21 ∧ 22 ∈ past n 21 := by
  simp [late] at hj
  rcases hj with ⟨rfl,rfl⟩ | ⟨rfl,rfl⟩ | ⟨rfl,rfl⟩ <;> decide +kernel

/-- Zeitgrenzen in 10⁻¹² und 10⁻¹⁸ sind äquivalent. -/
theorem rescale {a b l u : ℕ} {x : ℝ} (h : (a : ℝ) ≤ 1000000000000*x ∧
    1000000000000*x ≤ (b : ℝ))
    (lo : l = a*1000000) (hi : u = b*1000000) :
    Traegheit.original l u x := by
  rw [lo, hi]
  unfold Traegheit.original
  push_cast
  constructor <;> linarith only [h.1, h.2]

theorem boxes {g : Positiv.Serie} {n j : ℕ} {t : Ansatz.Field}
    (hj : (n,j) ∈ late) (ht : box g t n j) :
    Traegheit.RobustH t j ∨ Traegheit.RobustG t j := by
  obtain ⟨hp,hj',_⟩ := inputs hj
  have parent := ht j (by simp)
  have equ : Basis.bounds g j = Basis.bounds g 23 := by
    rcases hj' with rfl | rfl <;> cases g <;> rfl
  rw [equ] at parent
  have h3 := ht 3 (List.mem_cons_of_mem _ (by rw [hp]; decide))
  have h4 := ht 4 (List.mem_cons_of_mem _ (by rw [hp]; decide))
  have h5 := ht 5 (List.mem_cons_of_mem _ (by rw [hp]; decide))
  have h6 := ht 6 (List.mem_cons_of_mem _ (by rw [hp]; decide))
  have h15 := ht 15 (List.mem_cons_of_mem _ (by rw [hp]; decide))
  have h16 := ht 16 (List.mem_cons_of_mem _ (by rw [hp]; decide))
  have h17 := ht 17 (List.mem_cons_of_mem _ (by rw [hp]; decide))
  have h19 := ht 19 (List.mem_cons_of_mem _ (by rw [hp]; decide))
  have h20 := ht 20 (List.mem_cons_of_mem _ (by rw [hp]; decide))
  have h21 := ht 21 (List.mem_cons_of_mem _ (by rw [hp]; decide))
  have h22 := ht 22 (List.mem_cons_of_mem _ (by rw [hp]; decide))
  cases g
  · left
    exact ⟨rescale h3 rfl rfl, rescale h4 rfl rfl, rescale h5 rfl rfl,
      rescale h6 rfl rfl, rescale h15 rfl rfl, rescale h16 rfl rfl,
      rescale h17 rfl rfl, rescale h19 rfl rfl, rescale h20 rfl rfl,
      rescale h21 rfl rfl, rescale h22 rfl rfl, rescale parent rfl rfl⟩
  · right
    exact ⟨rescale h3 rfl rfl, rescale h4 rfl rfl, rescale h5 rfl rfl,
      rescale h6 rfl rfl, rescale h15 rfl rfl, rescale h16 rfl rfl,
      rescale h17 rfl rfl, rescale h19 rfl rfl, rescale h20 rfl rfl,
      rescale h21 rfl rfl, rescale h22 rfl rfl, rescale parent rfl rfl⟩

theorem nine {n j : ℕ} {t x y : Ansatz.Field} (hj : (n,j) ∈ late)
    (ox : x j = 0) (oy : y j = 0) (hc : cone n j t x y) :
    Traegheit.Nine (Traegheit.delta t j) x y := by
  obtain ⟨hp,_,h₁,h₂,h₃,h₄,h₅,h₆,h₇,h₈⟩ := inputs hj
  have ih (i k : ℕ) (hk : k ∈ past n j) (hi : i ∈ past n k) :
      (x i-x k)^2 + (y i-y k)^2 ≤ (Traegheit.delta t j i-Traegheit.delta t j k)^2 := by
    rw [show Traegheit.delta t j i - Traegheit.delta t j k = t k - t i by
      unfold Traegheit.delta; ring]
    exact hc k (List.mem_cons_of_mem _ hk) i hi
  have h₉ := hc j (by simp) 21 (by rw [hp]; decide)
  rw [ox, oy, sub_zero, sub_zero] at h₉
  exact ⟨ih 3 4 (by rw [hp]; decide) h₁, ih 3 5 (by rw [hp]; decide) h₂,
    ih 3 6 (by rw [hp]; decide) h₃, ih 16 19 (by rw [hp]; decide) h₄,
    ih 17 22 (by rw [hp]; decide) h₅, ih 20 22 (by rw [hp]; decide) h₆,
    ih 19 21 (by rw [hp]; decide) h₇, ih 22 21 (by rw [hp]; decide) h₈, h₉⟩

theorem exclusion {g : Positiv.Serie} {n j : ℕ} {t x y : X6.Ansatz.Field}
    (hj : (n,j) ∈ Ordnung.late) (ht : box g t n j) (ox : x j = 0) (oy : y j = 0)
    (ux : B n j (diff t j) x = 0) (uy : B n j (diff t j) y = 0)
    (xx : B n j x x = 1) (xy : B n j x y = 0) (yy : B n j y y = 1)
    (hc : cone n j t x y) : False := by
  rw [row hj] at ux uy xx xy yy
  apply Traegheit.no_two_robust (boxes hj ht) _ _ _ _ _ (nine hj ox oy hc)
  · change Traegheit.C (diff t j) x = 0
    linarith only [ux]
  · change Traegheit.C (diff t j) y = 0
    linarith only [uy]
  · linarith only [xx]
  · linarith only [xy]
  · linarith only [yy]

end X6.Spaet
