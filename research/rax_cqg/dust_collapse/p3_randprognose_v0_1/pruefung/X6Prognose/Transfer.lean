-- SPDX-License-Identifier: Apache-2.0
import Mathlib.LinearAlgebra.BilinearMap
import Mathlib.Analysis.Normed.Module.Basic
import Mathlib.Tactic.Module
import Mathlib.Tactic.Linarith

/-!
# Quadratische Vorhersage und Grenzen der Eindeutigkeit

Für d = W − 2048 werden die beiden Koeffizienten ausschliesslich am
Ausgangszustand berechnet. Der bilineare Anteil darf unsymmetrisch sein.
Das Restglied betrifft den Gleichungsfehler. Ein Abstand zur nächsten
Lösung erfordert zusätzliche Annahmen über das System.
-/
namespace X6Prognose.Transfer
noncomputable section

section
variable {X Y : Type*} [AddCommGroup X] [Module ℝ X] [AddCommGroup Y] [Module ℝ Y]

def system (G₀ : Y) (J : X →ₗ[ℝ] Y) (B : X →ₗ[ℝ] X →ₗ[ℝ] Y)
    (E : Y) (x₀ x : X) (d : ℝ) : Y :=
  G₀ + J (x-x₀) + B (x-x₀) (x-x₀) + d • E

def trial (x₀ v u : X) (d : ℝ) : X := x₀ + (d • v + d^2 • u)

def first (R : Y → X) (E : Y) : X := -R E

def second (R : Y → X) (B : X →ₗ[ℝ] X →ₗ[ℝ] Y) (E : Y) : X :=
  -R (B (first R E) (first R E))

def predict (R : Y → X) (B : X →ₗ[ℝ] X →ₗ[ℝ] Y) (E : Y) (x₀ : X) (d : ℝ) : X :=
  trial x₀ (first R E) (second R B E) d

theorem expansion (G₀ : Y) (J : X →ₗ[ℝ] Y) (B : X →ₗ[ℝ] X →ₗ[ℝ] Y)
    (E : Y) (x₀ v u : X) (d : ℝ) :
    system G₀ J B E x₀ (trial x₀ v u d) d =
      G₀ + d • (J v + E) + d^2 • (J u + B v v) +
      d^3 • (B v u + B u v) + d^4 • B u u := by
  simp only [system, trial, add_sub_cancel_left, map_add, map_smul,
    LinearMap.add_apply, LinearMap.smul_apply]
  module

variable {J : X →ₗ[ℝ] Y} {R : Y → X}

/-- Eine Rechtsinverse genügt, ihre Linearität ist nicht erforderlich. -/
theorem cancel (h : Function.RightInverse R J) (E : Y) :
    J (first R E) + E = 0 := by
  rw [first, map_neg, h E, neg_add_cancel]

theorem coefficients (h : Function.RightInverse R J)
    (B : X →ₗ[ℝ] X →ₗ[ℝ] Y) (E : Y) :
    J (first R E) + E = 0 ∧
    J (second R B E) + B (first R E) (first R E) = 0 :=
  ⟨cancel h E, cancel h _⟩

/-- Eine einzige Vorhersage ohne Zugriff auf Zustände bei geändertem W. -/
theorem residual (h : Function.RightInverse R J) (G₀ : Y)
    (B : X →ₗ[ℝ] X →ₗ[ℝ] Y) (E : Y) (x₀ : X) (d : ℝ) :
    let v := first R E
    let u := second R B E
    system G₀ J B E x₀ (predict R B E x₀ d) d =
      G₀ + d^3 • (B v u + B u v) + d^4 • B u u := by
  obtain ⟨hv,hu⟩ := coefficients h B E
  simp only [predict, expansion, hv, hu, smul_zero, add_zero]

