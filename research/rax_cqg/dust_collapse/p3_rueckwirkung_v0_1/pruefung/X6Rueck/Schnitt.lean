-- SPDX-License-Identifier: Apache-2.0
import Mathlib.Analysis.Calculus.Deriv.Add
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Analysis.Calculus.Deriv.Pow
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
# Die vier freien Uhren und die Rückwirkung am Eingang

J ist der Zeitgradient von U = I − V, ausgewertet am jeweils betrachteten
Zustand. Zur Bildung der partiellen Ableitungen bleiben die Gewichte fest.
Die Anschlusswirkung −δ(t₇−t₀) koppelt die Kette an die Uhr 0.
-/
namespace X6Rueck.Schnitt
noncomputable section

structure Clocks where
  t7 : ℝ
  t8 : ℝ
  t9 : ℝ
  t10 : ℝ

structure Links where
  a : ℝ
  b : ℝ
  c : ℝ

def p (t : Clocks) : Links := ⟨t.t8-t.t7,t.t9-t.t8,t.t10-t.t9⟩
def dot (f x : Links) := f.a*x.a + f.b*x.b + f.c*x.c
def bare (J v : Clocks) := J.t7*v.t7 + J.t8*v.t8 + J.t9*v.t9 + J.t10*v.t10
def work (f : Links) (δ t0 : ℝ) (t : Clocks) := dot f (p t) - δ*(t.t7-t0)
def variation (J : Clocks) (f : Links) (δ : ℝ) (v : Clocks) :=
  bare J v + dot f (p v) - δ*v.t7

def shift (t v : Clocks) (z : ℝ) : Clocks :=
  ⟨t.t7+z*v.t7,t.t8+z*v.t8,t.t9+z*v.t9,t.t10+z*v.t10⟩

theorem work_shift (f : Links) (δ t0 u : ℝ) (t v : Clocks) (z : ℝ) :
    work f δ (t0+z*u) (shift t v z) =
      work f δ t0 t + z*(dot f (p v) - δ*v.t7 + δ*u) := by
  unfold work dot p shift
  ring

