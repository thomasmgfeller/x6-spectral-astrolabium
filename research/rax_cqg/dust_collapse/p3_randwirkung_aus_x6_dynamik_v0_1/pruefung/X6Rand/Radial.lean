-- SPDX-License-Identifier: Apache-2.0
import X6Rand.Anschluss
import Mathlib.Analysis.Calculus.Deriv.Comp
import X6Rand.Ausgang

/-!
In einer Gaußschen Normalkarte an einer zeitartigen Kugelfläche.
Die Krümmungszerlegung ist eine geometrische Voraussetzung. Hier werden
die zugehörige Produktregel, der Dirichlet-Koeffizient, die Ableitung der
radialen Lagrangedichte und der Vergleich mit der Randform geprüft.
Die Kreisfläche ist in area zusammengefasst, der gemeinsame Faktor 4π/κ
wird in radial ausgelassen.
-/
namespace X6Rand.Radial
open X6Rand.Anschluss
noncomputable section

/-- Die Normalableitung des Volumenelements ist vol * tr K. -/
theorem density {f k : ℝ → ℝ} {s q : ℝ}
    (hf : HasDerivAt f (f s * k s) s) (hk : HasDerivAt k q s)
    (intr norm : ℝ) :
    f s * (intr - norm - k s ^ 2 - 2*q) =
      f s * (intr + k s ^ 2 - norm) - 2*deriv (fun x => f x * k x) s := by
  rw [(hf.fun_mul hk).deriv]
  ring

/-- Einheit relativ zum Vorfaktor des GHY-Terms. Der Wert des
induzierten Volumens ist fest, die Spur ihrer Normalableitung ist frei. -/
theorem coefficient {vol : ℝ} (hv : 0 < vol) (c : ℝ) :
    (∀ v : ℝ, -vol*v + c*vol*v = 0) ↔ c = 1 := by
  constructor
  · intro h
    have eq : (c-1)*vol = 0 := by linarith only [h 1]
    exact sub_eq_zero.mp ((mul_eq_zero.mp eq).resolve_right hv.ne')
  · intro h v
    rw [h]
    ring

def radial (N R X Y : ℝ) := 2*R*X*Y + N*Y^2

theorem radial_reduction (N R a b : ℝ) :
    N*R^2*((a+2*b)^2 - (a^2+2*b^2))/2 = radial N R (N*a) (R*b) := by
  unfold radial
  ring

/-- Momentenpaarung aus der Ableitung nach den beiden Normalableitungen.
Die Variationen der Randwerte selbst sind N*u und R*v. -/
theorem momentum (N R : ℝ) (k : K) (u v : ℝ) :
    HasDerivAt (fun s : ℝ =>
      radial N R (N*k.A+s*(N*u)) (R*k.B+s*(R*v)))
      (N*R^2 * gravity k u v) 0 := by
  have d₁ := ((hasDerivAt_id' (0:ℝ)).mul_const (N*u)).const_add (N*k.A)
  have d₂ := ((hasDerivAt_id' (0:ℝ)).mul_const (R*v)).const_add (R*k.B)
  unfold radial
  convert ((d₁.const_mul (2*R)).mul d₂).add ((d₂.fun_pow 2).const_mul N) using 1
  unfold gravity tr
  ring

/-- Verlustfreie Materieschicht mit Ruheenergie U(area).
Der Flächenweg hat Tangente 2*area*v, p = −U'. -/
theorem surface {U area lapse : ℝ → ℝ} {s σ p u v : ℝ}
    (he : U (area s) = area s * σ)
    (hp : HasDerivAt U (-p) (area s)) (ha : HasDerivAt area (2 * area s * v) s)
    (hn : HasDerivAt lapse (lapse s * u) s) :
    HasDerivAt (fun r => -(lapse r * U (area r)))
      (lapse s * area s * matter σ p u v) s := by
  convert (hn.mul (hp.comp s ha)).neg using 1
  simp only [Function.comp_apply,he,matter]
  ring

/-- Eine Zusatzwirkung, die entlang des Gewichtstausches keine Arbeit
leistet, kann die notwendige Randvariation nicht aufheben. -/
theorem missing_channel {n : ℕ} {c : ℕ → ℕ → ℝ} {t : ℕ → ℝ}
    (hn : n = 25 ∨ n = 26) (hc : Ausgang.OnColumns n c) (p : Ausgang.Window t)
    {V : Finset ℕ} {d : ℕ → ℕ → ℝ}
    (hf : Fortsetzung.Future (Finset.range n) V c d)
    {L M : ℝ → ℝ} {s : ℝ}
    (hl : HasDerivAt L (-Variation.F V d t 8 / 2 + Variation.F V d t 9 / 2) s)
    (hm : HasDerivAt M 0 s) :
    197/2 < deriv (fun r => L r + M r) s := by
  rw [(hl.fun_add hm).deriv,add_zero]
  exact (Ausgang.transfer hn hc p hf).2.2.2

end
end X6Rand.Radial
