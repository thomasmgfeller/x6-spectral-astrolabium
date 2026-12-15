-- SPDX-License-Identifier: Apache-2.0
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
# Starre bei einer auf die Zukunft von 8 beschränkten Änderung

Für j ∈ {8,9,10} stehen u j und v j für Δ(w_j t_j) und Δw_j.
Bei fester Ordnung und unveränderten übrigen Feldern ist die Änderung
eines ausgehenden Terms an i ausserhalb dieser Menge gleich
c_ij (u j - t_i v j). Die eingehenden Terme bleiben unverändert, sofern
keine Rückkante aus der Menge nach i existiert. Die sechs unten
angegebenen Zeilen setzen unveränderte Reaktionen an den sechs früheren
Ereignissen voraus. Die Zuordnung der Koeffizienten zur Ordnung und
die Zeitfenster der Zeugen sind separat zu prüfen.

Die Folgerung ist eine endliche Identität. Sie setzt keine Linearisierung
und keine Stationarität der drei veränderlichen Ereignisse voraus.
-/
namespace X6Mess.Starre
noncomputable section

theorem flow_change (c a t w t' w' : ℝ) :
    c*w'*(t'-a) - c*w*(t-a) = c*((w'*t'-w*t) - a*(w'-w)) := by
  ring

/-- Zwei Reaktionen an verschiedenen festen Zeiten bestimmen beide Änderungen. -/
theorem two_clocks {a b k u v p q : ℝ} (hab : a ≠ b) (hk : k ≠ 0)
    (hp : k*(u-a*v) = p) (hq : k*(u-b*v) = q) :
    u = (a*q-b*p)/(k*(a-b)) ∧ v = (q-p)/(k*(a-b)) := by
  have h := mul_ne_zero hk (sub_ne_zero.mpr hab)
  rw [← hp, ← hq, eq_div_iff h, eq_div_iff h]
  constructor <;> ring

theorem pair {a b u v : ℝ} (hab : a ≠ b)
    (ha : -8*(u-a*v) = 0) (hb : -8*(u-b*v) = 0) : u = 0 ∧ v = 0 := by
  simpa using two_clocks hab (by norm_num : (-8 : ℝ) ≠ 0) ha hb

structure Rows (t u v : ℕ → ℝ) : Prop where
  r11 : -8*(u 8-t 11*v 8) = 0
  r16 : -8*(u 8-t 16*v 8) = 0
  r12 : 16*(u 8-t 12*v 8) + -8*(u 9-t 12*v 9) = 0
  r13 : 16*(u 8-t 13*v 8) + -8*(u 9-t 13*v 9) = 0
  r14 : -9*(u 8-t 14*v 8) + 16*(u 9-t 14*v 9) + -8*(u 10-t 14*v 10) = 0
  r19 : -9*(u 8-t 19*v 8) + 16*(u 9-t 19*v 9) + -8*(u 10-t 19*v 10) = 0

variable {t u v w t' w' : ℕ → ℝ}

theorem six_rows (h : Rows t u v) (a : t 11 ≠ t 16) (b : t 12 ≠ t 13)
    (c : t 14 ≠ t 19) :
    (u 8 = 0 ∧ v 8 = 0) ∧ (u 9 = 0 ∧ v 9 = 0) ∧ (u 10 = 0 ∧ v 10 = 0) := by
  have p := pair a h.r11 h.r16
  have q : u 9 = 0 ∧ v 9 = 0 := by
    apply pair b
    · simpa [p.1, p.2] using h.r12
    · simpa [p.1, p.2] using h.r13
  refine ⟨p, q, pair c ?_ ?_⟩
  · simpa [p.1, p.2, q.1, q.2] using h.r14
  · simpa [p.1, p.2, q.1, q.2] using h.r19

/-- Benötigte einseitige Schranken aus den Zeitfenstern der Vorstudie. -/
structure Window (t : ℕ → ℝ) : Prop where
  l11 : 4722/1000 ≤ t 11
  u16 : t 16 ≤ 4001/1000
  l12 : 4916/1000 ≤ t 12
  u13 : t 13 ≤ 4819/1000
  l14 : 6268/1000 ≤ t 14
  u19 : t 19 ≤ 5001/1000

theorem separated (h : Window t) :
    t 11 ≠ t 16 ∧ t 12 ≠ t 13 ∧ t 14 ≠ t 19 := by
  refine ⟨?_, ?_, ?_⟩
  · linarith only [h.l11, h.u16]
  · linarith only [h.l12, h.u13]
  · linarith only [h.l14, h.u19]

theorem recover {a b x y : ℝ} (hx : x ≠ 0) (h : y*b-x*a = 0 ∧ y-x = 0) :
    b = a ∧ y = x := by
  have hy := sub_eq_zero.mp h.2
  have he := sub_eq_zero.mp h.1
  rw [hy] at he
  exact ⟨mul_left_cancel₀ hx he, hy⟩

/-- Bei nichtverschwindenden alten Gewichten bleiben auch die Zeiten fest. -/
theorem rigidity (hw : ∀ j ∈ [8,9,10], w j ≠ 0) (ht : Window t)
    (h : Rows t (fun j => w' j*t' j - w j*t j) (fun j => w' j - w j)) :
    ∀ j ∈ [8,9,10], t' j = t j ∧ w' j = w j := by
  obtain ⟨a,b,c⟩ := separated ht
  obtain ⟨p,q,r⟩ := six_rows h a b c
  intro j hj
  apply recover (hw j hj)
  simp only [List.mem_cons, List.not_mem_nil, or_false] at hj
  rcases hj with rfl | rfl | rfl
  · exact p
  · exact q
  · exact r

end
end X6Mess.Starre
