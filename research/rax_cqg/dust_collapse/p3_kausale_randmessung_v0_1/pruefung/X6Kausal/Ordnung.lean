-- SPDX-License-Identifier: Apache-2.0
import X6Rand.Variation

/-! Beide markierten Ordnungen aus #533. Die Auswertung der Spalten 8 und 9
übernimmt die Herleitung aus X6Rand/Ausgang. Die Übermittlung benutzt nur
Hasse-Kanten. Ein Bericht enthält eine Quellenkennung und die Kennungen der
Zwischenereignisse eines einzelnen Übertragungsweges. -/
namespace X6Kausal.Ordnung
open X6Rand.Variation
noncomputable section
set_option maxRecDepth 12000
set_option maxHeartbeats 8000000

def masks25 : List ℕ := [0, 1, 3, 7, 15, 15, 15, 6289535, 6289663, 6289919, 6290431, 63, 2175, 127, 14463, 7, 32775, 1, 1277959, 98311, 1, 5996551, 1179651, 8093823, 16482431]
def masks26 : List ℕ := [0, 1, 3, 7, 15, 15, 15, 6289535, 6289663, 6289919, 6290431, 63, 2175, 127, 14463, 7, 32775, 1, 1277959, 98311, 1, 5996551, 1179651, 8093823, 8093823, 33259647]

def before (n i j : ℕ) : Bool :=
  (((if n = 25 then masks25 else masks26)[j]?).getD 0).testBit i


def depth (n i j : ℕ) : ℕ :=
  ((List.range n).filter fun v => before n i v && before n v j).length

def shell (n j k : ℕ) : List ℕ :=
  (List.range n).filter fun i => before n i j && depth n i j == k

def sources (n : ℕ) : List ℕ :=
  (List.range n).filter fun i => before n i 7 && depth n i 7 < 3

def weight (n i j : ℕ) : ℤ :=
  if before n i j then ([1,-9,16,-8] : List ℤ)[depth n i j]?.getD 0 else 0

def OnColumns (n : ℕ) (c : ℕ → ℕ → ℝ) : Prop :=
  ∀ j ∈ [8,9], ∀ i < n, c i j = (weight n i j : ℝ)

theorem expand {n j : ℕ} {c : ℕ → ℕ → ℝ} (h : OnColumns n c) (hj : j ∈ [8,9])
    (t : ℕ → ℝ) :
    F (Finset.range n) c t j = 19 +
      (((List.range n).map (fun i => (i,weight n i j))).map
        (fun z => (z.2 : ℝ) * (t j - t z.1)^2)).sum := by
  unfold F
  congr 1
  rw [List.map_map, ← List.sum_toFinset _ List.nodup_range, List.toFinset_range]
  apply Finset.sum_congr rfl
  intro i hi
  simp only [Function.comp_apply, h j hj i (Finset.mem_range.mp hi)]

variable {n : ℕ} {c : ℕ → ℕ → ℝ}

theorem row8 (hn : n = 25 ∨ n = 26) (hc : OnColumns n c) (t : ℕ → ℝ) :
    F (Finset.range n) c t 8 = 19 + (1) * (t 8 - t 7)^2 + (-8) * (t 8 - t 11)^2 + (16) * (t 8 - t 12)^2 + (16) * (t 8 - t 13)^2 + (-9) * (t 8 - t 14)^2 + (-8) * (t 8 - t 16)^2 + (-8) * (t 8 - t 17)^2 + (-9) * (t 8 - t 18)^2 + (-9) * (t 8 - t 19)^2 + (-8) * (t 8 - t 20)^2 + (-9) * (t 8 - t 22)^2 := by
  rw [expand hc (by decide)]
  let pairs : List (ℕ × ℤ) := [(0,0), (1,0), (2,0), (3,0), (4,0), (5,0), (6,0), (7,1), (8,0), (9,0), (10,0), (11,-8), (12,16), (13,16), (14,-9), (15,0), (16,-8), (17,-8), (18,-9), (19,-9), (20,-8), (21,0), (22,-9), (23,0), (24,0)]
  have data : (List.range n).map (fun i => (i,weight n i 8)) =
      (if n = 25 then pairs else pairs ++ [(25,0)]) := by
    rcases hn with rfl | rfl <;> decide +kernel
  rw [data]
  split <;> norm_num [pairs, List.sum_cons] <;> ring

