-- SPDX-License-Identifier: Apache-2.0
import Mathlib.Analysis.Calculus.Deriv.Add
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Analysis.Calculus.Deriv.Pow
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
# Lokale Randantwort und vier gekoppelte Uhren

I und B sind reelle Vektorräume der inneren und der kontrollierten
Variationen. Die symmetrische Hesseform wird vorausgesetzt. Die lineare
Äquivalenz L modelliert nur dort einen invertierbaren Innenblock, wo dessen
Regularität separat gezeigt wurde. Die Symmetrieaussage betrifft zueinander
konjugierte Variablen derselben stationären Randaufgabe.
-/
namespace X6Rand.Reduktion

noncomputable section
section Blocks
variable {I B : Type*}
variable [AddCommGroup I] [Module ℝ I] [AddCommGroup B] [Module ℝ B]
variable (A : I →ₗ[ℝ] I →ₗ[ℝ] ℝ) (C : B →ₗ[ℝ] I →ₗ[ℝ] ℝ) (D : B →ₗ[ℝ] B →ₗ[ℝ] ℝ)

def hessian (u : I) (b : B) (v : I) (d : B) : ℝ :=
  A u v + C b v + C d u + D b d

def interior (u : I) (b : B) : Prop := ∀ v : I, A u v + C b v = 0

def boundary (u : I) (b d : B) : ℝ := C d u + D b d

theorem reduction {u : I} {b : B} (h : interior A C u b) (v : I) (d : B) :
    hessian A C D u b v d = boundary C D u b d := by
  rw [hessian,h v,zero_add,boundary]

/-- Auch bei singulärem Innenblock gilt diese Reziprozität
für jedes Paar existierender stationärer Variationen. -/
theorem reciprocity (ha : ∀ u v, A u v = A v u) (hd : ∀ b d, D b d = D d b)
    {u v : I} {b d : B} (hb : interior A C u b) (hd' : interior A C v d) :
    boundary C D u b d = boundary C D v d b := by
  rw [← reduction A C D hb v d, ← reduction A C D hd' u b]
  unfold hessian
  rw [ha u v, hd b d]
  ring

variable (L : I ≃ₗ[ℝ] (I →ₗ[ℝ] ℝ))

def lift (b : B) : I := -L.symm (C b)
def schur : B →ₗ[ℝ] B →ₗ[ℝ] ℝ := D - C.flip.comp (L.symm.toLinearMap.comp C)

theorem solve (b : B) : interior L.toLinearMap C (lift C L b) b := by
  intro v
  change L (-L.symm (C b)) v + C b v = 0
  rw [map_neg, L.apply_symm_apply, LinearMap.neg_apply, neg_add_cancel]

theorem unique {b : B} {u : I} (h : interior L.toLinearMap C u b) :
    u = lift C L b := by
  apply L.injective
  ext v
  have e := solve C L b v
  exact add_right_cancel ((h v).trans e.symm)

theorem schur_formula {b : B} {u : I} (h : interior L.toLinearMap C u b) (v : I) (d : B) :
    hessian L.toLinearMap C D u b v d = schur C D L b d := by
  rw [reduction _ C D h, unique C L h]
  change C d (-L.symm (C b)) + D b d = D b d - C d (L.symm (C b))
  rw [map_neg]
  ring

theorem symmetric (ha : ∀ u v, L u v = L v u) (hd : ∀ b d, D b d = D d b)
    (b d : B) : schur C D L b d = schur C D L d b := by
  have hb := solve C L b
  have he := solve C L d
  rw [← schur_formula C D L hb (lift C L d), ← schur_formula C D L he (lift C L b),
      reduction _ C D hb, reduction _ C D he]
  exact reciprocity _ C D ha hd hb he

/-- Die erste Stelle der Paarung ist der variierte Eingang, die zweite
der Auslesekanal. Gleiche Zeiten bleiben ausdrücklich ausgenommen. -/
theorem retarded_zero (ha : ∀ u v, L u v = L v u) (hd : ∀ b d, D b d = D d b)
    {ι : Type*} (e : ι → B) (t : ι → ℝ)
    (hr : ∀ i j, t i < t j → schur C D L (e j) (e i) = 0)
    (i j : ι) (hne : t i ≠ t j) : schur C D L (e i) (e j) = 0 := by
  rcases lt_or_gt_of_ne hne with h | h
  · rw [symmetric C D L ha hd, hr i j h]
  · exact hr j i h
end Blocks

/-! Vier Abweichungen xᵢ = tᵢ − τᵢ und eine gemeinsame Hilfsuhr r.
Die Wirkung ist eine Realisierung des gegebenen Stellergesetzes. -/

abbrev Four := Fin 4 → ℝ
def clock (x : Four) := (∑ i, x i)/5
def potential (K : ℝ) (x : Four) (r : ℝ) :=
  K/2 * (r^2 + ∑ i, (x i - r)^2)
def load (K : ℝ) (x : Four) (i : Fin 4) := K*(x i - clock x)

theorem clock_split (K : ℝ) (x : Four) (r : ℝ) :
    potential K x r =
      K/2*((∑ i, x i^2) - (∑ i, x i)^2/5) + 5*K/2*(r - clock x)^2 := by
  simp only [potential, clock, Fin.sum_univ_four]
  ring

theorem clock_variation (K : ℝ) (x v : Four) (r d : ℝ) :
    HasDerivAt (fun s : ℝ => potential K (fun i => x i + s*v i) (r+s*d))
      ((∑ i, K*(x i-r)*v i) + K*(5*r-∑ i, x i)*d) 0 := by
  have h := ((hasDerivAt_id' (0:ℝ)).mul_const d).const_add r
  have hx (i : Fin 4) := ((hasDerivAt_id' (0:ℝ)).mul_const (v i)).const_add (x i)
  have hs := HasDerivAt.fun_sum (u := Finset.univ) (fun i _ => ((hx i).sub h).fun_pow 2)
  convert (((h.fun_pow 2).add hs).const_mul (K/2)) using 1
  simp only [Fin.sum_univ_four, Pi.sub_apply]
  ring

theorem clock_stationary {K : ℝ} (hK : 0 < K) (x : Four) (r : ℝ) :
    deriv (fun s : ℝ => potential K x (r+s)) 0 = 0 ↔ r = clock x := by
  have h := (clock_variation K x (fun _ => 0) r 1).deriv
  simp only [mul_zero,add_zero,mul_one,Finset.sum_const_zero,zero_add] at h
  rw [h,mul_eq_zero, or_iff_right hK.ne']
  unfold clock
  constructor <;> intro a <;> linarith only [a]

theorem clock_response (K : ℝ) (x v : Four) (d : ℝ) :
    HasDerivAt (fun s : ℝ => potential K (fun i => x i + s*v i) (clock x+s*d))
      (∑ i, load K x i * v i) 0 := by
  have h := clock_variation K x v (clock x) d
  rw [show 5*clock x - ∑ i, x i = 0 by unfold clock; ring, mul_zero, zero_mul, add_zero] at h
  exact h

theorem clock_inverse {K : ℝ} (hK : 0 < K) (x : Four) (i : Fin 4) :
    x i = (load K x i + ∑ j, load K x j)/K := by
  simp only [load, clock, Fin.sum_univ_four]
  field_simp
  ring

end
end X6Rand.Reduktion
