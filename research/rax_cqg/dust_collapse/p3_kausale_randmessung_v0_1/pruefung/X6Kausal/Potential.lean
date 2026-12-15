-- SPDX-License-Identifier: Apache-2.0
import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
# Tauschableitung und zeitliche Rückwirkung

Bei festen übrigen Feldern parametrisiert a den Tausch (+a, −a) und y
den Zeitabstand t₉−t₇. Der Beitrag B zur Wirkung soll die Tauschsteigung
R(y) kompensieren. J bezeichnet ausschliesslich den Zusatz zur Zeitableitung.
Für den Rechtecktest genügen die vier Kanten, ohne zweite Ableitungen.
-/

namespace X6Kausal.Potential
noncomputable section
open Set
open scoped Topology

/-- Kompensation auf einem ganzen Tauschintervall bei fester Zeit. -/
def Cancels (B : ℝ → ℝ → ℝ) (R : ℝ → ℝ) (a₀ a₁ y : ℝ) : Prop :=
  ContinuousOn (fun a => B a y) (Icc a₀ a₁) ∧
  ∀ a ∈ Ioo a₀ a₁, HasDerivAt (fun z => B z y) (-R y) a

/-- Zeitliche Reaktion auf einem ganzen Zeitintervall bei festem Tausch. -/
def Clock (B J : ℝ → ℝ → ℝ) (a y₀ y₁ : ℝ) : Prop :=
  ContinuousOn (B a) (Icc y₀ y₁) ∧
  ∀ y ∈ Ioo y₀ y₁, HasDerivAt (B a) (J a y) y

variable {B J : ℝ → ℝ → ℝ} {R : ℝ → ℝ} {a₀ a₁ y₀ y₁ y : ℝ}

