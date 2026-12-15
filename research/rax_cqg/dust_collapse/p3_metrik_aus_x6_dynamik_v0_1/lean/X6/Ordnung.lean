-- SPDX-License-Identifier: Apache-2.0
import X6.Basis
import X6.FruehDaten

/-!
Aus den Vorgängermasken werden strikte Intervalle, die sechs Korrekturen
und die positiven und negativen Kopplungen neu bestimmt. Nur die
Eingangsdaten in Basis.lean liegen bereits vor.
-/
namespace X6.Ordnung
open X6.Basis X6.Frueh X6.FruehDaten X6.Positiv X6.Positiv.Serie
set_option maxRecDepth 8192
set_option maxHeartbeats 5000000
noncomputable section

def masks (n : ℕ) : List ℕ := if n = 25 then masks25 else masks26
def before (n i j : ℕ) : Bool := ((masks n)[j]?.getD 0).testBit i
def past (n j : ℕ) := (List.range n).filter fun i => before n i j
def layer (n i j : ℕ) := ((past n j).filter fun k => before n i k).length

def correction : ℕ → ℕ → ℤ
  | 15, 16 | 16, 18 | 17, 18 | 18, 7 => -1
  | 22, 7 => -1112500000000
  | 22, 21 => 7800390625000
  | _, _ => 0

def coeff (n i j : ℕ) : ℤ :=
  if before n i j then
    100000000000 * (([1,-9,16,-8] : List ℤ)[layer n i j]?.getD 0) + correction i j
  else 0

def early : List ℕ := [4,5,6,11,12,13,14,16,18,19,21]
def late : List (ℕ × ℕ) := [(25,23),(26,23),(26,24)]
def casesEarly := [25,26].flatMap fun n => early.map (n,·)

def site (g : Serie) : ℕ → Site
  | 11 => .s11
  | 12 => .s12
  | 13 => .s13
  | 14 => .s14
  | 16 => .s16
  | 18 => .s18
  | 19 => .s19
  | 21 => match g with | H => .s21H | G => .s21G
  | _ => .s456

def rest (n j h : ℕ) :=
  (past n j).filter fun i => i != h && decide (0 < coeff n i j)
def neg (n j : ℕ) := (past n j).filter fun i => decide (coeff n i j < 0)
def receivers (n j h : ℕ) := (rest n j h).filter (before n h)

def closed (n : ℕ) : Bool := (List.range n).all fun j =>
  !(before n j j) && (past n j).all fun i => (past n i).all fun k => before n k j

theorem posets : closed 25 = true ∧ closed 26 = true := by decide +kernel

theorem count : casesEarly.length = 22 ∧ late.length = 3 ∧
    (casesEarly ++ late).length = 25 ∧ (casesEarly ++ late).Nodup := by decide +kernel

def upperCoeff (i : ℕ) : ℤ := if i = 22 then 7900390625000 else 100000000000

def recordOK (g : Serie) (p : ℕ × ℕ) : Bool :=
  let n := p.1
  let j := p.2
  let r := data (site g j)
  let h := r.pivot
  decide (0 < coeff n h j ∧ coeff n h j ≤ (r.coeff : ℤ) * 100000000000 ∧
      (bounds g j).2 ≤ (bounds g h).1 + r.gap * 1000000 ∧
      rest n j h = r.other.map Prod.fst ∧ receivers n j h = r.afterPivot) &&
    (rest n j h).all fun i => decide (coeff n i j ≤ upperCoeff i ∧
      (bounds g j).2 ≤ (bounds g i).1 + (r.other.lookup i).getD 0 * 1000000)

theorem coverage (g : Serie) : casesEarly.all (recordOK g) = true := by
  cases g <;> decide +kernel

def lateOK (p : ℕ × ℕ) : Bool :=
  let n := p.1
  let j := p.2
  let r := past n j
  let ed := (r ++ [j]).flatMap fun k => (past n k).map fun i => (i,if k = j then 23 else k)
  decide (ed = edges ∧
     r.map (fun i => (i, coeff n i j)) =
       [(0,0),(1,0),(2,0),(3,-800000000000),(4,100000000000),(5,100000000000),
        (6,100000000000),(15,-800000000000),(16,1600000000000),(17,1600000000000),
        (19,-900000000000),(20,1600000000000),(21,100000000000),(22,-900000000000)])

theorem late_rows : late.all lateOK = true := by decide +kernel

