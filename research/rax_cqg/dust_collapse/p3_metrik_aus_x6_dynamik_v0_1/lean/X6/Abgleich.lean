-- SPDX-License-Identifier: Apache-2.0
import X6.Ordnung
import X6.Mittel
import X6.Minoren

/-! Die Zeitbereiche der beiden Schichttests enthalten die Basisintervalle. -/
namespace X6.Abgleich
open Positiv Basis Ordnung
set_option maxHeartbeats 4000000
set_option maxRecDepth 8192

def series : Serie → Minoren.Series
  | .H => .H
  | .G => .G

theorem inclusion (g : Serie) :
    Minoren.used.all (fun i =>
      let a := Minoren.input (series g) i
      decide ((bounds g i).2 ≠ 0 ∨ i = 0) &&
      decide (a.c - a.rad ≤ ((bounds g i).1 : ℤ) ∧
        ((bounds g i).2 : ℤ) ≤ a.c + a.rad)) = true := by
  cases g <;> decide +kernel

theorem quader {g : Serie} {t : ℕ → ℝ} (h : boxTime g t) :
    Minoren.InBox (series g) t := by
  intro i
  by_cases hi : i ∈ Minoren.used
  · have e := List.all_eq_true.mp (inclusion g) i hi
    simp only [Bool.and_eq_true,decide_eq_true_eq] at e
    have lo := (Int.cast_le (R := ℝ)).mpr e.2.1
    have up := (Int.cast_le (R := ℝ)).mpr e.2.2
    push_cast at lo up
    have ht := h i e.1
    rw [Minoren.times, if_pos hi, abs_le]
    constructor <;> linarith only [lo,up,ht.1,ht.2]
  · rw [Minoren.times, if_neg hi]
    have z : Minoren.input (series g) i = Minoren.A.const 0 := by
      cases g <;> unfold series Minoren.input <;> split
      all_goals first | rfl | exact (hi (by decide)).elim
    rw [z]
    norm_num [Minoren.A.const,Minoren.A.rad]

theorem thinning {g : Serie} {t : ℕ → ℝ} (h : boxTime g t) : Mittel.Box t := by
  constructor
  · have hi := h 0 (by cases g <;> decide)
    cases g <;> norm_num [bounds] at hi <;> constructor <;> linarith only [hi.1,hi.2]
  · have hi := h 1 (by cases g <;> decide)
    cases g <;> norm_num [bounds] at hi <;> constructor <;> linarith only [hi.1,hi.2]
  · have hi := h 2 (by cases g <;> decide)
    cases g <;> norm_num [bounds] at hi <;> constructor <;> linarith only [hi.1,hi.2]
  · have hi := h 15 (by cases g <;> decide)
    cases g <;> norm_num [bounds] at hi <;> constructor <;> linarith only [hi.1,hi.2]
  · have hi := h 16 (by cases g <;> decide)
    cases g <;> norm_num [bounds] at hi <;> constructor <;> linarith only [hi.1,hi.2]
  · have hi := h 17 (by cases g <;> decide)
    cases g <;> norm_num [bounds] at hi <;> constructor <;> linarith only [hi.1,hi.2]
  · have hi := h 19 (by cases g <;> decide)
    cases g <;> norm_num [bounds] at hi <;> constructor <;> linarith only [hi.1,hi.2]
  · have hi := h 20 (by cases g <;> decide)
    cases g <;> norm_num [bounds] at hi <;> constructor <;> linarith only [hi.1,hi.2]
  · have hi := h 21 (by cases g <;> decide)
    cases g <;> norm_num [bounds] at hi <;> constructor <;> linarith only [hi.1,hi.2]
  · have hi := h 22 (by cases g <;> decide)
    cases g <;> norm_num [bounds] at hi <;> constructor <;> linarith only [hi.1,hi.2]
end X6.Abgleich
