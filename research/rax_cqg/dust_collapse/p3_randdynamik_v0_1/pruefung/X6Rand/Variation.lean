-- SPDX-License-Identifier: Apache-2.0
import Mathlib.Analysis.Calculus.Deriv.Add
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Analysis.Calculus.Deriv.Pow
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
# Erste Variation der endlichen X6-Wirkung

V ist die endliche Ereignismenge. Für nicht vorhandene Kanten setzt man
c i j = 0. In allen Variationen bleiben V und c fest. Das Vorzeichen von J
entspricht der ausgehenden abzüglich der eingehenden Reaktion.
-/
namespace X6Rand.Variation
noncomputable section
variable {ι : Type*} (V : Finset ι) (c : ι → ι → ℝ)

def F (t : ι → ℝ) (j : ι) : ℝ :=
  19 + ∑ i ∈ V, c i j * (t j - t i)^2

def flow (t w : ι → ℝ) (i j : ι) : ℝ :=
  c i j * w j * (t j - t i)

def J (t w : ι → ℝ) (i : ι) : ℝ :=
  (∑ j ∈ V, flow c t w i j) - ∑ j ∈ V, flow c t w j i

def S (t w : ι → ℝ) : ℝ :=
  ∑ j ∈ V, w j * F V c t j / 2

/-- Summation nach Endpunkten, ohne Symmetrieannahme an die Kopplungen. -/
theorem summation (t w u : ι → ℝ) :
    (∑ i ∈ V, J V c t w i * u i) =
    ∑ j ∈ V, ∑ i ∈ V, flow c t w i j * (u i - u j) := by
  simp only [J, sub_mul, Finset.sum_mul, mul_sub, Finset.sum_sub_distrib]
  rw [Finset.sum_comm (s := V) (t := V) (f := fun i j => flow c t w i j * u i)]

theorem balance (t w : ι → ℝ) :
    (∑ i ∈ V, J V c t w i) = 0 := by
  simpa using summation V c t w (fun _ => 1)

theorem translation (t w : ι → ℝ) (a : ℝ) :
    S V c (fun i => t i + a) w = S V c t w := by
  simp only [S, F, add_sub_add_right_eq_sub]

variable {t w : ℝ → ι → ℝ} {u v : ι → ℝ} {s : ℝ}

theorem clock_derivative (ht : ∀ i ∈ V, HasDerivAt (fun x => t x i) (u i) s)
    (j : ι) (hj : j ∈ V) :
    HasDerivAt (fun x => F V c (t x) j)
      (∑ i ∈ V, c i j * (2 * (t s j - t s i) * (u j - u i))) s := by
  unfold F
  apply HasDerivAt.const_add
  apply HasDerivAt.fun_sum
  intro i hi
  simpa using (((ht j hj).fun_sub (ht i hi)).fun_pow 2).const_mul (c i j)

theorem row_derivative (ht : ∀ i ∈ V, HasDerivAt (fun x => t x i) (u i) s)
    (hw : ∀ i ∈ V, HasDerivAt (fun x => w x i) (v i) s) (j : ι) (hj : j ∈ V) :
    HasDerivAt (fun x => w x j * F V c (t x) j / 2)
      (F V c (t s) j * v j / 2 -
        ∑ i ∈ V, flow c (t s) (w s) i j * (u i - u j)) s := by
  have a := ((hw j hj).fun_mul (clock_derivative V c ht j hj)).div_const 2
  convert a using 1
  simp only [flow, div_eq_mul_inv, add_mul, Finset.mul_sum, Finset.sum_mul]
  rw [show v j * F V c (t s) j = F V c (t s) j * v j by ring, sub_eq_add_neg,
    ← Finset.sum_neg_distrib]
  congr 1
  apply Finset.sum_congr rfl
  intro i _
  ring

/-- Richtungsableitung auch längs beliebiger differenzierbarer Kurven. -/
theorem first_variation (ht : ∀ i ∈ V, HasDerivAt (fun x => t x i) (u i) s)
    (hw : ∀ i ∈ V, HasDerivAt (fun x => w x i) (v i) s) :
    HasDerivAt (fun x => S V c (t x) (w x))
      ((∑ j ∈ V, F V c (t s) j * v j / 2) -
       (∑ i ∈ V, J V c (t s) (w s) i * u i)) s := by
  rw [summation, ← Finset.sum_sub_distrib]
  unfold S
  apply HasDerivAt.fun_sum
  exact row_derivative V c ht hw

