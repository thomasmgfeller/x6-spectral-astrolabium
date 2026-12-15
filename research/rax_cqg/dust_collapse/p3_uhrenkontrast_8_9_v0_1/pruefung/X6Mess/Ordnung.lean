-- SPDX-License-Identifier: Apache-2.0
import X6Mess.Modell

/-! Masken aus #533. Die Zuordnung ist an die markierten Ordnungen gebunden.
Die sechs Sonderkopplungen liegen auf existierenden Relationen. Keine davon
ändert eine der Spalten 8,9,10 oder die folgende Linkkontrolle. -/
namespace X6Mess.Ordnung
open X6Mess.Modell
noncomputable section
set_option maxRecDepth 10000
set_option maxHeartbeats 8000000
def masks25 : List ℕ := [0, 1, 3, 7, 15, 15, 15, 6289535, 6289663, 6289919, 6290431, 63, 2175, 127, 14463, 7, 32775, 1, 1277959, 98311, 1, 5996551, 1179651, 8093823, 16482431]
def masks26 : List ℕ := [0, 1, 3, 7, 15, 15, 15, 6289535, 6289663, 6289919, 6290431, 63, 2175, 127, 14463, 7, 32775, 1, 1277959, 98311, 1, 5996551, 1179651, 8093823, 8093823, 33259647]

def before (n i j : ℕ) : Bool :=
  (((if n = 25 then masks25 else masks26)[j]?).getD 0).testBit i

def weight (n i j : ℕ) : ℤ :=
  if before n i j then
    let k := ((List.range n).filter fun v => before n i v && before n v j).length
    ([1,-9,16,-8] : List ℤ)[k]?.getD 0
  else 0

def rows25 : Fin 10 → ℕ := ![16,18,19,21,23,7,15,17,20,22]
def cols25 : Fin 10 → ℕ := ![16,18,19,21,23,8,9,10,7,24]
def rows26 : Fin 11 → ℕ := ![16,18,19,21,23,24,7,15,17,20,22]
def cols26 : Fin 11 → ℕ := ![16,18,19,21,23,24,8,9,10,7,25]

def check (n m : ℕ) (p q : Fin m → ℕ) : Bool :=
  (List.finRange m).all fun i =>
    p i < n && q i < n &&
    (List.finRange m).all (fun j => q i != q j || i == j) &&
    (List.range n).all fun j =>
      (List.finRange m).any (fun l => q l == j) || [15,17,20,22].contains j ||
        (p i != j && !(before n (p i) j))

theorem check25 : check 25 10 rows25 cols25 = true := by decide +kernel
theorem check26 : check 26 11 rows26 cols26 = true := by decide +kernel

theorem closed_of_check {n m : ℕ} {p q : Fin m → ℕ}
    {c : ℕ → ℕ → ℝ} {t w : ℕ → ℝ}
    (h : check n m p q = true)
    (hc : ∀ i j, i<n → j<n → before n i j = false → c i j=0)
    (hw : ∀ j ∈ [15,17,20,22], w j = 0) :
    Closed (Finset.range n) c t w p q := by
  simp only [check, List.all_eq_true, List.mem_finRange, forall_true_left, Bool.and_eq_true,
    decide_eq_true_eq, List.mem_range, List.any_eq_true, true_and, Bool.or_eq_true,
    beq_iff_eq, bne_iff_ne, Bool.not_eq_true', List.contains_iff_mem] at h
  constructor
  · intro i
    exact Finset.mem_range.mpr (h i).1.1.1
  · intro i
    exact Finset.mem_range.mpr (h i).1.1.2
  · intro i j eq
    exact ((h i).1.2 j).resolve_left (not_not.mpr eq)
  · intro i j hj hmiss
    have hj' := Finset.mem_range.mp hj
    rcases (h i).2 j hj' with (hcol | hz) | ho
    · obtain ⟨k,hk⟩ := hcol
      exact (hmiss (Finset.mem_image.mpr ⟨k,Finset.mem_univ _,hk⟩)).elim
    · rw [hw j hz, mul_zero]
    · simp [coeff,ho.1,hc (p i) j (h i).1.1.1 hj' ho.2]

theorem links {n : ℕ} (h : n=25 ∨ n=26) :
    weight n 7 8 = 1 ∧ weight n 8 7 = 0 ∧
    weight n 8 9 = 1 ∧ weight n 9 8 = 0 ∧ weight n 7 9 = -9 := by
  rcases h with rfl|rfl <;> decide +kernel

theorem early {n : ℕ} (h : n=25 ∨ n=26) :
    [11,16,12,13,14,19].map (fun i => [8,9,10].map (weight n i)) =
      [[-8,0,0],[-8,0,0],[16,-8,0],[16,-8,0],[-9,16,-8],[-9,16,-8]] := by
  rcases h with rfl|rfl <;> decide +kernel

theorem terminal {n : ℕ} (h : n=25 ∨ n=26) :
    ((List.range n).filter fun j => before n 8 j) = [9,10] ∧
    ((List.range n).filter fun j => before n 10 j || before n (n-1) j) = [] ∧ 10 ≠ n-1 := by
  rcases h with rfl|rfl <;> decide +kernel
end
end X6Mess.Ordnung
