-- SPDX-License-Identifier: Apache-2.0
import Mathlib.Analysis.Calculus.Deriv.Add
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Analysis.Calculus.Deriv.Pow
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
# Zeitverschiebung eines endlichen Ereignisbereichs

Eine Kante besitzt einen Anfang i und ein Ziel j. Nur das Zielgewicht geht
in ihren Beitrag zur Wirkung ein. Alle Gewichte und Kopplungen bleiben
bei der Variation fest. Der Nettostrom ist die ausgehende abzüglich
der eingehenden vorzeichenbehafteten Reaktion.
-/
namespace X6Strom.Schnitt
noncomputable section

structure Net (V E : Type*) where
  edges : Finset E
  i : E → V
  j : E → V
  c : E → ℝ
  w : V → ℝ

section
variable {V E : Type*} (N : Net V E) (t : V → ℝ)

/-- Der zeitunabhängige Anteil der X6-Wirkung ist weggelassen. -/
def action : ℝ :=
  -(∑ l ∈ N.edges, N.c l * N.w (N.j l) * (t (N.j l) - t (N.i l))^2) / 2

def current (l : E) : ℝ :=
  N.c l * N.w (N.j l) * (t (N.j l) - t (N.i l))

def Covered (U : Finset V) : Prop :=
  ∀ l ∈ N.edges, N.i l ∈ U ∧ N.j l ∈ U

theorem translate (h : ℝ) : action N (fun i => t i + h) = action N t := by
  simp only [action, add_sub_add_right_eq_sub]

variable [DecidableEq V]

def mark (B : Finset V) (v : V) : ℝ := if v ∈ B then 1 else 0

def shift (B : Finset V) (h : ℝ) (v : V) : ℝ := t v + h * mark B v

def cross (B : Finset V) (l : E) : ℝ := mark B (N.i l) - mark B (N.j l)

def cut (B : Finset V) : ℝ := ∑ l ∈ N.edges, current N t l * cross N B l

def stiffness (B : Finset V) : ℝ :=
  ∑ l ∈ N.edges, N.c l * N.w (N.j l) * (cross N B l)^2

def node (v : V) : ℝ :=
  ∑ l ∈ N.edges, ((if N.i l = v then current N t l else 0) -
    (if N.j l = v then current N t l else 0))

theorem internal (B : Finset V) (l : E) (h : N.i l ∈ B ↔ N.j l ∈ B) :
    cross N B l = 0 := by
  simp only [cross, mark, h, sub_self]

/-- Identität für jede reelle Verschiebung, ohne Annahme kleiner Änderungen. -/
theorem expansion (B : Finset V) (h : ℝ) :
    action N (shift t B h) =
      action N t + h * cut N t B - h^2 / 2 * stiffness N B := by
  simp only [action, cut, stiffness, ← Finset.sum_neg_distrib, div_eq_mul_inv, Finset.sum_mul,
    Finset.mul_sum, ← Finset.sum_add_distrib, ← Finset.sum_sub_distrib]
  apply Finset.sum_congr rfl
  intro l _
  unfold current shift cross
  ring

theorem variation (B : Finset V) :
    HasDerivAt (fun h => action N (shift t B h)) (cut N t B) 0 := by
  have z := hasDerivAt_id' (0 : ℝ)
  have u := ((hasDerivAt_const (0 : ℝ) (action N t)).fun_add
    (z.mul_const (cut N t B))).fun_sub
    (((z.fun_pow 2).div_const 2).mul_const (stiffness N B))
  simp only [expansion]
  simpa using u

/-- Der symmetrische Quotient eliminiert das quadratische Glied exakt. -/
theorem central (B : Finset V) {h : ℝ} (hn : h ≠ 0) :
    (action N (shift t B h) - action N (shift t B (-h))) / (2*h) = cut N t B := by
  rw [div_eq_iff (mul_ne_zero (by norm_num : (2 : ℝ) ≠ 0) hn),
    expansion, expansion]
  ring

/-- Die Summe der Knotenreaktionen zählt die Schnittkanten mit Orientierung. -/
theorem sum_nodes (B : Finset V) : cut N t B = ∑ v ∈ B, node N t v := by
  unfold cut node
  rw [Finset.sum_comm (s := B)]
  apply Finset.sum_congr rfl
  intro l _
  rw [Finset.sum_sub_distrib, Finset.sum_ite_eq, Finset.sum_ite_eq]
  simp only [cross, mark, mul_sub, mul_ite, mul_one, mul_zero]

