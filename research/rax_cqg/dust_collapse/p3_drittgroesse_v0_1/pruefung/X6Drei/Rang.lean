-- SPDX-License-Identifier: Apache-2.0
import Mathlib.Analysis.Calculus.Deriv.Add
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Analysis.Calculus.Deriv.Pow
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
# Erstes und zweites Zeitmoment bei variabler Vorgeschichte

Die Abstände a, b zweier Vorgänger von 8 gehen mit demselben Koeffizienten
−8 ein. Die übrigen Beiträge G, H, F bleiben bei der Drehung fest. Die
Aussagen betreffen lokale Daten. Sie setzen keine Stationarität der
veränderten Vorgeschichte voraus.
-/
namespace X6Drei.Rang
noncomputable section

def rotA (a b u : ℝ) := ((1-u^2)*a - 2*u*b)/(1+u^2)
def rotB (a b u : ℝ) := (2*u*a + (1-u^2)*b)/(1+u^2)

theorem denominator (u : ℝ) : 1+u^2 ≠ 0 := by
  linarith only [sq_nonneg u]

theorem squares (a b u : ℝ) :
    (rotA a b u)^2 + (rotB a b u)^2 = a^2+b^2 := by
  rw [rotA,rotB,div_pow,div_pow,← add_div,div_eq_iff (pow_ne_zero 2 (denominator u))]
  ring

theorem sum_change (a b u : ℝ) :
    rotA a b u + rotB a b u - (a+b) = 2*u*(a-b-u*(a+b))/(1+u^2) := by
  rw [rotA,rotB,← add_div,div_sub' (denominator u)]
  ring

def g8 (s G a b : ℝ) := G + s/2*(-8)*(a^2+b^2)
def h8 (s H a b : ℝ) := H + s*(-8)*(a+b)
def adjust (y h h' : ℝ) := y*h/h'

theorem same_g (s G a b u : ℝ) :
    g8 s G (rotA a b u) (rotB a b u) = g8 s G a b := by
  rw [g8,g8,squares]

theorem different_h {s a b u : ℝ} (H : ℝ) (hs : s ≠ 0) (hu : u ≠ 0)
    (hd : a-b ≠ u*(a+b)) : h8 s H (rotA a b u) (rotB a b u) ≠ h8 s H a b := by
  apply sub_ne_zero.mp
  rw [h8,h8,add_sub_add_left_eq_sub,← mul_sub,sum_change]
  exact mul_ne_zero (mul_ne_zero hs (by norm_num))
    (div_ne_zero (mul_ne_zero (mul_ne_zero (by norm_num) hu) (sub_ne_zero.mpr hd))
      (denominator u))

theorem compensation (y h : ℝ) {h' : ℝ} (hn : h' ≠ 0) :
    adjust y h h' * h' = y*h := div_mul_cancel₀ _ hn

theorem different_y {y h h' : ℝ} (hy : y ≠ 0) (hn : h' ≠ 0) (hd : h' ≠ h) :
    adjust y h h' ≠ y := by
  intro e
  have eq := compensation y h hn
  rw [e] at eq
  exact hd (mul_left_cancel₀ hy eq)

/-- F enthält die festen Beiträge der Stellen 9 und 10 zur Kraft an 8. -/
def observed (p G F h y : ℝ) := (p,G,F+y*h)

theorem collision {s a b u y : ℝ} (p G F H : ℝ) (hs : s ≠ 0) (hy : y ≠ 0)
    (hu : u ≠ 0) (hd : a-b ≠ u*(a+b))
    (hn : h8 s H (rotA a b u) (rotB a b u) ≠ 0) :
    let a' := rotA a b u
    let b' := rotB a b u
    let h := h8 s H a b
    let h' := h8 s H a' b'
    let y' := adjust y h h'
    observed p (g8 s G a' b') F h' y' = observed p (g8 s G a b) F h y ∧
      h' ≠ h ∧ y' ≠ y ∧ y'-p ≠ y-p := by
  dsimp only
  have dh := different_h H hs hu hd
  have dy := different_y hy hn dh
  refine ⟨?_,dh,dy,fun e => dy (sub_left_inj.mp e)⟩
  rw [observed,observed,same_g,compensation _ _ hn]

/-- Verschiebt man die Vorgängeruhr um z, sinkt ihr Abstand von r auf r−z. -/
theorem column (s c r : ℝ) :
    HasDerivAt (fun z => s/2*c*(r-z)^2) (-s*c*r) 0 ∧
    HasDerivAt (fun z => s*c*(r-z)) (-s*c) 0 := by
  have d := (hasDerivAt_id' (0:ℝ)).const_sub r
  constructor
  · convert (d.fun_pow 2).const_mul (s/2*c) using 1
    norm_num
    ring
  · convert d.const_mul (s*c) using 1
    ring

def det (x y z w : ℝ) := x*w-y*z

theorem determinant (s cr cl r l : ℝ) :
    det (-s*cr*r) (-s*cl*l) (-s*cr) (-s*cl) = s^2*cr*cl*(r-l) := by
  unfold det
  ring

theorem full_rank {s cr cl r l : ℝ} (hs : s ≠ 0) (hr : cr ≠ 0) (hl : cl ≠ 0)
    (hd : r ≠ l) : det (-s*cr*r) (-s*cl*l) (-s*cr) (-s*cl) ≠ 0 := by
  rw [determinant]
  exact mul_ne_zero (mul_ne_zero (mul_ne_zero (pow_ne_zero 2 hs) hr) hl) (sub_ne_zero.mpr hd)

/-- Eine gemeinsame lineare Vorhersage für beliebig viele Zeilen, etwa vier,
muss den Test jedes Vektors b im linken Kern bestehen. -/
theorem dual_bound {ι : Type*} (V : Finset ι) (b f g h d : ι → ℝ) (x y z E : ℝ)
    (hf : ∑ i ∈ V, b i*f i = 0) (hg : ∑ i ∈ V, b i*g i = 0)
    (hh : ∑ i ∈ V, b i*h i = 0)
    (he : ∀ i ∈ V, |d i - (x*f i+y*g i+z*h i)| ≤ E) :
    |∑ i ∈ V, b i*d i| ≤ E*∑ i ∈ V, |b i| := by
  let e (i : ι) := d i - (x*f i+y*g i+z*h i)
  have eq : ∑ i ∈ V, b i*e i = ∑ i ∈ V, b i*d i := by
    have point (i : ι) : b i*e i = b i*d i - (x*(b i*f i)+y*(b i*g i)+z*(b i*h i)) := by
      unfold e
      ring
    simp only [point,Finset.sum_sub_distrib,Finset.sum_add_distrib,← Finset.mul_sum,hf,hg,hh,
      mul_zero,add_zero,sub_zero]
  rw [← eq,Finset.mul_sum]
  apply le_trans (Finset.abs_sum_le_sum_abs _ _)
  apply Finset.sum_le_sum
  intro i hi
  rw [abs_mul,mul_comm]
  exact mul_le_mul_of_nonneg_right (he i hi) (abs_nonneg _)

end
end X6Drei.Rang
