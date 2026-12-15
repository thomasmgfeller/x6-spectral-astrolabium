-- SPDX-License-Identifier: Apache-2.0
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-!
# Bedingte Anschlussgleichung am zeitartigen kugelsymmetrischen Rand

Vorausgesetzt ist die lokale Randvariation der Einstein-Hilbert-Wirkung
mit Gibbons-Hawking-York-Term nach Erfüllung der Volumengleichungen.
Die Form dieser Variation, die induzierte Metrik und κ = 8πG > 0 sind
physikalische Eingaben. Dieses Modul prüft die anschliessende Algebra.
Es konstruiert weder eine Raumzeit noch die Randvariation aus X6.

Beide Krümmungen verwenden dieselbe Normale von innen nach aussen.
Die Sprünge sind Aussenwert minus Innenwert. In einem gemeinsamen Rahmen
hat die induzierte Metrik die Signatur (−,+,+), die gemischte zweite
Fundamentalform die Einträge (A,B,B), der gemischte Oberflächenstress
die Einträge (−σ,p,p). u und v stehen für δ ln N und δ ln R.
-/
namespace X6Rand.Anschluss

structure K where
  A : ℝ
  B : ℝ

def tr (k : K) := k.A + 2*k.B
def reverseNormal (k : K) : K := ⟨-k.A, -k.B⟩
def dA (i o : K) := o.A - i.A
def dB (i o : K) := o.B - i.B
def dTr (i o : K) := tr o - tr i

/-- Eine Seite mit ihrer eigenen äusseren Normalen, ohne Flächenfaktor und 1/κ.
Das Minuszeichen stammt vom Wechsel der Variation δhᵃᵇ auf δhₐᵦ. -/
def gravity (k : K) (u v : ℝ) :=
  -((k.A - tr k)*u + 2*(k.B - tr k)*v)

def matter (σ p u v : ℝ) := -σ*u + 2*p*v

/-- α ist die positive Randdichte. Die äussere Normale des Aussengebietes
zeigt am gemeinsamen Rand nach innen. -/
noncomputable def variation (α κ : ℝ) (i o : K) (σ p u v : ℝ) :=
  α/κ * (gravity i u v + gravity (reverseNormal o) u v + κ*matter σ p u v)

/-- Die zwei unabhängigen Komponenten von [Kᵃ_b] − δᵃ_b [K] = −κ Sᵃ_b. -/
def Israel (κ : ℝ) (i o : K) (σ p : ℝ) : Prop :=
  dA i o - dTr i o = -κ*(-σ) ∧ dB i o - dTr i o = -κ*p

theorem coefficients (α κ : ℝ) (i o : K) (σ p u v : ℝ) :
    variation α κ i o σ p u v =
      α/κ * ((-2*dB i o - κ*σ)*u + 2*(-dA i o - dB i o + κ*p)*v) := by
  unfold variation gravity reverseNormal tr dA dB matter
  dsimp only
  ring

theorem jumps (κ : ℝ) (i o : K) (σ p : ℝ) :
    Israel κ i o σ p ↔ dB i o = -κ*σ/2 ∧ dA i o + dB i o = κ*p := by
  unfold Israel dA dB dTr tr
  constructor <;> rintro ⟨h₁,h₂⟩ <;> constructor <;> linarith only [h₁,h₂]

/-- Stationarität für beide unabhängigen Variationen am Randpunkt. -/
theorem stationary_iff {α κ : ℝ} (hα : 0 < α) (hκ : 0 < κ)
    (i o : K) (σ p : ℝ) :
    (∀ u v : ℝ, variation α κ i o σ p u v = 0) ↔ Israel κ i o σ p := by
  rw [jumps]
  have nz := (div_pos hα hκ).ne'
  constructor
  · intro h
    have h₁ := h 1 0
    have h₂ := h 0 1
    rw [coefficients, mul_eq_zero] at h₁ h₂
    have e₁ := h₁.resolve_left nz
    have e₂ := h₂.resolve_left nz
    constructor <;> linarith only [e₁,e₂]
  · rintro ⟨h₁,h₂⟩ u v
    have a : -2*dB i o - κ*σ = 0 := by linarith only [h₁]
    have b : -dA i o - dB i o + κ*p = 0 := by linarith only [h₂]
    rw [coefficients,a,b]
    ring