/-- Nach Addition einer beliebigen äusseren Wirkung mit der angegebenen
ersten Variation überleben auf stationären Lösungen nur freie Randdaten.
Die Indizes für Zeit und Gewicht dürfen verschieden sein. -/
theorem boundary_variation {ext : ℝ → ℝ} {a b : ι → ℝ}
    (ht : ∀ i ∈ V, HasDerivAt (fun x => t x i) (u i) s)
    (hw : ∀ i ∈ V, HasDerivAt (fun x => w x i) (v i) s)
    (he : HasDerivAt ext ((∑ i ∈ V, a i * u i) + (∑ j ∈ V, b j * v j)) s)
    (T W : ι → Prop) [DecidablePred T] [DecidablePred W]
    (time : ∀ i ∈ V, ¬ T i → J V c (t s) (w s) i = a i ∨ u i = 0)
    (weight : ∀ j ∈ V, ¬ W j → F V c (t s) j / 2 + b j = 0 ∨ v j = 0) :
    HasDerivAt (fun x => S V c (t x) (w x) + ext x)
      ((∑ i ∈ V with T i, (a i - J V c (t s) (w s) i) * u i) +
       (∑ j ∈ V with W j, (F V c (t s) j / 2 + b j) * v j)) s := by
  have rt : (∑ i ∈ V with T i, (a i - J V c (t s) (w s) i) * u i) =
      ∑ i ∈ V, (a i - J V c (t s) (w s) i) * u i := by
    apply Finset.sum_filter_of_ne
    intro i hi h
    by_contra ni
    rcases time i hi ni with e|e <;> simp [e] at h
  have rwgt : (∑ j ∈ V with W j, (F V c (t s) j / 2 + b j) * v j) =
      ∑ j ∈ V, (F V c (t s) j / 2 + b j) * v j := by
    apply Finset.sum_filter_of_ne
    intro j hj h
    by_contra nj
    rcases weight j hj nj with e|e <;> simp [e] at h
  rw [rt, rwgt]
  convert (first_variation V c ht hw).fun_add he using 1
  simp only [sub_mul, add_mul, Finset.sum_add_distrib, Finset.sum_sub_distrib,
    div_eq_mul_inv, mul_right_comm _ (2 : ℝ)⁻¹]
  ring

/-- Projektkonvention I = 19 S_d = −∑ w F / 2. -/
def I (t w : ι → ℝ) : ℝ := - S V c t w

theorem native_first_variation
    (ht : ∀ i ∈ V, HasDerivAt (fun x => t x i) (u i) s)
    (hw : ∀ i ∈ V, HasDerivAt (fun x => w x i) (v i) s) :
    HasDerivAt (fun x => I V c (t x) (w x))
      ((∑ i ∈ V, J V c (t s) (w s) i * u i) -
       (∑ j ∈ V, F V c (t s) j * v j / 2)) s := by
  simpa only [I, neg_sub] using (first_variation V c ht hw).neg