theorem conservation {U : Finset V} (h : Covered N U) :
    (∑ v ∈ U, node N t v) = 0 := by
  rw [← sum_nodes, cut]
  apply Finset.sum_eq_zero
  intro l hl
  rw [internal N U l (iff_of_true (h l hl).1 (h l hl).2), mul_zero]

theorem complement {B U : Finset V} (h : Covered N U) (sub : B ⊆ U) :
    cut N t B = -cut N t (U \ B) := by
  rw [sum_nodes, sum_nodes, eq_neg_iff_add_eq_zero, add_comm,
    Finset.sum_sdiff sub, conservation N t h]

theorem point (v : V) :
    HasDerivAt (fun h => action N (shift t {v} h)) (node N t v) 0 := by
  simpa only [sum_nodes, Finset.sum_singleton] using variation N t {v}

end

def band : Finset ℕ := {8,9,10}
def outer (T : ℕ) : Finset ℕ := {0,1,2,T}
def controls : Finset ℕ := {3,7,15,17,20,22}

variable {E : Type*} (N : Net ℕ E) (t : ℕ → ℝ)

def delta : ℝ := cut N t band

theorem three : delta N t = node N t 8 + node N t 9 + node N t 10 := by
  rw [delta, sum_nodes]
  norm_num [band]
  ring

/-- Eine gemeinsame Bewegung mit 7 liefert zusätzlich dessen Volumenreaktion. -/
theorem with_seven :
    cut N t (insert 7 band) = node N t 7 + delta N t := by
  rw [delta, sum_nodes, sum_nodes, Finset.sum_insert (by decide : 7 ∉ band)]

/-- Bei alter Stationarität an 7 hebt die Stellerableitung dessen Beitrag auf.
Der Term S enthält die von der Volumenwirkung abzuziehende Stellerwirkung. -/
theorem corrected {S : ℝ → ℝ} {p : ℝ} (h7 : node N t 7 = p)
    (hs : HasDerivAt S p 0) :
    HasDerivAt (fun h => action N (shift t (insert 7 band) h) - S h) (delta N t) 0 := by
  have hz := (variation N t (insert 7 band)).fun_sub hs
  rwa [with_seven, h7, add_sub_cancel_left] at hz

/-- Die äusseren Reaktionen bei 0, 1, 2, T bleiben frei. Innen gilt alte
Stationarität mit Stellern bei 3, 7 und auf Z. -/
def Stationary (T : ℕ) (p : ℕ → ℝ) : Prop :=
  ∀ v ∈ Finset.range (T+1), v ∉ band → v ∉ outer T →
    node N t v = if v ∈ controls then p v else 0

theorem outside {T : ℕ} {p : ℕ → ℝ} (hT : 22 < T)
    (hv : Covered N (Finset.range (T+1))) (hs : Stationary N t T p) :
    delta N t = -((∑ v ∈ outer T, node N t v) + ∑ v ∈ controls, p v) := by
  let U := Finset.range (T+1)
  have sub : band ⊆ U := by
    intro v h
    simp [band] at h
    simp [U]
    omega
  have ext : outer T ⊆ U \ band := by
    intro v h
    simp [outer] at h
    simp [U, band]
    omega
  have act : controls ⊆ (U \ band) \ outer T := by
    intro v h
    simp [controls] at h
    simp [U, band, outer]
    omega
  have rest : (∑ v ∈ (U \ band) \ outer T, node N t v) = ∑ v ∈ controls, p v := by
    rw [← Finset.sum_subset act (f := node N t) (by
      intro v h hnot
      obtain ⟨g,k⟩ := Finset.mem_sdiff.mp h
      obtain ⟨u,b⟩ := Finset.mem_sdiff.mp g
      rw [hs v u b k, if_neg hnot])]
    apply Finset.sum_congr rfl
    intro v h
    obtain ⟨g,k⟩ := Finset.mem_sdiff.mp (act h)
    obtain ⟨u,b⟩ := Finset.mem_sdiff.mp g
    rw [hs v u b k, if_pos h]
  rw [delta, complement N t hv sub, sum_nodes, ← Finset.sum_sdiff ext, rest, add_comm]

theorem exterior_formula {T : ℕ} {p : ℕ → ℝ} (hT : 22 < T)
    (hv : Covered N (Finset.range (T+1))) (hs : Stationary N t T p) :
    delta N t = -(node N t 0 + node N t 1 + node N t 2 + node N t T +
      p 3 + p 7 + p 15 + p 17 + p 20 + p 22) := by
  rw [outside N t hT hv hs]
  have h0 : 0 ≠ T := by omega
  have h1 : 1 ≠ T := by omega
  have h2 : 2 ≠ T := by omega
  norm_num [outer, controls, h0, h1, h2]
  ring

end
end X6Strom.Schnitt
