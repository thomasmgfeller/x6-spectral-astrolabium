-- SPDX-License-Identifier: Apache-2.0
import Mathlib.Analysis.Calculus.Deriv.Add
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Analysis.Calculus.Deriv.Pow
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
# Elimination des linearen Randfelds

Die Komponenten entsprechen den Ereignissen 8, 9, 10. Bei der Feldvariation
bleiben die Abweichungen e und ρ sowie die Präparation a,b,c fest. Die
Elimination bestimmt die Feldantwort bei vorgegebenen Eingaben. Die
Gleichungen der Zeiten und Gewichte müssen zusätzlich erfüllt sein.
-/
namespace X6Rueck.Feld
noncomputable section

structure Triple where
  x : ℝ
  y : ℝ
  z : ℝ

def dot (x y : Triple) := x.x*y.x + x.y*y.y + x.z*y.z
def add (x y : Triple) : Triple := ⟨x.x+y.x,x.y+y.y,x.z+y.z⟩
def sub (x y : Triple) : Triple := ⟨x.x-y.x,x.y-y.y,x.z-y.z⟩
def scale (k : ℝ) (x : Triple) : Triple := ⟨k*x.x,k*x.y,k*x.z⟩

def mat (m : ℝ) (q : Triple) : Triple :=
  ⟨(2*m-2)*q.x - m*q.y, -m*q.x + (2*m-2)*q.y - m*q.z, -m*q.y + (m-2)*q.z⟩

def rhs (m a b : ℝ) (e ρ : Triple) : Triple :=
  ⟨m*a-e.x-ρ.x, -e.y-ρ.y, m*b-e.z-ρ.z⟩

def det (m : ℝ) : ℝ := m^3 - 12*m^2 + 20*m - 8

def adj (m : ℝ) (v : Triple) : Triple :=
  let d := 2*m-2
  let z := m-2
  ⟨(d*z-m^2)*v.x + m*z*v.y + m^2*v.z,
    m*z*v.x + d*z*v.y + m*d*v.z,
    m^2*v.x + m*d*v.y + (d^2-m^2)*v.z⟩

def inv (m : ℝ) (v : Triple) : Triple := scale (det m)⁻¹ (adj m v)
def solve (m a b : ℝ) (e ρ : Triple) := inv m (rhs m a b e ρ)
def side (m c eT : ℝ) : ℝ := (m*c-eT)/(m-2)
def force (k : ℝ) (q e : Triple) : Triple := scale k (sub q e)

theorem determinant (m : ℝ) :
    det m = (2*m-2)^2*(m-2) - m^2*((2*m-2)+(m-2)) := by
  unfold det
  ring

theorem mat_adj (m : ℝ) (v : Triple) : mat m (adj m v) = scale (det m) v := by
  simp only [mat, adj, scale, det, Triple.mk.injEq]
  refine ⟨?_,?_,?_⟩ <;> ring

theorem adj_mat (m : ℝ) (v : Triple) : adj m (mat m v) = scale (det m) v := by
  simp only [mat, adj, scale, det, Triple.mk.injEq]
  refine ⟨?_,?_,?_⟩ <;> ring

theorem linear (m k : ℝ) (v : Triple) : mat m (scale k v) = scale k (mat m v) := by
  simp only [mat, scale, Triple.mk.injEq]
  refine ⟨?_,?_,?_⟩ <;> ring

theorem cancel {t : ℝ} (ht : t ≠ 0) (v : Triple) : scale t⁻¹ (scale t v) = v := by
  simp only [scale, inv_mul_cancel_left₀ ht]

variable {m k : ℝ}

theorem right_inverse (hd : det m ≠ 0) (v : Triple) : mat m (inv m v) = v := by
  rw [inv, linear, mat_adj, cancel hd]

theorem left_inverse (hd : det m ≠ 0) (v : Triple) : inv m (mat m v) = v := by
  rw [inv, adj_mat, cancel hd]

theorem solve_iff (hd : det m ≠ 0) (a b : ℝ) (e ρ q : Triple) :
    mat m q = rhs m a b e ρ ↔ q = solve m a b e ρ := by
  constructor
  · intro h
    rw [solve, ← h, left_inverse hd]
  · rintro rfl
    exact right_inverse hd _