/-- Bei injektivem J sind die beiden Koeffizienten eindeutig. -/
theorem unique_coefficients (h : Function.RightInverse R J) (hi : Function.Injective J)
    (B : X →ₗ[ℝ] X →ₗ[ℝ] Y) (E : Y) {v u : X}
    (hv : J v + E = 0) (hu : J u + B v v = 0) :
    v = first R E ∧ u = second R B E := by
  obtain ⟨a,b⟩ := coefficients h B E
  have hs : v = first R E := hi (add_right_cancel (hv.trans a.symm))
  rw [hs] at hu
  exact ⟨hs,hi (add_right_cancel (hu.trans b.symm))⟩

end

theorem norm_remainder {X Y : Type*} [AddCommGroup X] [Module ℝ X]
    [NormedAddCommGroup Y] [NormedSpace ℝ Y] {J : X →ₗ[ℝ] Y} {R : Y → X}
    (h : Function.RightInverse R J) (G₀ : Y) (B : X →ₗ[ℝ] X →ₗ[ℝ] Y)
    (E : Y) (x₀ : X) (d : ℝ) :
    let v := first R E
    let u := second R B E
    ‖system G₀ J B E x₀ (predict R B E x₀ d) d - G₀‖ ≤
      |d|^3 * ‖B v u + B u v‖ + |d|^4 * ‖B u u‖ := by
  dsimp only
  rw [residual h, add_assoc, add_sub_cancel_left]
  exact (norm_add_le _ _).trans_eq (by rw [norm_smul, norm_smul, Real.norm_eq_abs,
    Real.norm_eq_abs, abs_pow, abs_pow])

section
variable {History Data : Type*} {valid : History → Prop}
  {view : History → Data} {Δ : History → ℝ} {x y : History}

/-- Gleiche Eingaben und entgegengesetzte Vorzeichen schliessen selbst die
universelle Entscheidung der einen Frage Δ > 0 aus. -/
theorem no_sign (hx : valid x) (hy : valid y) (same : view x = view y)
    (neg : Δ x < 0) (pos : 0 < Δ y) :
    ¬ ∃ test : Data → Prop, ∀ z, valid z → (test (view z) ↔ 0 < Δ z) := by
  rintro ⟨test,h⟩
  have hpos := (h y hy).mpr pos
  rw [← same] at hpos
  exact neg.not_gt ((h x hx).mp hpos)

theorem no_point (hx : valid x) (hy : valid y) (same : view x = view y)
    (neq : Δ x ≠ Δ y) :
    ¬ ∃ f : Data → ℝ, ∀ z, valid z → f (view z) = Δ z := by
  rintro ⟨f,h⟩
  exact neq ((h x hx).symm.trans ((congrArg f same).trans (h y hy)))

theorem half_gap (same : view x = view y) (Δ : History → ℝ) (f : Data → ℝ) :
    |Δ x - Δ y| / 2 ≤ max |f (view x) - Δ x| |f (view y) - Δ y| := by
  rw [same, div_le_iff₀ (by norm_num : (0:ℝ) < 2)]
  have a := le_max_left |f (view y) - Δ x| |f (view y) - Δ y|
  have b := le_max_right |f (view y) - Δ x| |f (view y) - Δ y|
  exact abs_le.mpr ⟨by linarith [le_abs_self (f (view y) - Δ x), neg_le_abs (f (view y) - Δ y)],
    by linarith [neg_le_abs (f (view y) - Δ x), le_abs_self (f (view y) - Δ y)]⟩

/-- Für genau zwei mögliche Werte wird die Schranke am Mittelpunkt erreicht. -/
theorem midpoint (p q : ℝ) :
    max |(p+q)/2 - p| |(p+q)/2 - q| = |p-q|/2 := by
  rw [show (p+q)/2 - p = -((p-q)/2) by ring,
      show (p+q)/2 - q = (p-q)/2 by ring, abs_neg, max_self, abs_div,
      abs_of_pos (by norm_num : (0:ℝ) < 2)]

end
end
end X6Prognose.Transfer