theorem no_shell_iff {κ σ p : ℝ} {i o : K} (hκ : 0 < κ) (h : Israel κ i o σ p) :
    (σ = 0 ∧ p = 0) ↔ (o.A = i.A ∧ o.B = i.B) := by
  obtain ⟨h₁,h₂⟩ := (jumps κ i o σ p).mp h
  unfold dB at h₁
  unfold dA dB at h₂
  constructor
  · rintro ⟨rfl,rfl⟩
    constructor <;> linarith only [h₁,h₂]
  · rintro ⟨ha,hb⟩
    have e₁ : κ*σ = 0 := by linarith only [h₁,hb]
    have e₂ : κ*p = 0 := by linarith only [h₂,ha,hb]
    exact ⟨(mul_eq_zero.mp e₁).resolve_left hκ.ne', (mul_eq_zero.mp e₂).resolve_left hκ.ne'⟩

/-- Der Kugelradius und seine Eigenzeitableitung sind auf beiden Seiten gleich.
B = n(R)/R nach der vorausgesetzten geometrischen Identifikation. -/
def normalR (R : ℝ) (k : K) := R*k.B
noncomputable def mass (R Rdot : ℝ) (k : K) :=
  R/2 * (1 + Rdot^2 - (normalR R k)^2)

theorem mass_jump {κ σ p : ℝ} {i o : K} (h : Israel κ i o σ p) (R Rdot : ℝ) :
    mass R Rdot o - mass R Rdot i = κ*σ*R^2*(normalR R o + normalR R i)/4 := by
  have hb := ((jumps κ i o σ p).mp h).1
  have e : κ*σ = -2*(o.B-i.B) := by unfold dB at hb; linarith only [hb]
  rw [e]
  unfold mass normalR
  ring

/-- Mit μ = 4πGσR² folgt der quadratische Bindungsterm für die Massendifferenz. -/
theorem mass_binding {κ σ p R μ : ℝ} {i o : K} (h : Israel κ i o σ p)
    (hR : 0 < R) (hμ : μ = κ*σ*R^2/2) (Rdot : ℝ) :
    mass R Rdot o - mass R Rdot i = μ * normalR R i - μ^2/(2*R) := by
  have hb := ((jumps κ i o σ p).mp h).1
  have e : o.B = i.B - κ*σ/2 := by unfold dB at hb; linarith only [hb]
  rw [mass_jump h, hμ]
  unfold normalR
  rw [e]
  field_simp
  ring

/-- Bei übereinstimmender Masse und nicht verschwindender Summe der beiden
Normalableitungen folgt σ = 0. Hier wird keine Aussage über p vorausgesetzt. -/
theorem mass_match_iff {κ σ p R : ℝ} {i o : K} (hκ : 0 < κ)
    (hR : 0 < R) (h : Israel κ i o σ p) (hs : normalR R o + normalR R i ≠ 0)
    (Rdot : ℝ) :
    mass R Rdot o = mass R Rdot i ↔ σ = 0 := by
  rw [← sub_eq_zero, mass_jump h]
  have nz : κ*R^2/4 * (normalR R o + normalR R i) ≠ 0 :=
    mul_ne_zero (by positivity) hs
  rw [show κ*σ*R^2*(normalR R o + normalR R i)/4 =
      κ*R^2/4*(normalR R o + normalR R i)*σ by ring]
  exact mul_eq_zero.trans (or_iff_right nz)

/-- Ein verschwindender Sprung der Spur schliesst eine Schicht nicht aus.
Die Daten sind algebraische Werte an einem Punkt. -/
theorem trace_counterexample :
    let i : K := ⟨0,1⟩
    let o : K := ⟨1,1/2⟩
    dTr i o = 0 ∧ Israel 1 i o 1 (1/2) ∧ mass 1 0 o - mass 1 0 i = 3/8 := by
  norm_num [dTr, tr, Israel, dA, dB, mass, normalR]

/-- Umgekehrt kann die Massendifferenz verschwinden, aber ein Druck bleiben.
Es wird keine Energiebedingung für die algebraische Probe angenommen. -/
theorem pressure_counterexample :
    let i : K := ⟨0,1⟩
    let o : K := ⟨1,1⟩
    Israel 1 i o 0 1 ∧ mass 1 0 o = mass 1 0 i ∧ o.A ≠ i.A := by
  norm_num [dTr, tr, Israel, dA, dB, mass, normalR]

end X6Rand.Anschluss
