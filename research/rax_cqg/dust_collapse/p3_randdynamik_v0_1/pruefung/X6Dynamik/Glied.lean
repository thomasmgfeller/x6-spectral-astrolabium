-- SPDX-License-Identifier: Apache-2.0
import Mathlib.Analysis.Calculus.Deriv.Add
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Analysis.Calculus.Deriv.Pow
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
# Variation eines Randglieds

q und p sind der aktuelle und der vorherige Wert des Skalarfelds.
e und r sind die normierten Abweichungen von Länge und Gewicht.
Die Koeffizienten k und m bleiben bei der Variation fest.
-/
namespace X6Dynamik.Glied
noncomputable section

def cell (k m q p e r : ℝ) : ℝ := k/2 * (m*(q-p)^2 - (q-e)^2 - (q-r)^2)

theorem variation (k m : ℝ) {q p e r : ℝ → ℝ} {s dq dp de dr : ℝ}
    (hq : HasDerivAt q dq s) (hp : HasDerivAt p dp s)
    (he : HasDerivAt e de s) (hr : HasDerivAt r dr s) :
    HasDerivAt (fun x => cell k m (q x) (p x) (e x) (r x))
      (k * (m*(q s-p s)*(dq-dp) - (q s-e s)*(dq-de) - (q s-r s)*(dq-dr))) s := by
  have h := (((((hq.fun_sub hp).fun_pow 2).const_mul m).fun_sub
    ((hq.fun_sub he).fun_pow 2)).fun_sub ((hq.fun_sub hr).fun_pow 2)).const_mul (k/2)
  convert h using 1
  ring

def momentum (k m q p : ℝ) : ℝ := k*m*(q-p)

def force (k q e : ℝ) : ℝ := k*(q-e)

variable (k m q p e r dq dp de dr : ℝ)

/-- Die beiden Abweichungen liefern je einen Beitrag zur Impulsbilanz. -/
theorem balance :
    k * (m*(q-p)*(dq-dp) - (q-e)*(dq-de) - (q-r)*(dq-dr)) =
      (momentum k m q p - force k q e - force k q r)*dq -
      momentum k m q p*dp + force k q e*de + force k q r*dr := by
  unfold momentum force
  ring

/-- Am inneren Knoten trägt das Folgeglied den negativen Anschlussimpuls bei. -/
theorem stationary (next : ℝ) :
    (∀ h : ℝ, k * (m*(q-p)*h - (q-e)*h - (q-r)*h) - next*h = 0) ↔
    momentum k m q p - next = force k q e + force k q r := by
  unfold momentum force
  constructor
  · intro hyp
    linarith only [hyp 1]
  · intro hyp h
    have hx := congrArg (fun z : ℝ => z*h) hyp
    dsimp only at hx
    linarith only [hx]

/-- Exakte Entwicklung der quadratischen Wirkung in einer beliebigen Richtung. -/
theorem finite_step (h : ℝ) :
    cell k m (q+h*dq) (p+h*dp) (e+h*de) (r+h*dr) =
    cell k m q p e r +
      h * (k*(m*(q-p)*(dq-dp) - (q-e)*(dq-de) - (q-r)*(dq-dr))) +
      h^2 * cell k m dq dp de dr := by
  unfold cell
  ring

theorem second_difference (h : ℝ) :
    cell k m (q+h*dq) (p+h*dp) (e+h*de) (r+h*dr) -
      2 * cell k m q p e r +
      cell k m (q+(-h)*dq) (p+(-h)*dp) (e+(-h)*de) (r+(-h)*dr) =
      h^2 * k * (m*(dq-dp)^2 - (dq-de)^2 - (dq-dr)^2) := by
  rw [finite_step, finite_step k m q p e r dq dp de dr (-h)]
  unfold cell
  ring

/-- Die gemeinsame Verschiebung aller vier Argumente ist wirkungsneutral. -/
theorem shift (h : ℝ) :
    cell k m (q+h) (p+h) (e+h) (r+h) = cell k m q p e r := by
  simp only [cell, add_sub_add_right_eq_sub]

end
end X6Dynamik.Glied