theorem row9 (hn : n = 25 ∨ n = 26) (hc : OnColumns n c) (t : ℕ → ℝ) :
    F (Finset.range n) c t 9 = 19 + (-9) * (t 9 - t 7)^2 + (1) * (t 9 - t 8)^2 + (-8) * (t 9 - t 12)^2 + (-8) * (t 9 - t 13)^2 + (16) * (t 9 - t 14)^2 + (16) * (t 9 - t 18)^2 + (16) * (t 9 - t 19)^2 + (16) * (t 9 - t 22)^2 := by
  rw [expand hc (by decide)]
  let pairs : List (ℕ × ℤ) := [(0,0), (1,0), (2,0), (3,0), (4,0), (5,0), (6,0), (7,-9), (8,1), (9,0), (10,0), (11,0), (12,-8), (13,-8), (14,16), (15,0), (16,0), (17,0), (18,16), (19,16), (20,0), (21,0), (22,16), (23,0), (24,0)]
  have data : (List.range n).map (fun i => (i,weight n i 9)) =
      (if n = 25 then pairs else pairs ++ [(25,0)]) := by
    rcases hn with rfl | rfl <;> decide +kernel
  rw [data]
  split <;> norm_num [pairs, List.sum_cons] <;> ring

theorem shells7 (hn : n = 25 ∨ n = 26) :
    shell n 7 0 = [14,18,19,22] ∧ shell n 7 1 = [12,13] ∧
    shell n 7 2 = [11,16,17,20] ∧ sources n = [11,12,13,14,16,17,18,19,20,22] := by
  rcases hn with rfl | rfl <;> decide +kernel

theorem shells8 (hn : n = 25 ∨ n = 26) :
    shell n 8 0 = [7] ∧ shell n 8 1 = shell n 7 0 ∧
    shell n 8 2 = shell n 7 1 ∧ shell n 8 3 = shell n 7 2 := by
  rcases hn with rfl | rfl <;> decide +kernel

theorem shells9 (hn : n = 25 ∨ n = 26) :
    shell n 9 0 = [8] ∧ shell n 9 1 = [7] ∧
    shell n 9 2 = shell n 7 0 ∧ shell n 9 3 = shell n 7 1 := by
  rcases hn with rfl | rfl <;> decide +kernel

theorem shells10 (hn : n = 25 ∨ n = 26) :
    shell n 10 0 = [9] ∧ shell n 10 1 = [8] ∧
    shell n 10 2 = [7] ∧ shell n 10 3 = shell n 7 0 := by
  rcases hn with rfl | rfl <;> decide +kernel

/-- Ein Hasse-Schritt überträgt die eigene Kennung und leitet die empfangenen
Berichte weiter. Bei jedem weitergeleiteten Bericht wird der Sender vermerkt. -/
def reports (n : ℕ) : ℕ → ℕ → List (ℕ × List ℕ)
  | _, 0 => []
  | j, d+1 => (shell n j 0).flatMap fun i =>
      (i, []) :: (reports n i d).map (fun p => (p.1, i :: p.2))

def arrivals (n j d : ℕ) : List ℕ :=
  ((reports n j d).map Prod.fst).filter fun i => (sources n).contains i

theorem threeLinks (hn : n = 25 ∨ n = 26) :
    arrivals n 7 3 = [14,12,11,13,18,16,17,20,19,16,22,17,20] ∧
    ((List.range n).filter fun i => (arrivals n 7 3).contains i) = sources n ∧
    (arrivals n 7 2).contains 11 = false := by
  rcases hn with rfl | rfl <;> decide +kernel

