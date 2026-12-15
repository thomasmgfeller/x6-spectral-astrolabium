-- SPDX-License-Identifier: Apache-2.0
import Mathlib.Analysis.Calculus.Deriv.Add
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Analysis.Calculus.Deriv.Pow
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
# Diskrete Zeitentwicklung bei vorgegebener Anregung

Die Abweichungen e und r sind bei der inneren Variation fest. Eine Folge x hat
zwei Anfangswerte. Im Schritt n → n+1 wirken e(n) und r(n) für n ≥ 1.
Die Amplitudenschranke gilt für die Differenz zweier Folgen mit denselben
Anregungen. Sie setzt keine Erhaltung bei einer Rückkopplung voraus.
-/

namespace X6Dynamik.Impuls
noncomputable section

/-- Gleiches Glied wie Glied.cell k m q p e r, hier in der Reihenfolge p, q. -/
def step (k m p q e r : ℝ) : ℝ :=
  k / 2 * (m * (q - p)^2 - (q - e)^2 - (q - r)^2)

def residual (m p q z e r : ℝ) : ℝ :=
  m * (2*q - p - z) - 2*q + e + r

/-- Nur die zwei benachbarten Glieder enthalten den inneren Wert q. -/
theorem inner_derivative (k m p q z e r a b : ℝ) :
    HasDerivAt (fun y => step k m p y e r + step k m y z a b)
      (k * residual m p q z e r) q := by
  have d := hasDerivAt_id' q
  have l := (((((d.sub_const p).fun_pow 2).const_mul m).fun_sub
    ((d.sub_const e).fun_pow 2)).fun_sub ((d.sub_const r).fun_pow 2)).const_mul (k/2)
  have u := (((((d.const_sub z).fun_pow 2).const_mul m).sub_const
    ((z-a)^2)).sub_const ((z-b)^2)).const_mul (k/2)
  unfold step residual
  convert l.fun_add u using 1
  norm_num
  ring

theorem stationary_iff {k : ℝ} (hk : k ≠ 0) (m p q z e r a b : ℝ) :
    HasDerivAt (fun y => step k m p y e r + step k m y z a b) 0 q ↔
    residual m p q z e r = 0 := by
  have h := inner_derivative k m p q z e r a b
  constructor
  · intro h0
    exact (mul_eq_zero.mp (h.unique h0)).resolve_left hk
  · intro h0
    rwa [h0, mul_zero] at h

theorem algebraic (p q z e r : ℝ) :
    residual 0 p q z e r = 0 ↔ q = (e+r)/2 := by
  unfold residual
  constructor <;> intro h <;> linarith

def advance (m p q e r : ℝ) : ℝ :=
  2*q - p + (e + r - 2*q)/m