/-- Der Wertunterschied auf einer Kante ist durch die Tauschsteigung festgelegt. -/
theorem edge (ha : a₀ < a₁) (h : Cancels B R a₀ a₁ y) :
    B a₁ y - B a₀ y = (a₀ - a₁) * R y := by
  obtain ⟨_, _, e⟩ := exists_hasDerivAt_eq_slope (fun a => B a y)
    (fun _ => -R y) ha h.1 h.2
  have z : -R y * (a₁ - a₀) = B a₁ y - B a₀ y :=
    (eq_div_iff (sub_ne_zero.mpr ha.ne')).mp e
  rw [← z]
  ring

/-- Der gemischte Vierpunktunterschied hebt jeden rein zeitabhängigen Zusatz auf. -/
theorem rectangle (ha : a₀ < a₁) (h₀ : Cancels B R a₀ a₁ y₀)
    (h₁ : Cancels B R a₀ a₁ y₁) :
    (B a₁ y₁ - B a₀ y₁) - (B a₁ y₀ - B a₀ y₀) =
      (a₁ - a₀) * (R y₀ - R y₁) := by
  rw [edge ha h₁, edge ha h₀]
  ring

/-- Anwendung des Mittelwertsatzes auf die Differenz liefert eine gemeinsame Zeit. -/
theorem reaction (ha : a₀ < a₁) (hy : y₀ < y₁)
    (h₀ : Cancels B R a₀ a₁ y₀) (h₁ : Cancels B R a₀ a₁ y₁)
    (k₀ : Clock B J a₀ y₀ y₁) (k₁ : Clock B J a₁ y₀ y₁) :
    ∃ c ∈ Ioo y₀ y₁, J a₁ c - J a₀ c = (a₁ - a₀) * (R y₀ - R y₁) / (y₁ - y₀) := by
  obtain ⟨c, hc, e⟩ := exists_hasDerivAt_eq_slope (fun z => B a₁ z - B a₀ z)
    (fun z => J a₁ z - J a₀ z) hy (k₁.1.sub k₀.1)
    (fun z hz => (k₁.2 z hz).fun_sub (k₀.2 z hz))
  exact ⟨c, hc, e.trans (congrArg (fun z => z / (y₁ - y₀)) (rectangle ha h₀ h₁))⟩

theorem half_gap (p q : ℝ) : |p - q| / 2 ≤ max |p| |q| := by
  have u := le_max_left |p| |q|
  have v := le_max_right |p| |q|
  rw [div_le_iff₀ (by norm_num : (0 : ℝ) < 2)]
  exact abs_le.mpr ⟨by linarith [neg_le_abs p, le_abs_self q],
    by linarith [neg_le_abs q, le_abs_self p]⟩

/-- Mindestens ein Tauschrand erreicht die halbe Reaktionsdifferenz. -/
theorem minimum_reaction (ha : a₀ < a₁) (hy : y₀ < y₁)
    (h₀ : Cancels B R a₀ a₁ y₀) (h₁ : Cancels B R a₀ a₁ y₁)
    (k₀ : Clock B J a₀ y₀ y₁) (k₁ : Clock B J a₁ y₀ y₁) :
    ∃ c ∈ Ioo y₀ y₁, |(a₁ - a₀) * (R y₀ - R y₁) / (y₁ - y₀)| / 2 ≤
      max |J a₁ c| |J a₀ c| := by
  obtain ⟨c, hc, e⟩ := reaction ha hy h₀ h₁ k₀ k₁
  exact ⟨c, hc, e ▸ half_gap (J a₁ c) (J a₀ c)⟩

/-- Auch eine an beiden Rändern identische Zusatzreaktion ist ausgeschlossen. -/
theorem no_silence (ha : a₀ < a₁) (hy : y₀ < y₁)
    (h₀ : Cancels B R a₀ a₁ y₀) (h₁ : Cancels B R a₀ a₁ y₁)
    (k₀ : Clock B J a₀ y₀ y₁) (k₁ : Clock B J a₁ y₀ y₁)
    (hne : R y₀ ≠ R y₁) :
    ¬ ∀ c ∈ Ioo y₀ y₁, J a₁ c = J a₀ c := by
  intro same
  obtain ⟨c, hc, e⟩ := reaction ha hy h₀ h₁ k₀ k₁
  rw [same c hc, sub_self] at e
  exact div_ne_zero (mul_ne_zero (sub_ne_zero.mpr ha.ne') (sub_ne_zero.mpr hne))
    (sub_ne_zero.mpr hy.ne') e.symm

/-- Bei Kompensation in einer Zeitumgebung folgt die Differenz sogar punktweise. -/
theorem local_reaction {r p q : ℝ} (ha : a₀ < a₁)
    (h : ∀ᶠ z in 𝓝 y, Cancels B R a₀ a₁ z)
    (hr : HasDerivAt R r y) (hp : HasDerivAt (B a₁) p y)
    (hq : HasDerivAt (B a₀) q y) :
    p - q = (a₀ - a₁) * r := by
  have e : (fun z => B a₁ z - B a₀ z) =ᶠ[𝓝 y] fun z => (a₀ - a₁) * R z :=
    h.mono fun _ hz => edge ha hz
  exact (hp.fun_sub hq).unique ((hr.const_mul (a₀ - a₁)).congr_of_eventuallyEq e)

/-- Ein frei gewählter Tauschwert m kann zeitlich unbelastet bleiben. -/
def centred (R : ℝ → ℝ) (m a y : ℝ) : ℝ := (m - a) * R y

theorem centred_cancels (R : ℝ → ℝ) (m a₀ a₁ y : ℝ) :
    Cancels (centred R m) R a₀ a₁ y := by
  refine ⟨(continuous_const.sub continuous_id).continuousOn.mul continuousOn_const, ?_⟩
  intro a _
  simpa [centred] using
    (((hasDerivAt_const a m).fun_sub (hasDerivAt_id' a)).mul_const (R y))

theorem centred_reaction {r : ℝ} (m a : ℝ) (hr : HasDerivAt R r y) :
    HasDerivAt (centred R m a) ((m - a) * r) y :=
  hr.const_mul (m - a)

/-- Die Mitte verteilt die unvermeidliche Differenz gleich auf beide Ränder. -/
theorem centred_sharp (a₀ a₁ r : ℝ) :
    let m := (a₀ + a₁) / 2
    max |(m - a₁) * r| |(m - a₀) * r| = |(a₀ - a₁) * r| / 2 := by
  dsimp only
  rw [show ((a₀ + a₁) / 2 - a₁) * r = ((a₀ - a₁) * r) / 2 by ring,
    show ((a₀ + a₁) / 2 - a₀) * r = -(((a₀ - a₁) * r) / 2) by ring,
    abs_neg, max_self, abs_div, abs_of_pos (by norm_num : (0 : ℝ) < 2)]

end
end X6Kausal.Potential
