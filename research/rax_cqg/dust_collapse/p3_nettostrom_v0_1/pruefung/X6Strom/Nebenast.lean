-- SPDX-License-Identifier: Apache-2.0
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
# Eindeutigkeit aus fünf Nebenastzeilen

A, B sind erstes Moment und Gewicht bei 21, C, D die entsprechenden
Summen über die Eltern von T und E das erste Moment bei T.
Die Kopplungen l und g legen die betrachtete Ordnung fest.
-/
namespace X6Strom.Nebenast
noncomputable section

structure Input where
  d3 : ℝ
  d4 : ℝ
  d15 : ℝ
  d19 : ℝ
  d22 : ℝ
  l : ℝ
  g : ℝ

structure State where
  A : ℝ
  B : ℝ
  C : ℝ
  D : ℝ
  E : ℝ

def row (p : Input) (x : State) (a d : ℝ) : ℝ :=
  a*(x.A+d*x.B) - 9*(x.C+d*x.D) + p.g*x.E

def read (p : Input) (x : State) : ℝ × ℝ × ℝ × ℝ × ℝ :=
  (-8*(x.C+p.d3*x.D), x.C+p.d4*x.D+p.l*x.E,
    16*(x.A+p.d15*x.B)-8*(x.C+p.d15*x.D),
    row p x 1 p.d19, row p x (20225/256) p.d22)

def u (p : Input) (a d : ℝ) : ℝ := a*(d-p.d15)
def v (p : Input) (a d : ℝ) : ℝ :=
  a*(p.d15-p.d3)/2 - 9*(d-p.d3) + p.g*(p.d3-p.d4)/p.l

def det (p : Input) : ℝ :=
  u p 1 p.d19 * v p (20225/256) p.d22 - u p (20225/256) p.d22 * v p 1 p.d19

def diff (x y : State) : State :=
  ⟨x.A-y.A, x.B-y.B, x.C-y.C, x.D-y.D, x.E-y.E⟩

variable {p : Input} {x y : State}

theorem difference (h : read p x = read p y) : read p (diff x y) = (0,0,0,0,0) := by
  simp only [read, row, diff, Prod.mk.injEq] at h ⊢
  obtain ⟨a,b,c,d,e⟩ := h
  refine ⟨?_,?_,?_,?_,?_⟩
  · linarith only [a]
  · linarith only [b]
  · linarith only [c]
  · linarith only [d]
  · linarith only [e]

theorem kernel (hl : p.l ≠ 0) (hd : det p ≠ 0)
    (h : read p x = (0,0,0,0,0)) : x = ⟨0,0,0,0,0⟩ := by
  simp only [read, Prod.mk.injEq] at h
  obtain ⟨h3,h4,h15,h19,h22⟩ := h
  have hc : x.C = -p.d3*x.D := by linarith only [h3]
  have he : x.E = (p.d3-p.d4)/p.l*x.D := by
    rw [div_mul_eq_mul_div, eq_div_iff hl]
    linarith only [hc,h4]
  have ha : x.A = -p.d15*x.B + (p.d15-p.d3)/2*x.D := by linarith only [hc,h15]
  have reduced (a d : ℝ) (hr : row p x a d = 0) :
      u p a d * x.B + v p a d * x.D = 0 := by
    rw [row, ha, hc, he] at hr
    unfold u v
    simp only [div_eq_mul_inv] at hr ⊢
    linarith only [hr]
  have r := reduced _ _ h19
  have s := reduced _ _ h22
  have hb : x.B = 0 := by
    apply mul_left_cancel₀ hd
    rw [mul_zero, det]
    linarith only [congrArg (fun t => t * v p (20225/256) p.d22) r,
                   congrArg (fun t => t * v p 1 p.d19) s]
  have hz : x.D = 0 := by
    apply mul_left_cancel₀ hd
    rw [mul_zero, det]
    linarith only [congrArg (fun t => t * u p (20225/256) p.d22) r,
                   congrArg (fun t => t * u p 1 p.d19) s]
  calc
    x = ⟨x.A,x.B,x.C,x.D,x.E⟩ := rfl
    _ = _ := by simp only [ha, hc, he, hb, hz, mul_zero, add_zero]

theorem injective (hl : p.l ≠ 0) (hd : det p ≠ 0) : Function.Injective (read p) := by
  intro x y h
  have z := kernel hl hd (difference h)
  cases x
  cases y
  simpa only [diff, State.mk.injEq, sub_eq_zero] using z

end
end X6Strom.Nebenast