theorem unique (hd : det m ≠ 0) (a b : ℝ) (e ρ : Triple) :
    ∃! q, mat m q = rhs m a b e ρ :=
  ⟨solve m a b e ρ, right_inverse hd _, fun q h => (solve_iff hd a b e ρ q).mp h⟩

theorem side_iff (hm : m-2 ≠ 0) (c eT qT : ℝ) :
    (m-2)*qT = m*c-eT ↔ qT = side m c eT := by
  rw [side, eq_div_iff hm, mul_comm (m-2)]

/-- Bei m=2 kann der Nebenast keine eindeutige Feldantwort liefern. -/
theorem singular_side (c eT qT : ℝ) :
    ((2:ℝ)-2)*qT = 2*c-eT ↔ eT = 2*c := by
  constructor <;> intro h <;> linarith

/-- Bei unveränderter Präparation hängt die Änderung nur von δe+δρ ab. -/
theorem superposition (m a b : ℝ) (e ρ de dρ : Triple) :
    solve m a b (add e de) (add ρ dρ) =
      sub (solve m a b e ρ) (inv m (add de dρ)) := by
  simp only [solve, rhs, inv, scale, adj, sub, add, Triple.mk.injEq]
  refine ⟨?_,?_,?_⟩ <;> ring

def cell (k m q p e r : ℝ) : ℝ := k/2*(m*(q-p)^2-(q-e)^2-(q-r)^2)

def chain (k m a b : ℝ) (q e ρ : Triple) : ℝ :=
  cell k m q.x a e.x ρ.x + cell k m q.y q.x e.y ρ.y +
    cell k m q.z q.y e.z ρ.z - k*m*b*q.z

def line (x v : Triple) (u : ℝ) := add x (scale u v)

def part (k m q p e r dq dp de dr : ℝ) : ℝ :=
  k*(m*(q-p)*(dq-dp) - (q-e)*(dq-de) - (q-r)*(dq-dr))

