-- SPDX-License-Identifier: Apache-2.0
import Mathlib.Analysis.Calculus.Deriv.Add
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Analysis.Calculus.Deriv.Pow
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
# Lokale Pulsantwort einer eingehenden Schichtspalte

Während der Messung bleiben alle Vorgängerzeiten τ, Schichtkoeffizienten c
und der Massstab s fest. Die Vorzeichen folgen aus I = −(w/s) g(t) plus
getrennten Beiträgen der Zeit und des Gewichts. Eine neue Bewegungsgleichung
für h ist für diese lokale Antwort nicht erforderlich.
-/

namespace X6Drei.Puls
noncomputable section
variable {ι : Type*} (V : Finset ι) (c τ : ι → ℝ) (s : ℝ)

def g (t : ℝ) : ℝ := s/2*(19 + ∑ i ∈ V, c i*(t-τ i)^2)
def h (t : ℝ) : ℝ := s*(∑ i ∈ V, c i*(t-τ i))
def slope : ℝ := s*(∑ i ∈ V, c i)

def moment : ℝ := ∑ i ∈ V, c i*τ i
def squareMoment : ℝ := ∑ i ∈ V, c i*(τ i)^2

theorem h_affine (t : ℝ) :
    h V c τ s t = slope V c s*t - s*moment V c τ := by
  simp only [h,slope,moment,mul_sub,Finset.sum_sub_distrib,← Finset.sum_mul]
  ring

theorem g_quadratic (t : ℝ) :
    g V c τ s t = s/2*(19 + (∑ i ∈ V, c i)*t^2 -
      moment V c τ*(2*t) + squareMoment V c τ) := by
  have e (i : ι) : c i*(t-τ i)^2 =
      c i*t^2 - (c i*τ i)*(2*t) + c i*(τ i)^2 := by ring
  simp only [g,moment,squareMoment,e,Finset.sum_add_distrib,Finset.sum_sub_distrib,
    ← Finset.sum_mul]
  ring

theorem derivative_g (t : ℝ) : HasDerivAt (g V c τ s) (h V c τ s t) t := by
  have d := hasDerivAt_id' t
  have e := (((((d.fun_pow 2).const_mul (∑ i ∈ V, c i)).const_add 19).fun_sub
    ((d.const_mul 2).const_mul (moment V c τ))).add_const (squareMoment V c τ)).const_mul (s/2)
  rw [funext (g_quadratic V c τ s),h_affine]
  convert e using 1
  unfold slope
  norm_num
  ring