theorem solve {m : ℝ} (hm : 0 < m) (p q z e r : ℝ) :
    residual m p q z e r = 0 ↔ z = advance m p q e r := by
  unfold residual advance
  rw [add_comm (2*q - p), ← sub_eq_iff_eq_add, eq_div_iff hm.ne']
  constructor <;> intro h <;> linarith

def Follows (m : ℝ) (e r x : ℕ → ℝ) : Prop :=
  ∀ i, residual m (x i) (x (i+1)) (x (i+2)) (e (i+1)) (r (i+1)) = 0

def orbit (m a b : ℝ) (e r : ℕ → ℝ) : ℕ → ℝ
  | 0 => a
  | 1 => b
  | n+2 => advance m (orbit m a b e r n) (orbit m a b e r (n+1)) (e (n+1)) (r (n+1))

variable {m : ℝ} {e r x y : ℕ → ℝ}

theorem evolution (hm : 0 < m) (a b : ℝ) (E R : ℕ → ℝ) :
    Follows m E R (orbit m a b E R) := by
  intro i
  rw [solve hm, orbit]

/-- Bis einschliesslich n genügen die Anregungen mit Index kleiner als n. -/
theorem causal (hm : 0 < m) {e' r' : ℕ → ℝ}
    (hx : Follows m e r x) (hy : Follows m e' r' y)
    (h0 : x 0 = y 0) (h1 : x 1 = y 1) (n : ℕ)
    (hs : ∀ i < n, e i + r i = e' i + r' i) : x n = y n := by
  induction n using Nat.twoStepInduction with
  | zero => exact h0
  | one => exact h1
  | more i a b =>
    have u := (solve hm _ _ _ _ _).mp (hx i)
    have v := (solve hm _ _ _ _ _).mp (hy i)
    rw [u, v]
    unfold advance
    rw [a (fun j h => hs j (by omega)), b (fun j h => hs j (by omega)),
      hs (i+1) (by omega)]

theorem initial_value (hm : 0 < m) (a b : ℝ) (E R : ℕ → ℝ) :
    ∃! u : ℕ → ℝ, Follows m E R u ∧ u 0 = a ∧ u 1 = b := by
  have h := evolution hm a b E R
  refine ⟨orbit m a b E R, ⟨h, rfl, rfl⟩, ?_⟩
  rintro u ⟨hu,h0,h1⟩
  funext n
  exact causal hm hu h h0 h1 n (fun _ _ => rfl)

/-- Die Differenz zweier Lösungen unter identischer Anregung ist frei. -/
theorem difference (hx : Follows m e r x) (hy : Follows m e r y) :
    Follows m 0 0 (x-y) := by
  intro i
  have u := hx i
  have v := hy i
  simp only [residual, Pi.sub_apply, Pi.zero_apply] at u v ⊢
  linarith only [u,v]

def area (u v : ℕ → ℝ) (n : ℕ) : ℝ :=
  u n * v (n+1) - u (n+1) * v n

/-- Die von zwei freien Abweichungen aufgespannte orientierte Fläche bleibt konstant. -/
theorem wronski (hm : 0 < m) (hx : Follows m 0 0 x) (hy : Follows m 0 0 y)
    (n : ℕ) : area x y n = area x y 0 := by
  induction n with
  | zero => rfl
  | succ i ih =>
    rw [← ih]
    apply mul_left_cancel₀ hm.ne'
    have u := congrArg (fun z => z * y (i+1)) (hx i)
    have v := congrArg (fun z => z * x (i+1)) (hy i)
    simp only [area, residual, Pi.zero_apply] at u v ⊢
    linarith only [u,v]

def energy (m p q : ℝ) : ℝ := m*(q-p)^2 + 2*p*q

/-- Bei Anregung erscheint ein Arbeitsterm mit der zentrierten Differenz z-p. -/
theorem balance {p q z a b : ℝ} (h : residual m p q z a b = 0) :
    energy m q z - energy m p q = (z-p)*(a+b) := by
  unfold energy
  unfold residual at h
  linarith only [congrArg (fun c => c * (z-p)) h]

theorem conserved (hx : Follows m 0 0 x) (n : ℕ) :
    energy m (x n) (x (n+1)) = energy m (x 0) (x 1) := by
  induction n with
  | zero => rfl
  | succ i ih =>
    have h := balance (hx i)
    simp only [Pi.zero_apply, add_zero, mul_zero, sub_eq_zero] at h
    exact h.trans ih

theorem square (m p q : ℝ) :
    m * energy m p q = (m*q - (m-1)*p)^2 + (2*m-1)*p^2 := by
  unfold energy
  ring

theorem positive (hm : 1/2 < m) {p q : ℝ} (h : p ≠ 0 ∨ q ≠ 0) :
    0 < energy m p q := by
  by_cases hp : p = 0
  · have hq := h.resolve_left (not_not.mpr hp)
    rw [hp]
    simpa [energy] using mul_pos (show 0 < m by linarith) (sq_pos_of_ne_zero hq)
  · apply pos_of_mul_pos_right _ (show 0 ≤ m by linarith)
    rw [square]
    exact add_pos_of_nonneg_of_pos (sq_nonneg _) (mul_pos (by linarith) (sq_pos_of_ne_zero hp))

/-- Gleichheit liegt etwa beim Paar (m, m−1) vor. -/
theorem sharp (m : ℝ) :
    m * energy m m (m-1) = (2*m-1)*m^2 := by
  rw [square]
  ring

/-- Uniforme Kontrolle des Quadrats der Abweichung für alle Zeitschritte. -/
theorem amplitude (hm : 1/2 < m) (hx : Follows m e r x) (hy : Follows m e r y)
    (n : ℕ) :
    (x n - y n)^2 ≤ m * energy m (x 0 - y 0) (x 1 - y 1) / (2*m-1) := by
  rw [le_div_iff₀ (by linarith : 0 < 2*m-1)]
  have h := conserved (difference hx hy) n
  simp only [Pi.sub_apply] at h
  rw [← h, square, mul_comm ((x n - y n)^2)]
  exact le_add_of_nonneg_left (sq_nonneg _)

/-- Für 0 < m ≤ 1/2 wächst der Betrag einer freien Lösung mindestens linear. -/
theorem unstable (hm : 0 < m) (hu : m ≤ 1/2) :
    ∃ u : ℕ → ℝ, Follows m 0 0 u ∧ ∀ n : ℕ, (n : ℝ) ≤ |u n| := by
  let u := orbit m 0 (-1) 0 0
  let v := fun i : ℕ => (-1 : ℝ)^i * u i
  have h : Follows m 0 0 u := evolution hm 0 (-1) 0 0
  have s (i : ℕ) : m * (v (i+2) - 2*v (i+1) + v i) = (2-4*m)*v (i+1) := by
    have f := congrArg (fun z => z * (-1 : ℝ)^i) (h i)
    simp only [v, pow_succ, residual, Pi.zero_apply] at f ⊢
    linarith only [f]
  have grow (i : ℕ) : (i : ℝ) ≤ v i ∧ v i + 1 ≤ v (i+1) := by
    induction i with
    | zero => norm_num [v, u, orbit]
    | succ j ih =>
      have pos : 0 ≤ v (j+1) := by linarith [Nat.cast_nonneg (α := ℝ) j]
      have co : 0 ≤ v (j+2) - 2*v (j+1) + v j := by
        apply nonneg_of_mul_nonneg_right _ hm
        rw [s]
        exact mul_nonneg (by linarith) pos
      rw [Nat.cast_succ]
      constructor <;> linarith
  refine ⟨u,h,fun i => ?_⟩
  have ha : |v i| = |u i| := by simp [v, abs_mul]
  rw [← ha]
  exact (grow i).1.trans (le_abs_self _)

end
end X6Dynamik.Impuls