theorem cell_derivative (k m q p e r dq dp de dr : ℝ) :
    HasDerivAt (fun u => cell k m (q+u*dq) (p+u*dp) (e+u*de) (r+u*dr))
      (part k m q p e r dq dp de dr) 0 := by
  have h (x v : ℝ) : HasDerivAt (fun u : ℝ => x+u*v) v 0 := by
    simpa using ((hasDerivAt_id' (0 : ℝ)).mul_const v).const_add x
  have z := ((((((h q dq).fun_sub (h p dp)).fun_pow 2).const_mul m).fun_sub
    (((h q dq).fun_sub (h e de)).fun_pow 2)).fun_sub
    (((h q dq).fun_sub (h r dr)).fun_pow 2)).const_mul (k/2)
  convert z using 1
  unfold part
  ring

/-- Die dreigliedrige Kette enthält am freien Ende die Last −k m b q₁₀. -/
theorem variation (k m a b : ℝ) (q e ρ dq de dρ : Triple) :
    HasDerivAt (fun u => chain k m a b (line q dq u) (line e de u) (line ρ dρ u))
      (k*dot (sub (mat m q) (rhs m a b e ρ)) dq +
        dot (force k q e) de + dot (force k q ρ) dρ) 0 := by
  have p8 := cell_derivative k m q.x a e.x ρ.x dq.x 0 de.x dρ.x
  simp only [mul_zero, add_zero] at p8
  have p9 := cell_derivative k m q.y q.x e.y ρ.y dq.y dq.x de.y dρ.y
  have p10 := cell_derivative k m q.z q.y e.z ρ.z dq.z dq.y de.z dρ.z
  have b10 := (((hasDerivAt_id' (0:ℝ)).mul_const dq.z).const_add q.z).const_mul (k*m*b)
  convert (((p8.fun_add p9).fun_add p10).fun_sub b10) using 1
  unfold part dot force scale sub mat rhs
  ring

theorem stationary (hk : k ≠ 0) (hd : det m ≠ 0) (a b : ℝ) (q e ρ : Triple) :
    (∀ dq, k*dot (sub (mat m q) (rhs m a b e ρ)) dq = 0) ↔
    q = solve m a b e ρ := by
  rw [← solve_iff hd]
  constructor
  · intro h
    have z (dq : Triple) := (mul_eq_zero.mp (h dq)).resolve_left hk
    have same (v w : Triple) (h₀ : ∀ dq, dot (sub v w) dq = 0) : v = w := by
      have x : v.x = w.x := by simpa [dot, sub, sub_eq_zero] using h₀ ⟨1,0,0⟩
      have y : v.y = w.y := by simpa [dot, sub, sub_eq_zero] using h₀ ⟨0,1,0⟩
      have z' : v.z = w.z := by simpa [dot, sub, sub_eq_zero] using h₀ ⟨0,0,1⟩
      change (⟨v.x,v.y,v.z⟩ : Triple) = ⟨w.x,w.y,w.z⟩
      rw [x,y,z']
    exact same _ _ z
  · intro h dq
    simp [h, sub, dot]

/-- Nach Einsetzen der Feldlösung bleiben f und g als Eingangsreaktionen.
Die Richtungsänderung des Felds darf dabei beliebig sein. -/
theorem reduced (hd : det m ≠ 0) (k a b : ℝ) (e ρ dq de dρ : Triple) :
    let q := solve m a b e ρ
    HasDerivAt (fun u => chain k m a b (line q dq u) (line e de u) (line ρ dρ u))
      (dot (force k q e) de + dot (force k q ρ) dρ) 0 := by
  have h := variation k m a b (solve m a b e ρ) e ρ dq de dρ
  rw [show mat m (solve m a b e ρ) = rhs m a b e ρ from right_inverse hd _] at h
  simpa only [dot, sub, sub_self, zero_mul, mul_zero, add_zero, zero_add] using h

/-- Entlang gerader Änderungen der Eingaben ist die Feldlösung selbst affin. -/
theorem field_line (m a b : ℝ) (e ρ de dρ : Triple) (u : ℝ) :
    solve m a b (line e de u) (line ρ dρ u) =
      line (solve m a b e ρ) (scale (-1) (inv m (add de dρ))) u := by
  unfold line
  rw [superposition]
  simp only [scale, inv, adj, sub, add, Triple.mk.injEq]
  refine ⟨?_,?_,?_⟩ <;> ring

/-- Erste Variation der Funktion, in die q bereits vollständig eingesetzt ist. -/
theorem effective (hd : det m ≠ 0) (k a b : ℝ) (e ρ de dρ : Triple) :
    let q := solve m a b e ρ
    HasDerivAt (fun u => chain k m a b (solve m a b (line e de u) (line ρ dρ u))
        (line e de u) (line ρ dρ u))
      (dot (force k q e) de + dot (force k q ρ) dρ) 0 := by
  simp only [field_line]
  exact reduced hd _ _ _ _ _ _ _ _

/-- Für die Seitenzelle gilt ρT = 0. -/
theorem side_variation (k m c qT eT dqT deT : ℝ) :
    HasDerivAt (fun u => cell k m (qT+u*dqT) c (eT+u*deT) 0)
      (k*((m-2)*qT-(m*c-eT))*dqT + k*(qT-eT)*deT) 0 := by
  have h := cell_derivative k m qT c eT 0 dqT 0 deT 0
  simp only [mul_zero, add_zero] at h
  convert h using 1
  unfold part
  ring

theorem side_stationary (hk : k ≠ 0) (hm : m-2 ≠ 0) (c eT qT : ℝ) :
    k*((m-2)*qT-(m*c-eT)) = 0 ↔ qT = side m c eT := by
  rw [mul_eq_zero, or_iff_right hk, sub_eq_zero, side_iff hm]

/-- Aus δeᵢ = δtᵢ−δtᵢ₋₁ und δeT = (δtT−δt₀)/8 folgt die Zeitbilanz. -/
theorem time_exchange (f : Triple) (fT t0 t7 t8 t9 t10 tT : ℝ) :
    dot f ⟨t8-t7,t9-t8,t10-t9⟩ + fT*((tT-t0)/8) =
      (-f.x)*t7 + (f.x-f.y)*t8 + (f.y-f.z)*t9 + f.z*t10 +
      (fT/8)*tT - (fT/8)*t0 := by
  unfold dot
  ring

theorem weight_exchange (g dw : Triple) (s : ℝ) :
    dot g ⟨dw.x/s,dw.y/s,dw.z/s⟩ = (g.x/s)*dw.x + (g.y/s)*dw.y + (g.z/s)*dw.z := by
  unfold dot
  ring

end
end X6Rueck.Feld
