-- SPDX-License-Identifier: Apache-2.0
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
# Umkehrung der Startbedingungen

Bei W = 2048 gelten drei Bedingungen für die vier Stellkräfte. Ihre
Übersetzung in Uhrbedingungen benötigt nur eine gemeinsame von null
verschiedene Stellerkonstante K. Im zweiten Teil sind die Feldwerte bei
8, 10 und T vorgegeben. Aus den vier Feldgleichungen folgen bei regulären
Koeffizienten der fehlende Feldwert bei 9 und die Präparation a,b,c.
Die Zeiten und Gewichte sind bei dieser Inversion bereits gegeben.
-/
namespace X6Rueck.Start
noncomputable section

def offset (z : ℕ → ℝ) : ℝ := (z 15 + z 17 + z 20 + z 22)/5

def control (K : ℝ) (z : ℕ → ℝ) (i : ℕ) : ℝ := K*(z i - offset z)

def balanced (p : ℕ → ℝ) : Prop := p 15 = 0 ∧ p 22 = 0 ∧ p 17 + p 20 = 0

theorem offsets_iff {K : ℝ} (hK : K ≠ 0) (z : ℕ → ℝ) :
    balanced (control K z) ↔ z 15 = 0 ∧ z 22 = 0 ∧ z 17 + z 20 = 0 := by
  unfold balanced control
  rw [← mul_add, mul_eq_zero, or_iff_right hK, mul_eq_zero, or_iff_right hK,
    mul_eq_zero, or_iff_right hK]
  unfold offset
  constructor <;> rintro ⟨a,b,c⟩ <;> refine ⟨?_,?_,?_⟩ <;> linarith only [a,b,c]

theorem clocks_iff {K : ℝ} (hK : K ≠ 0) (t τ : ℕ → ℝ) :
    balanced (control K (fun i => t i - τ i)) ↔
      t 15 = τ 15 ∧ t 22 = τ 22 ∧ t 17+t 20 = τ 17+τ 20 := by
  rw [offsets_iff hK]
  constructor <;> rintro ⟨a,b,c⟩ <;> refine ⟨?_,?_,?_⟩ <;> linarith only [a,b,c]

/-- Die beiden Einzelkräfte bei 17 und 20 dürfen entgegengesetzt und ungleich null sein. -/
theorem free_pair {K : ℝ} (hK : K ≠ 0) {z : ℕ → ℝ} (h : balanced (control K z)) :
    control K z 17 = K*z 17 ∧ control K z 20 = -(K*z 17) := by
  obtain ⟨a,b,c⟩ := (offsets_iff hK z).mp h
  have e : offset z = 0 := by unfold offset; linarith only [a,b,c]
  have f : z 20 = -z 17 := by linarith only [c]
  simp only [control, e, sub_zero, f, mul_neg, and_self]

structure Data where
  q8 : ℝ
  q10 : ℝ
  qT : ℝ
  e8 : ℝ
  e9 : ℝ
  e10 : ℝ
  eT : ℝ
  ρ8 : ℝ
  ρ9 : ℝ
  ρ10 : ℝ

structure Result where
  q9 : ℝ
  a : ℝ
  b : ℝ
  c : ℝ

/-- Die vier partiellen Ableitungen nach q₈,q₉,q₁₀ und qT mit dem Faktor k. -/
def equations (k m : ℝ) (d : Data) (x : Result) : Prop :=
  k * (m*(2*d.q8-x.a-x.q9) - (d.q8-d.e8) - (d.q8-d.ρ8)) = 0 ∧
  k * (m*(2*x.q9-d.q8-d.q10) - (x.q9-d.e9) - (x.q9-d.ρ9)) = 0 ∧
  k * (m*(d.q10-x.q9-x.b) - (d.q10-d.e10) - (d.q10-d.ρ10)) = 0 ∧
  k * (m*(d.qT-x.c) - (d.qT-d.eT) - d.qT) = 0

def middle (m : ℝ) (d : Data) : ℝ :=
  (m*(d.q8+d.q10)-d.e9-d.ρ9)/(2*m-2)

def solve (m : ℝ) (d : Data) : Result :=
  let q := middle m d
  ⟨q, 2*d.q8-q-(2*d.q8-d.e8-d.ρ8)/m,
    d.q10-q-(2*d.q10-d.e10-d.ρ10)/m, d.qT-(2*d.qT-d.eT)/m⟩

variable {k m : ℝ}

theorem middle_iff (hk : k ≠ 0) (h1 : m-1 ≠ 0) (d : Data) (q : ℝ) :
    k*(m*(2*q-d.q8-d.q10) - (q-d.e9) - (q-d.ρ9)) = 0 ↔ q = middle m d := by
  have h : 2*m-2 ≠ 0 := by intro z; apply h1; linarith only [z]
  rw [mul_eq_zero, or_iff_right hk, middle, eq_div_iff h]
  constructor <;> intro e <;> linarith only [e]

theorem preparation_iff (hk : k ≠ 0) (hm : m ≠ 0) (u q e ρ a : ℝ) :
    k*(m*(u-a) - (q-e) - (q-ρ)) = 0 ↔ a = u-(2*q-e-ρ)/m := by
  rw [mul_eq_zero, or_iff_right hk, eq_sub_iff_add_eq, add_comm, ← eq_sub_iff_add_eq,
    div_eq_iff hm]
  constructor <;> intro h <;> linarith only [h]

/-- Diese Inversion verlangt weder m ≠ 2 noch die Invertierbarkeit der
Matrix des Vorwärtsproblems mit fest vorgegebener Präparation. -/
theorem solve_iff (hk : k ≠ 0) (hm : m ≠ 0) (h1 : m-1 ≠ 0) (d : Data) (x : Result) :
    equations k m d x ↔ x = solve m d := by
  have hT := preparation_iff hk hm d.qT d.qT d.eT 0 x.c
  simp only [sub_zero] at hT
  rw [equations, show 2*d.q8-x.a-x.q9 = 2*d.q8-x.q9-x.a by ring,
    preparation_iff hk hm, middle_iff hk h1, preparation_iff hk hm, hT]
  constructor
  · rintro ⟨a,q,b,c⟩
    change (⟨x.q9,x.a,x.b,x.c⟩ : Result) = _
    rw [a,b,c,q]
    rfl
  · rintro rfl
    exact ⟨rfl,rfl,rfl,rfl⟩

theorem unique (hk : k ≠ 0) (hm : m ≠ 0) (h1 : m-1 ≠ 0) (d : Data) :
    ∃! x, equations k m d x :=
  ⟨solve m d, (solve_iff hk hm h1 d _).mpr rfl, fun x h => (solve_iff hk hm h1 d x).mp h⟩

/-- Im singulären Fall m = 1 liefert jede Lösung eine ganze Familie.
Dieser Befund betrifft ausschliesslich die vier angeführten Feldgleichungen. -/
theorem free_middle {d : Data} {x : Result} (h : equations k 1 d x) (u : ℝ) :
    equations k 1 d ⟨x.q9+u, x.a-u, x.b-u, x.c⟩ := by
  obtain ⟨a,b,c,e⟩ := h
  refine ⟨?_,?_,?_,e⟩ <;> dsimp only <;> linarith only [a,b,c]

end
end X6Rueck.Start
