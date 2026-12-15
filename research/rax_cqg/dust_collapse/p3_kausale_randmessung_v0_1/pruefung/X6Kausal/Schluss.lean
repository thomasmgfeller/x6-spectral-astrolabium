-- SPDX-License-Identifier: Apache-2.0
import X6Kausal.Weg
import X6Kausal.Inversion

namespace X6Kausal.Schluss
open X6Rand.Variation X6Kausal.Ordnung X6Kausal.Weg X6Kausal.Inversion
noncomputable section
set_option maxHeartbeats 2400000
set_option maxRecDepth 8000

def local7 (n j : ℕ) : Bool := j == 7 || before n j 7
def past (n : ℕ) := (Finset.range n).filter (fun j => local7 n j = true)
def rest (n : ℕ) := (Finset.range n).filter (fun j => ¬ local7 n j = true)
def six : List ℕ := [11,12,13,14,18,7]

/-- Die einzige Annahme über die Kopplungen am Schnitt. -/
def Cut (n : ℕ) (c : ℕ → ℕ → ℝ) : Prop :=
  ∀ i ∈ six, ∀ j ∈ rest n, c j i = 0 ∧ c i j = (weight n i j : ℝ)

def control (t : ℕ → ℝ) (i : ℕ) : ℝ :=
  if i = 7 then (2:ℝ)^21 * (t 7 - t 0 - 7*(t 1-t 0)) else 0

def residual (n : ℕ) (c : ℕ → ℕ → ℝ) (t w : ℕ → ℝ) (i : ℕ) :=
  control t i - J (past n) c t w i

variable {n : ℕ} {c : ℕ → ℕ → ℝ} {t w : ℕ → ℝ}
theorem targets (hn : n = 25 ∨ n = 26) : ({8,9,10} : Finset ℕ) ⊆ rest n := by
  rcases hn with rfl | rfl <;> decide +kernel

theorem split (hn : n = 25 ∨ n = 26) (hc : Cut n c) {i : ℕ} (hi : i ∈ six)
    (hj : J (Finset.range n) c t w i = control t i) :
    residual n c t w i =
      (weight n i 8 : ℝ)*w 8*(t 8-t i) +
      ((weight n i 9 : ℝ)*w 9*(t 9-t i) + (weight n i 10 : ℝ)*w 10*(t 10-t i)) := by
  have e (f : ℕ → ℝ) : ∑ j ∈ past n, f j + ∑ j ∈ rest n, f j = ∑ j ∈ Finset.range n, f j :=
    Finset.sum_filter_add_sum_filter_not _ _ _
  have hi0 : ∑ j ∈ rest n, flow c t w j i = 0 := by
    apply Finset.sum_eq_zero
    intro j h
    simp [flow,(hc i hi j h).1]
  have ho : (∑ j ∈ rest n, flow c t w i j) =
      ∑ j ∈ ({8,9,10} : Finset ℕ), flow c t w i j := by
    symm
    apply Finset.sum_subset (targets hn)
    intro j h hj'
    obtain ⟨hj1,hj2⟩ := Finset.mem_filter.mp h
    simp [local7] at hj2
    have hen : j ∉ [8,9,10] := by simpa using hj'
    have hw := (outside hn i j hi (Finset.mem_range.mp hj1) hj2.1 hj2.2).2.resolve_left hen
    simp [flow,(hc i hi j h).2,hw]
  have h8 := (hc i hi 8 (targets hn (by decide))).2
  have h9 := (hc i hi 9 (targets hn (by decide))).2
  have h10 := (hc i hi 10 (targets hn (by decide))).2
  unfold residual
  rw [← hj]
  unfold J
  rw [← e (flow c t w i), ← e (fun j => flow c t w j i), hi0,ho]
  simp [flow,h8,h9,h10]

theorem rows (hn : n = 25 ∨ n = 26) (hc : Cut n c)
    (hs : ∀ i ∈ six, J (Finset.range n) c t w i = control t i) :
    Rows (residual n c t w) (age t) (w 8 * (t 8-t 7)) (w 8)
      (w 9 * (t 9-t 7)) (w 9) (w 10 * (t 10-t 7)) (w 10) := by
  have h := sixRows hn
  simp only [List.map_cons, List.map_nil, List.cons.injEq, and_true] at h
  rcases h with ⟨⟨a,b,d⟩,⟨e,f,g⟩,⟨k,l,m⟩,⟨p,q,r⟩,⟨s,u,v⟩,⟨x,y,z⟩⟩
  constructor <;> rw [split hn hc (by decide) (hs _ (by decide))] <;>
    simp only [age,a,b,d,e,f,g,k,l,m,p,q,r,s,u,v,x,y,z] <;> push_cast <;> ring

def prediction (d : ℕ → ℝ) (p : Pair) := forecast d p.x p.y

theorem early (hn : n = 25 ∨ n = 26) (hc : Cut n c) (ho : OnColumns n c)
    (hs : ∀ i ∈ six, J (Finset.range n) c t w i = control t i)
    (hd : age t 11 ≠ 0) (hp : age t 12 ≠ age t 13) (hq : age t 14 ≠ age t 18)
    (ha : 0 < w 8) (hb : 0 < w 9) (hg : 0 < w 10) :
    prediction (age t) (look7 (residual n c t w) (age t) (t 7)).pair =
      (F (Finset.range n) c t 9 - F (Finset.range n) c t 8) / 2 := by
  rw [exact7 (t 7) (rows hn hc hs) hd hp hq ha.ne' hb.ne' hg.ne']
  exact agrees hn ho t

theorem short (hn : n = 25 ∨ n = 26) (hc : Cut n c) (ho : OnColumns n c)
    (hs : ∀ i ∈ [11,12,13], J (Finset.range n) c t w i = control t i)
    (hd : t 8-t 7 + age t 11 ≠ 0) (hp : age t 12 ≠ age t 13) (hb : 0 < w 9) :
    prediction (age t) (look8 (residual n c t w) (age t) (t 8-t 7)) =
      (F (Finset.range n) c t 9 - F (Finset.range n) c t 8) / 2 := by
  have h := sixRows hn
  simp only [List.map_cons, List.map_nil, List.cons.injEq, and_true] at h
  rcases h with ⟨⟨a,b,d⟩,⟨e,f,g⟩,⟨k,l,m⟩,_⟩
  rw [exact8 (a := w 8) (y := t 9-t 7) _ _ _ hd hp hb.ne']
  · exact agrees hn ho t
  all_goals
    rw [split hn hc (by decide) (hs _ (by decide))]
    simp only [age,a,b,d,e,f,g,k,l,m]
    push_cast
    ring

end
end X6Kausal.Schluss
