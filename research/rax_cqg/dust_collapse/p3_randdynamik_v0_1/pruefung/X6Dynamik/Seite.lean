-- SPDX-License-Identifier: Apache-2.0
import X6Dynamik.Glied
import X6Dynamik.Impuls
import X6Rand.Variation

/-!
# Zweiter Ausgang und Lesung eines isolierten Links

Die Seitenuhr wird durch die Höhe acht geteilt. Der Wert bei 0 und das
Gewicht am Ausgang bleiben bei der Variation der beiden Unbekannten fest.
-/
namespace X6Dynamik.Seite
noncomputable section
open X6Dynamik.Glied

theorem same_step (k m p q e r : ℝ) :
    Impuls.step k m p q e r = cell k m q p e r := rfl

def energy (k m c t₀ t q : ℝ) := cell k m q c ((t-t₀)/8-1) 0

def work (k m c e q J dt dq : ℝ) :=
  (J + k*(q-e)/8)*dt + k*(m*(q-c)-(q-e)-q)*dq

theorem variation {t q I : ℝ → ℝ} {v dt dq J : ℝ} (k m c t₀ : ℝ)
    (h : HasDerivAt I (J*dt) v) (ht : HasDerivAt t dt v) (hq : HasDerivAt q dq v) :
    HasDerivAt (fun x => I x + energy k m c t₀ (t x) (q x))
      (work k m c ((t v - t₀)/8-1) (q v) J dt dq) v := by
  have hu := Glied.variation k m hq (hasDerivAt_const v c)
    (((ht.sub_const t₀).div_const 8).sub_const 1) (hasDerivAt_const v (0 : ℝ))
  convert h.fun_add hu using 1
  unfold work
  ring

theorem simultaneous (k m c e q J : ℝ) :
    (∀ dt dq : ℝ, work k m c e q J dt dq = 0) ↔
    J + k*(q-e)/8 = 0 ∧ k*(m*(q-c)-(q-e)-q) = 0 := by
  constructor
  · intro h
    exact ⟨by simpa [work] using h 1 0, by simpa [work] using h 0 1⟩
  · rintro ⟨a,b⟩ dt dq
    simp [work,a,b]

theorem eliminate {k c e q J : ℝ} (hk : 0 < k) :
    (∀ dt dq, work k 4 c e q J dt dq = 0) ↔
    q = e-8*J/k ∧ k*(3*e-4*c) = 16*J := by
  have hh : q = e-8*J/k ↔ 8*J = (e-q)*k := by
    rw [← div_eq_iff hk.ne']
    constructor <;> intro u <;> linarith only [u]
  rw [simultaneous, hh]
  constructor
  · rintro ⟨h,h'⟩
    constructor <;> linarith only [h,h']
  · rintro ⟨h,h'⟩
    constructor <;> linarith only [h,h']

/-- J = w·(D−8B(e+1)) bei festgehaltenen früheren Zeiten. -/
theorem time {k c e q w D B : ℝ} (hk : 0 < k) (hden : 0 < 3*k + 128*w*B)
    (h : ∀ dt dq, work k 4 c e q (w*(D-8*B*(e+1))) dt dq = 0) :
    e = (4*k*c + 16*w*(D-8*B))/(3*k + 128*w*B) := by
  apply (eq_div_iff hden.ne').mpr
  linarith only [((eliminate hk).mp h).2]

/-- Gemischte Zeitdifferenz bei festgehaltenem Feld und festem Gewicht. -/
def link (w k m q p r t u : ℝ) :=
  -w*(u-t)^2/2 + cell k m q p (u-t-1) r

theorem pulse (w k m q p r t u h : ℝ) :
    link w k m q p r (t+h) (u+h) - link w k m q p r (t+h) (u-h) -
    link w k m q p r (t-h) (u+h) + link w k m q p r (t-h) (u-h) =
      4*h^2*(w+k) := by
  unfold link cell
  ring

end
end X6Dynamik.Seite