/-- Eine Zusatzwirkung mit d(ext) = −∑ a dt kann die inneren
Steller und Quellen enthalten. T und W markieren die Randvariablen. -/
theorem native_boundary_variation {ext : ℝ → ℝ} {a : ι → ℝ}
    (ht : ∀ i ∈ V, HasDerivAt (fun x => t x i) (u i) s)
    (hw : ∀ i ∈ V, HasDerivAt (fun x => w x i) (v i) s)
    (he : HasDerivAt ext (-(∑ i ∈ V, a i * u i)) s)
    (T W : ι → Prop) [DecidablePred T] [DecidablePred W]
    (time : ∀ i ∈ V, ¬ T i → J V c (t s) (w s) i = a i ∨ u i = 0)
    (weight : ∀ j ∈ V, ¬ W j → F V c (t s) j = 0 ∨ v j = 0) :
    HasDerivAt (fun x => I V c (t x) (w x) + ext x)
      ((∑ i ∈ V with T i, (J V c (t s) (w s) i - a i) * u i) -
       (∑ j ∈ V with W j, F V c (t s) j * v j / 2)) s := by
  have rt : (∑ i ∈ V with T i, (J V c (t s) (w s) i - a i) * u i) =
      ∑ i ∈ V, (J V c (t s) (w s) i - a i) * u i := by
    apply Finset.sum_filter_of_ne
    intro i hi h
    by_contra ni
    rcases time i hi ni with e|e <;> simp [e] at h
  have rwgt : (∑ j ∈ V with W j, F V c (t s) j * v j / 2) =
      ∑ j ∈ V, F V c (t s) j * v j / 2 := by
    apply Finset.sum_filter_of_ne
    intro j hj h
    by_contra nj
    rcases weight j hj nj with e|e <;> simp [e] at h
  rw [rt,rwgt]
  convert (native_first_variation V c ht hw).fun_add he using 1
  simp only [sub_mul, Finset.sum_sub_distrib]
  ring

variable (P : ι → Prop) [DecidablePred P]

def mark (i : ι) : ℝ := if P i then 1 else 0

def across (t w : ι → ℝ) : ℝ :=
  (∑ j ∈ V, ∑ i ∈ V, if P i ∧ ¬P j then flow c t w i j else 0) -
  (∑ j ∈ V, ∑ i ∈ V, if ¬P i ∧ P j then flow c t w i j else 0)

theorem marked (t w : ι → ℝ) :
    (∑ j ∈ V, ∑ i ∈ V, flow c t w i j * (mark P i - mark P j)) =
      across V c P t w := by
  unfold across
  rw [← Finset.sum_sub_distrib]
  apply Finset.sum_congr rfl
  intro j _
  rw [← Finset.sum_sub_distrib]
  apply Finset.sum_congr rfl
  intro i _
  by_cases hi : P i <;> by_cases hj : P j <;> simp [hi,hj,mark]

theorem cut_balance (t w : ι → ℝ) :
    (∑ i ∈ V with P i, J V c t w i) = across V c P t w := by
  rw [← marked, ← summation, Finset.sum_filter]
  apply Finset.sum_congr rfl
  intro i _
  by_cases hi : P i <;> simp [mark,hi]

/-- Die Verschiebung betrifft alle Zeiten auf der markierten Seite.
Die Vorzeichen der Koeffizienten sind frei. Die zweite Variation
hat daher kein vorgegebenes Vorzeichen. -/
def stiffness (w : ι → ℝ) : ℝ :=
  ∑ j ∈ V, ∑ i ∈ V, c i j * w j * (mark P i - mark P j)^2

def shift (t : ι → ℝ) (a : ℝ) (i : ι) : ℝ := t i + a * mark P i

theorem finite_shift (t w : ι → ℝ) (a : ℝ) :
    I V c (shift P t a) w = I V c t w + a * across V c P t w -
      a^2 / 2 * stiffness V c P w := by
  rw [← marked]
  unfold I S stiffness
  simp only [← Finset.sum_neg_distrib,Finset.mul_sum,← Finset.sum_add_distrib,
    ← Finset.sum_sub_distrib]
  apply Finset.sum_congr rfl
  intro j _
  unfold F
  simp only [mul_add, add_div, neg_add, add_assoc]
  rw [add_sub_assoc, add_sub_assoc]
  congr 1
  simp only [div_eq_mul_inv, Finset.mul_sum, Finset.sum_mul, ← Finset.sum_neg_distrib,
    ← Finset.sum_add_distrib, ← Finset.sum_sub_distrib]
  apply Finset.sum_congr rfl
  intro i _
  unfold shift flow
  ring

theorem cut_variation (t w : ι → ℝ) :
    HasDerivAt (fun a => I V c (shift P t a) w) (across V c P t w) 0 := by
  simp only [finite_shift]
  have h₁ := (((hasDerivAt_id' (0:ℝ)).mul_const (across V c P t w)).const_add (I V c t w))
  have h₂ := ((((hasDerivAt_id' (0:ℝ)).fun_pow 2).div_const 2).mul_const (stiffness V c P w))
  simpa using h₁.fun_sub h₂

end
end X6Rand.Variation