def layers (n j : ℕ) := (past n j).map fun i => (i,layer n i j)
theorem row_map (n : ℕ) (hn : n = 25 ∨ n = 26) :
    layers n 4 = [(0,3),(1,2),(2,1),(3,0)] ∧
    layers n 11 = [(0,5),(1,4),(2,3),(3,2),(4,0),(5,0)] ∧
    layers n 13 = [(0,6),(1,5),(2,4),(3,3),(4,0),(5,0),(6,0)] ∧
    layers n 16 = [(0,3),(1,2),(2,1),(15,0)] ∧
    layers n 18 = [(0,6),(1,3),(2,2),(15,1),(16,0),(17,0),(20,0)] ∧
    layers n 19 = [(0,4),(1,3),(2,2),(15,1),(16,0)] ∧
    layers n 21 = [(0,8),(1,5),(2,3),(15,2),(16,1),(17,1),(19,0),(20,1),(22,0)] := by
  rcases hn with rfl | rfl <;> decide +kernel

def boxTime (g : Serie) (t : ℕ → ℝ) : Prop :=
  ∀ i, (bounds g i).2 ≠ 0 ∨ i = 0 →
    ((bounds g i).1 : ℝ) ≤ 1000000000000 * t i ∧
    1000000000000 * t i ≤ ((bounds g i).2 : ℝ)

def link (n j i : ℕ) : ℝ := (coeff n i j : ℝ) / 100000000000

theorem fit {g : Serie} {n j : ℕ} {t : ℕ → ℝ} (hj : (n,j) ∈ casesEarly)
    (ht : ∀ i, i ∈ (j :: past n j) →
       ((bounds g i).1 : ℝ) ≤ 1000000000000 * t i ∧
       1000000000000 * t i ≤ ((bounds g i).2 : ℝ))
    (c : Component ℕ)
    (hs : c.s = (rest n j (data (site g j)).pivot).toFinset)
    (hn : c.near = (receivers n j (data (site g j)).pivot).toFinset)
    (hp : c.p = link n j (data (site g j)).pivot)
    (hD : c.D = t j - t (data (site g j)).pivot)
    (ha : ∀ i ∈ c.s, c.a i = link n j i)
    (hd : ∀ i ∈ c.s, c.d i = t j - t i) :
    Fits c (data (site g j)) := by
  have ok := List.all_eq_true.mp (coverage g) (n,j) hj
  simp only [recordOK, Bool.and_eq_true, decide_eq_true_eq] at ok
  obtain ⟨⟨_,cp,dp,sp,np⟩,more⟩ := ok
  have piv : (data (site g j)).pivot ∈ past n j := by
    have chk : casesEarly.all (fun p => decide ((data (site g p.2)).pivot ∈ past p.1 p.2)) = true := by
      cases g <;> decide +kernel
    exact of_decide_eq_true (List.all_eq_true.mp chk (n,j) hj)
  have up := (ht j (by simp)).2
  refine ⟨?_,?_,?_,?_,?_,?_⟩
  · rw [hs,sp]; rfl
  · rw [hn,np]; rfl
  · rw [hp,link]
    have hh := (Int.cast_le (R := ℝ)).mpr cp
    push_cast at hh
    linarith only [hh]
  · have hh := (Nat.cast_le (α := ℝ)).mpr dp
    push_cast at hh
    rw [hD,Data.D]
    linarith only [hh,up,(ht _ (List.mem_cons_of_mem _ piv)).1]
  · intro i hi
    have hi' := hi
    rw [hs,List.mem_toFinset] at hi'
    have unc := (of_decide_eq_true (List.all_eq_true.mp more i hi')).1
    have hh := (Int.cast_le (R := ℝ)).mpr unc
    rw [ha i hi,link]
    by_cases he : i = 22 <;> norm_num [upperCoeff,coeffBound,he] at hh ⊢ <;> linarith only [hh]
  · intro i hi
    have hi' := hi
    rw [hs,List.mem_toFinset] at hi'
    have unc := (of_decide_eq_true (List.all_eq_true.mp more i hi')).2
    have hh := (Nat.cast_le (α := ℝ)).mpr unc
    push_cast at hh
    have hmem := (List.mem_filter.mp hi').1
    rw [hd i hi,Data.d]
    linarith only [hh,up,(ht i (List.mem_cons_of_mem _ hmem)).1]

end
end X6.Ordnung