/-- Die Gegenreaktion an der Uhr 0 hat das Vorzeichen +δ. -/
theorem derivative (U : Clocks → ℝ) (J : Clocks) (f : Links) (δ t0 u : ℝ) (t v : Clocks)
    (h : HasDerivAt (fun z => U (shift t v z)) (bare J v) 0) :
    HasDerivAt (fun z => U (shift t v z) + work f δ (t0+z*u) (shift t v z))
      (variation J f δ v + δ*u) 0 := by
  simp only [work_shift]
  convert h.fun_add (((hasDerivAt_id' (0:ℝ)).mul_const
    (dot f (p v) - δ*v.t7 + δ*u)).const_add (work f δ t0 t)) using 1
  unfold variation
  ring

def balance (J : Clocks) (f : Links) (δ : ℝ) : Prop :=
  J.t7-f.a-δ = 0 ∧ J.t8+f.a-f.b = 0 ∧ J.t9+f.b-f.c = 0 ∧ J.t10+f.c = 0

def required (J : Clocks) (f : Links) (δ : ℝ) : Prop :=
  f.a = -(J.t8+J.t9+J.t10) ∧ f.b = -(J.t9+J.t10) ∧ f.c = -J.t10 ∧
  δ = J.t7+J.t8+J.t9+J.t10

theorem regroup (J : Clocks) (f : Links) (δ : ℝ) (v : Clocks) :
    variation J f δ v =
      (J.t7-f.a-δ)*v.t7 + (J.t8+f.a-f.b)*v.t8 +
      (J.t9+f.b-f.c)*v.t9 + (J.t10+f.c)*v.t10 := by
  unfold variation bare dot p
  ring

theorem balance_iff (J : Clocks) (f : Links) (δ : ℝ) :
    balance J f δ ↔ required J f δ := by
  constructor <;> rintro ⟨a,b,c,d⟩ <;> refine ⟨?_,?_,?_,?_⟩ <;> linarith only [a,b,c,d]

theorem stationary_iff (J : Clocks) (f : Links) (δ : ℝ) :
    (∀ v, variation J f δ v = 0) ↔ required J f δ := by
  rw [← balance_iff]
  simp only [regroup]
  constructor
  · intro h
    refine ⟨?_,?_,?_,?_⟩
    · simpa using h ⟨1,0,0,0⟩
    · simpa using h ⟨0,1,0,0⟩
    · simpa using h ⟨0,0,1,0⟩
    · simpa using h ⟨0,0,0,1⟩
  · rintro ⟨a,b,c,d⟩ v
    simp [a,b,c,d]

theorem action_iff (U : Clocks → ℝ) (J : Clocks) (f : Links) (δ t0 : ℝ) (t : Clocks)
    (h : ∀ v, HasDerivAt (fun z => U (shift t v z)) (bare J v) 0) :
    (∀ v, HasDerivAt (fun z => U (shift t v z) + work f δ t0 (shift t v z)) 0 0) ↔
      required J f δ := by
  rw [← stationary_iff]
  have d (v : Clocks) : HasDerivAt
      (fun z => U (shift t v z) + work f δ t0 (shift t v z)) (variation J f δ v) 0 := by
    simpa only [mul_zero,add_zero] using derivative U J f δ t0 0 t v (h v)
  constructor
  · exact fun e v => (d v).unique (e v)
  · intro e v
    simpa only [e v] using d v

def loaded (J L : Clocks) : Clocks :=
  ⟨J.t7+L.t7,J.t8+L.t8,J.t9+L.t9,J.t10+L.t10⟩

def total (F k : Links) : Links := ⟨F.a+k.a,F.b+k.b,F.c+k.c⟩

/-- L sind direkte Zeitlasten, F die äusseren Linklasten, k die Ableitungen
einer Zusatzwirkung nach p. D ist deren Variation in den freien Feldrichtungen.
Die Zusatzwirkung hängt von den vier Zeiten nur über p ab. -/
theorem field_iff {Q : Type*} (J L : Clocks) (F k : Links) (δ : ℝ) (D : Q → ℝ)
    (q₀ : Q) (h₀ : D q₀ = 0) :
    (∀ v q, variation J F δ v + bare L v + dot k (p v) + D q = 0) ↔
      (∀ q, D q = 0) ∧ required (loaded J L) (total F k) δ := by
  have eq (v : Clocks) : variation J F δ v + bare L v + dot k (p v) =
      variation (loaded J L) (total F k) δ v := by
    unfold variation bare loaded dot total
    ring
  simp only [eq,← stationary_iff]
  constructor
  · intro h
    have e (v : Clocks) : variation (loaded J L) (total F k) δ v = 0 := by
      simpa only [h₀,add_zero] using h v q₀
    exact ⟨fun q => by simpa only [e,zero_add] using h ⟨0,0,0,0⟩ q,e⟩
  · rintro ⟨hd,hv⟩ v q
    rw [hd,hv,add_zero]

/-! Endspalte bei 10. Alle Abstände dⱼ sind t₁₀−tⱼ. Die Ordnung
schränkt die Abstände ein. Die Vorgängerzeiten dürfen sich ändern. -/
structure Lags where
  d9 : ℝ
  d8 : ℝ
  d7 : ℝ
  d14 : ℝ
  d18 : ℝ
  d19 : ℝ
  d22 : ℝ

structure Causal (d : Lags) : Prop where
  h9 : 0 < d.d9
  h8 : d.d9 < d.d8
  h7 : d.d8 < d.d7
  h14 : d.d7 ≤ d.d14
  h18 : d.d7 ≤ d.d18
  h19 : d.d7 ≤ d.d19
  h22 : d.d7 ≤ d.d22

def G10 (d : Lags) :=
  d.d9 - 9*d.d8 + 16*d.d7 - 8*(d.d14 + d.d18 + d.d19 + d.d22)

def g10 (s : ℝ) (d : Lags) :=
  s/2*(19 + d.d9^2 - 9*d.d8^2 + 16*d.d7^2 -
    8*(d.d14^2 + d.d18^2 + d.d19^2 + d.d22^2))

/-- Am Endereignis gibt es keinen ausgehenden Term. Alle sieben
Abstände ändern sich bei einer Verschiebung dieser Uhr um denselben Wert. -/
def move (d : Lags) (z : ℝ) : Lags :=
  ⟨d.d9+z,d.d8+z,d.d7+z,d.d14+z,d.d18+z,d.d19+z,d.d22+z⟩

theorem terminal_shift (d : Lags) (w z : ℝ) :
    -g10 w (move d z) = -g10 w d + (-w*G10 d)*z + 12*w*z^2 := by
  unfold g10 move G10
  ring

theorem terminal_gradient (d : Lags) (w C : ℝ) :
    HasDerivAt (fun z => C - g10 w (move d z)) (-w*G10 d) 0 := by
  simp only [sub_eq_add_neg,terminal_shift]
  have h := hasDerivAt_id' (0:ℝ)
  convert (hasDerivAt_const (0:ℝ) C).fun_add
    (((h.const_mul (-w*G10 d)).const_add (-g10 w d)).fun_add
      ((h.fun_pow 2).const_mul (12*w))) using 1
  norm_num

variable {d : Lags} {w s : ℝ} {J : Clocks} {f : Links} {δ : ℝ}

theorem linear_bound (h : Causal d) : G10 d < -16*d.d7 := by
  unfold G10
  linarith only [h.h9,h.h8,h.h14,h.h18,h.h19,h.h22]

theorem terminal_force (h : Causal d) (hw : 0 < w) (hj : J.t10 = -w*G10 d)
    (hb : balance J f δ) : f.c < -16*w*d.d7 ∧ -16*w*d.d7 < 0 := by
  have e := mul_lt_mul_of_pos_left (linear_bound h) hw
  have hd := (h.h9.trans h.h8).trans h.h7
  constructor
  · linarith only [hb.2.2.2,hj,e]
  · linarith only [mul_pos hw hd]

theorem unloaded_impossible (h : Causal d) (hw : 0 < w) (hj : J.t10 = -w*G10 d)
    (hz : f.c = 0) (δ : ℝ) : ¬ balance J f δ := by
  intro hb
  obtain ⟨a,b⟩ := terminal_force h hw hj hb
  exact (a.trans b).ne hz

theorem quadratic_bound (h : Causal d) (hs : 0 < s) :
    g10 s d < s/2*(19-8*d.d8^2-8*d.d7^2-8*d.d19^2) := by
  have j : d.d9^2 < d.d8^2 := pow_lt_pow_left₀ h.h8 h.h9.le (by decide)
  have aux {v : ℝ} (e : d.d7 ≤ v) : d.d7^2 ≤ v^2 :=
    pow_le_pow_left₀ ((h.h9.trans h.h8).trans h.h7).le e 2
  apply mul_lt_mul_of_pos_left _ (half_pos hs)
  linarith only [j,aux h.h14,aux h.h18,aux h.h22]

theorem negative_g (h : Causal d) (hs : 0 < s) (ha : 11/10 ≤ d.d7 ∨ 8/5 ≤ d.d19) :
    g10 s d < 0 := by
  apply lt_trans (quadratic_bound h hs)
  apply mul_neg_of_pos_of_neg (half_pos hs)
  rcases ha with x | x
  · have a := pow_le_pow_left₀ (by norm_num : (0:ℝ) ≤ 11/10) x 2
    have b := pow_le_pow_left₀ (by norm_num : (0:ℝ) ≤ 11/10) (x.trans h.h19) 2
    linarith only [a,b,sq_nonneg d.d8]
  · have a := pow_le_pow_left₀ (by norm_num : (0:ℝ) ≤ 8/5) x 2
    linarith only [a,sq_nonneg d.d7,sq_nonneg d.d8]

end
end X6Rueck.Schnitt