theorem derivative_h (t : ℝ) : HasDerivAt (h V c τ s) (slope V c s) t := by
  rw [funext (h_affine V c τ s)]
  simpa only [mul_one] using
    (((hasDerivAt_id' t).const_mul (slope V c s)).sub_const (s*moment V c τ))

theorem transport_h (t a : ℝ) :
    h V c τ s (t+a) = h V c τ s t + slope V c s*a := by
  rw [h_affine,h_affine]
  ring

theorem transport_g (t a : ℝ) :
    g V c τ s (t+a) = g V c τ s t + a*h V c τ s t + slope V c s*a^2/2 := by
  rw [g_quadratic,g_quadratic,h_affine]
  unfold slope
  ring

/-- Die symmetrische Differenz ist exakt für jede Amplitude. -/
theorem central (t a : ℝ) :
    g V c τ s (t+a) - g V c τ s (t-a) = 2*a*h V c τ s t := by
  rw [sub_eq_add_neg t a,transport_g,transport_g]
  ring

theorem pulse (t : ℝ) {a : ℝ} (ha : a ≠ 0) :
    (g V c τ s (t+a) - g V c τ s (t-a))/(2*a) = h V c τ s t := by
  rw [central,mul_div_cancel_left₀ _ (mul_ne_zero (by norm_num) ha)]

theorem second (t a : ℝ) :
    g V c τ s (t+a) - 2*g V c τ s t + g V c τ s (t-a) = slope V c s*a^2 := by
  rw [sub_eq_add_neg t a,transport_g,transport_g]
  ring

/-- Feste Vorgeschichte und fester Massstab bestimmen die rechte Seite. -/
theorem discriminant (t : ℝ) :
    (h V c τ s t)^2 - 2*slope V c s*g V c τ s t =
      s^2*((moment V c τ)^2 - (∑ i ∈ V, c i)*(19+squareMoment V c τ)) := by
  rw [h_affine,g_quadratic]
  unfold slope
  ring

theorem same_g {x y : ℝ} (he : g V c τ s x = g V c τ s y) :
    h V c τ s x = h V c τ s y ∨ h V c τ s x = -h V c τ s y := by
  have e := discriminant V c τ s x
  rw [he] at e
  exact sq_eq_sq_iff_eq_or_eq_neg.mp (by linarith only [e,discriminant V c τ s y])

/-- Die andere Seite des Scheitelpunkts lässt g gleich und kehrt h um. -/
theorem reflected (t : ℝ) (hk : slope V c s ≠ 0) :
    ∃ u : ℝ, g V c τ s u = g V c τ s t ∧ h V c τ s u = -h V c τ s t := by
  let a := (-2*h V c τ s t)/slope V c s
  have e : slope V c s*a = -2*h V c τ s t := mul_div_cancel₀ _ hk
  refine ⟨t+a,?_,?_⟩
  · rw [transport_g]
    linarith only [congrArg (fun z => z*a) e]
  · rw [transport_h,e]
    ring

def action (U W : ℝ → ℝ) (t w : ℝ) : ℝ :=
  -(w/s)*g V c τ s t + U t + W w

/-- Der Leser erhält nur vier Werte und die beiden Ausschläge. -/
def read (a b pp mp pm mm : ℝ) : ℝ := -(pp-mp-pm+mm)/(4*a*b)

variable {s : ℝ}

theorem four (U W : ℝ → ℝ) (t w a b : ℝ) (hs : s ≠ 0) :
    action V c τ s U W (t+a) (w+s*b) - action V c τ s U W (t-a) (w+s*b) -
    action V c τ s U W (t+a) (w-s*b) + action V c τ s U W (t-a) (w-s*b) =
      -(4*a*b)*h V c τ s t := by
  unfold action
  rw [add_div,sub_div,mul_div_cancel_left₀ _ hs]
  linarith only [congrArg (fun z => z*b) (central V c τ s t a)]

theorem measured (U W : ℝ → ℝ) (t w : ℝ) {a b : ℝ} (hs : s ≠ 0)
    (ha : a ≠ 0) (hb : b ≠ 0) :
    read a b (action V c τ s U W (t+a) (w+s*b)) (action V c τ s U W (t-a) (w+s*b))
      (action V c τ s U W (t+a) (w-s*b)) (action V c τ s U W (t-a) (w-s*b)) =
      h V c τ s t := by
  rw [read,four V c τ U W t w a b hs,div_eq_iff
    (mul_ne_zero (mul_ne_zero (by norm_num) ha) hb)]
  ring

/-- Unabhängige Betragsgrenze ε pro Wirkungswert. -/
theorem noise (a b pp mp pm mm : ℝ) {ε p q r u : ℝ} (ha : a ≠ 0) (hb : b ≠ 0)
    (hp : |p| ≤ ε) (hq : |q| ≤ ε) (hr : |r| ≤ ε) (hu : |u| ≤ ε) :
    |read a b (pp+p) (mp+q) (pm+r) (mm+u) - read a b pp mp pm mm| ≤ ε/|a*b| := by
  have e : read a b (pp+p) (mp+q) (pm+r) (mm+u) - read a b pp mp pm mm =
      (q+r-p-u)/(4*(a*b)) := by
    unfold read
    rw [← sub_div,mul_assoc]
    ring
  rw [e,abs_div,abs_mul (4:ℝ),abs_of_pos (by norm_num : 0 < (4:ℝ))]
  have h : 0 < |a*b| := abs_pos.mpr (mul_ne_zero ha hb)
  rw [← div_div,div_le_div_iff_of_pos_right h,div_le_iff₀ (by norm_num : 0 < (4:ℝ))]
  apply abs_le.mpr
  rw [abs_le] at hp hq hr hu
  constructor <;> linarith

end
end X6Drei.Puls