theorem continuation (hn : n = 25 ∨ n = 26) :
    arrivals n 8 4 = arrivals n 7 3 ∧ arrivals n 9 5 = arrivals n 7 3 ∧
    arrivals n 10 6 = arrivals n 7 3 := by
  rcases hn with rfl | rfl <;> decide +kernel

/-- Bestimmung ohne vorab bekanntes Quellenverzeichnis. Für jede empfangene
Kennung zählt man die Vereinigung der Zwischenkennungen ihrer Berichte. -/
def identified (data : List (ℕ × List ℕ)) (k : ℕ) : List ℕ :=
  let ids := data.map Prod.fst
  (List.range (ids.foldr max 0 + 1)).filter fun i => ids.contains i &&
    ((data.filter (fun p => p.1 == i)).flatMap Prod.snd).eraseDups.length == k

def recovered (n d : ℕ) := [0,1,2].map (identified (reports n 7 d))

theorem shallow (hn : n = 25 ∨ n = 26) :
    recovered n 0 = [[],[],[]] ∧ recovered n 1 = [[14,18,19,22],[],[]] ∧
    recovered n 2 = [[14,18,19,22],[1,12,13],[16,17,20]] := by
  rcases hn with rfl | rfl <;> decide +kernel

theorem depthThree (hn : n = 25 ∨ n = 26) :
    recovered n 3 = [[14,18,19,22],[1,12,13],[4,5,11,16,17,20]] := by
  rcases hn with rfl | rfl <;> decide +kernel

theorem depthFour (hn : n = 25 ∨ n = 26) :
    recovered n 4 = [[14,18,19,22],[1,12,13],[11,16,17,20]] := by
  rcases hn with rfl | rfl <;> decide +kernel

theorem depthFive (hn : n = 25 ∨ n = 26) :
    recovered n 5 = [shell n 7 0, shell n 7 1, shell n 7 2] := by
  rcases hn with rfl | rfl <;> decide +kernel

/-- Jede der vier Positionen ist durch ihre Vorgängerzahl eindeutig bestimmt. -/
theorem marks (hn : n = 25 ∨ n = 26) :
    [18,19,20,21].map (fun k => (List.range n).filter fun j =>
      ((List.range n).filter fun i => before n i j).length == k) =
      [[7],[8],[9],[10]] := by
  rcases hn with rfl | rfl <;> decide +kernel

/-- Die sechs Zeilen sehen ausserhalb der abgeschlossenen Vergangenheit von 7
nur die drei Ausgangsspalten. Die Gewichte sind hier reine Schichtgewichte. -/
theorem outside (hn : n = 25 ∨ n = 26) (i j : ℕ)
    (hi : i ∈ [11,12,13,14,18,7]) (hj : j < n)
    (hne : j ≠ 7) (hp : before n j 7 = false) :
    before n j i = false ∧ (j ∈ [8,9,10] ∨ weight n i j = 0) := by
  have h : ([11,12,13,14,18,7].all fun a => (List.range n).all fun b =>
      decide (b ≠ 7 → before n b 7 = false →
        before n b a = false ∧ (b ∈ [8,9,10] ∨ weight n a b = 0))) = true := by
    rcases hn with rfl | rfl <;> decide +kernel
  simp only [List.all_eq_true, List.mem_range, decide_eq_true_eq] at h
  exact h i hi j hj hne hp

theorem sixRows (hn : n = 25 ∨ n = 26) :
    [11,12,13,14,18,7].map (fun i => [8,9,10].map (weight n i)) =
      [[-8,0,0],[16,-8,0],[16,-8,0],[-9,16,-8],[-9,16,-8],[1,-9,16]] := by
  rcases hn with rfl | rfl <;> decide +kernel

end
end X6Kausal.Ordnung
