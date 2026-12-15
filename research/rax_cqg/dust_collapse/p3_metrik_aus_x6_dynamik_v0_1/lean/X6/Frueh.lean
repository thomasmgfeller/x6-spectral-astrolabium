-- SPDX-License-Identifier: Apache-2.0
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp

/-!
# X6, Abschnitt 3. Eine notwendige Schranke für jede Raumkomponente

Die positiven Beiträge werden in einen Pivot und die übrige Menge s zerlegt.
Die negativen Beiträge stehen mit ihren Beträgen auf der Menge n. Das von
den Modellgleichungen geforderte zweite Moment ist 1. Die Geometrie geht
nur in die Schranken für die Geschwindigkeiten und die Vergleichspaare ein.
-/

namespace X6.Frueh
noncomputable section

variable {ι : Type*}

/-- Die beiden Kegelbedingungen in den Variablen der Zeile.
D und u sind Abstand und Geschwindigkeit des Pivots, d und v die des
anderen Vorgängers. Das Quadratgesetz vermeidet Quadratwurzeln. -/
theorem pivot_pair {D d u v : ℝ} (hd : 0 < d) (hlt : d < D)
    (hv : v ^ 2 ≤ 1) (hpair : (D * u - d * v) ^ 2 ≤ (D - d) ^ 2) :
    (v - u) ^ 2 ≤ (D / d - 1) * (1 - u ^ 2) := by
  have hD := hd.trans hlt
  have hp : d * (v - u) ^ 2 ≤ (D - d) * (1 - u ^ 2) := by
    apply le_of_mul_le_mul_left _ hD
    linarith only [hpair, mul_nonneg (mul_nonneg hd.le (sub_nonneg.mpr hlt.le))
      (sub_nonneg.mpr hv)]
  rw [show D / d - 1 = (D - d) / d by field_simp,
    div_mul_eq_mul_div, le_div_iff₀ hd]
  rw [mul_comm]
  exact hp

theorem two_speeds {u v : ℝ} (hu : u ^ 2 ≤ 1) (hv : v ^ 2 ≤ 1) :
    (v - u) ^ 2 ≤ 4 := by
  linarith only [hu, hv, sq_nonneg (u + v)]

/-- Cauchy-Schwarz für die negativen Beiträge mit ihren Beträgen b. -/
theorem negative_side (n : Finset ι) (b v : ι → ℝ) (hb : ∀ i ∈ n, 0 ≤ b i) :
    (∑ i ∈ n, b i * v i) ^ 2 ≤ (∑ i ∈ n, b i) * ∑ i ∈ n, b i * v i ^ 2 := by
  exact Finset.sum_sq_le_sum_mul_sum_of_sq_eq_mul n hb
    (fun i hi => mul_nonneg (hb i hi) (sq_nonneg _)) (fun i _ => by ring)

/-- Doppelte Summation zählt ein ungeordnetes Paar zweimal. -/
theorem variance_identity (s : Finset ι) (a v : ι → ℝ) :
    (∑ i ∈ s, ∑ k ∈ s, a i * a k * (v i - v k) ^ 2) =
    2 * ((∑ i ∈ s, a i) * (∑ i ∈ s, a i * v i ^ 2)
       - (∑ i ∈ s, a i * v i) ^ 2) := by
  have hmul : (∑ i ∈ s, a i * v i) ^ 2 =
      (∑ i ∈ s, a i * v i) * (∑ i ∈ s, a i * v i) := sq _
  rw [hmul]
  calc
    _ = ∑ i ∈ s, ∑ k ∈ s, ((a i * v i ^ 2) * a k + a i * (a k * v k ^ 2)
        - 2 * (a i * v i * (a k * v k))) := by
          apply Finset.sum_congr rfl
          intro i _
          apply Finset.sum_congr rfl
          intro k _
          ring
    _ = _ := by
      simp only [Finset.sum_sub_distrib, Finset.sum_add_distrib, ← Finset.mul_sum,
        ← Finset.sum_mul]
      ring

variable [DecidableEq ι]

/-- Die im Artikel verwendete Paarsumme ohne Pivot, inklusive Faktor 4. -/
def pairCost (s : Finset ι) (a : ι → ℝ) : ℝ :=
  2 * ∑ i ∈ s, ∑ k ∈ s, if i = k then 0 else a i * a k

theorem variance_bound (s : Finset ι) (a v : ι → ℝ)
    (ha : ∀ i ∈ s, 0 ≤ a i) (hv : ∀ i ∈ s, v i ^ 2 ≤ 1) :
    (∑ i ∈ s, a i) * (∑ i ∈ s, a i * v i ^ 2) - (∑ i ∈ s, a i * v i) ^ 2
      ≤ pairCost s a := by
  have h : (∑ i ∈ s, ∑ k ∈ s, a i * a k * (v i - v k) ^ 2)
      ≤ 4 * ∑ i ∈ s, ∑ k ∈ s, if i = k then 0 else a i * a k := by
    simp only [Finset.mul_sum]
    apply Finset.sum_le_sum
    intro i hi
    apply Finset.sum_le_sum
    intro k hk
    by_cases e : i = k
    · simp [e]
    · rw [if_neg e, mul_comm (4 : ℝ)]
      exact mul_le_mul_of_nonneg_left (two_speeds (hv k hk) (hv i hi))
        (mul_nonneg (ha i hi) (ha k hk))
  rw [variance_identity] at h
  unfold pairCost
  linarith only [h]

def nearBudget (s near : Finset ι) (a d : ι → ℝ) (D : ℝ) : ℝ :=
  ∑ i ∈ s, if i ∈ near then a i * (D / d i - 1) else 0

def farMass (s near : Finset ι) (a : ι → ℝ) : ℝ :=
  ∑ i ∈ s, if i ∈ near then 0 else a i

theorem pivot_sum (s near : Finset ι) (a d v : ι → ℝ) (D u : ℝ)
    (ha : ∀ i ∈ s, 0 ≤ a i) (hv : ∀ i ∈ s, v i ^ 2 ≤ 1) (hu : u ^ 2 ≤ 1)
    (hc : ∀ i ∈ s, i ∈ near →
      0 < d i ∧ d i < D ∧ (D * u - d i * v i) ^ 2 ≤ (D - d i) ^ 2)
    (hB : nearBudget s near a d D ≤ 1) :
    (∑ i ∈ s, a i * (v i - u) ^ 2) ≤ 1 - u ^ 2 + 4 * farMass s near a := by
  calc
    _ ≤ nearBudget s near a d D * (1 - u ^ 2) + 4 * farMass s near a := by
      unfold nearBudget farMass
      rw [Finset.sum_mul, Finset.mul_sum, ← Finset.sum_add_distrib]
      apply Finset.sum_le_sum
      intro i hi
      by_cases e : i ∈ near
      · obtain ⟨hd, hlt, hpair⟩ := hc i hi e
        simp only [if_pos e, mul_zero, add_zero, mul_assoc]
        exact mul_le_mul_of_nonneg_left (pivot_pair hd hlt (hv i hi) hpair) (ha i hi)
      · simp only [if_neg e, zero_mul, zero_add]
        rw [mul_comm (4 : ℝ)]
        exact mul_le_mul_of_nonneg_left (two_speeds hu (hv i hi)) (ha i hi)
    _ ≤ _ := by
      linarith only [mul_le_mul_of_nonneg_right hB (sub_nonneg.mpr hu)]

omit [DecidableEq ι] in
theorem pivot_identity (s : Finset ι) (a v : ι → ℝ) (u : ℝ) :
    (∑ i ∈ s, a i * (v i - u) ^ 2) =
      (∑ i ∈ s, a i * v i ^ 2) - 2 * u * (∑ i ∈ s, a i * v i)
      + u ^ 2 * ∑ i ∈ s, a i := by
  rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_sub_distrib, ← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro i _
  ring

/-- Eine Zeile in normierten Variablen. p ist das positive Pivotgewicht.
u und v sind räumliche Differenzen geteilt durch die Zeitdifferenz.
Die Bedingungen norm und mixed sind die Uhrnorm und das Nullmischmoment. -/
structure Row (ι : Type*) [DecidableEq ι] where
  s : Finset ι
  n : Finset ι
  near : Finset ι
  p : ℝ
  u : ℝ
  D : ℝ
  a : ι → ℝ
  b : ι → ℝ
  d : ι → ℝ
  v : ι → ℝ
  hp : 0 ≤ p
  ha : ∀ i ∈ s, 0 ≤ a i
  hb : ∀ i ∈ n, 0 ≤ b i
  hu : u ^ 2 ≤ 1
  hv : ∀ i ∈ s, v i ^ 2 ≤ 1
  hc : ∀ i ∈ s, i ∈ near →
      0 < d i ∧ d i < D ∧ (D * u - d i * v i) ^ 2 ≤ (D - d i) ^ 2
  norm : (∑ i ∈ n, b i) = 1 + (p + ∑ i ∈ s, a i)
  mixed : (∑ i ∈ n, b i * v i) = p * u + ∑ i ∈ s, a i * v i

namespace Row
variable (r : Row ι)

def A : ℝ := r.p + ∑ i ∈ r.s, r.a i
def H : ℝ := r.p * r.u ^ 2 + (∑ i ∈ r.s, r.a i * r.v i ^ 2) -
  ∑ i ∈ r.n, r.b i * r.v i ^ 2
def B : ℝ := nearBudget r.s r.near r.a r.d r.D
def L : ℝ := pairCost r.s r.a + 4 * r.p * farMass r.s r.near r.a

theorem A_nonneg : 0 ≤ r.A := add_nonneg r.hp (Finset.sum_nonneg r.ha)

/-- Gemeinsamer Schluss für die exakte Paarsumme und eine gröbere Gegenrechnung. -/
theorem with_variance {Q : ℝ} (hB : r.B ≤ 1)
    (hQ : (∑ i ∈ r.s, r.a i) * (∑ i ∈ r.s, r.a i * r.v i ^ 2)
      - (∑ i ∈ r.s, r.a i * r.v i) ^ 2 ≤ Q) :
    r.H ≤ (r.A + (Q + 4 * r.p * farMass r.s r.near r.a)) / (1 + r.A) := by
  have hpos : 0 < 1 + r.A := add_pos_of_pos_of_nonneg one_pos r.A_nonneg
  have hn := negative_side r.n r.b r.v r.hb
  rw [r.norm, r.mixed] at hn
  have hpiv := pivot_sum r.s r.near r.a r.d r.v r.D r.u r.ha r.hv r.hu r.hc hB
  rw [pivot_identity] at hpiv
  have hh := mul_le_mul_of_nonneg_left hpiv r.hp
  have hm : (∑ i ∈ r.s, r.a i * r.v i ^ 2) ≤ ∑ i ∈ r.s, r.a i :=
    Finset.sum_le_sum (fun i hi => mul_le_of_le_one_right (r.ha i hi) (r.hv i hi))
  apply (le_div_iff₀ hpos).mpr
  unfold H A
  linarith only [hn, hh, hm, hQ]

/-- Abschnitt 3, obere Grenze für das Raum-Moment. -/
theorem cap (hB : r.B ≤ 1) : r.H ≤ (r.A + r.L) / (1 + r.A) :=
  r.with_variance hB (variance_bound r.s r.a r.v r.ha r.hv)

/-- Unter den beiden Schranken kann es keine normierte Raumrichtung geben. -/
theorem obstruction (hB : r.B ≤ 1) (hL : r.L < 1) : r.H < 1 := by
  apply lt_of_le_of_lt (r.cap hB)
  apply (div_lt_iff₀ (add_pos_of_pos_of_nonneg one_pos r.A_nonneg)).mpr
  linarith only [hL]


/-- Monotonie für nach oben gerundete Schranken wie in der Ergebnistabelle. -/
theorem rounded_cap {A' L' : ℝ} (hB : r.B ≤ 1)
    (hA : r.A ≤ A') (hL : r.L ≤ L') (hsmall : L' ≤ 1) :
    r.H ≤ (A' + L') / (1 + A') := by
  have h0 := r.A_nonneg
  apply le_trans (r.cap hB)
  apply (div_le_div_iff₀ (add_pos_of_pos_of_nonneg one_pos h0)
    (add_pos_of_pos_of_nonneg one_pos (h0.trans hA))).mpr
  linarith only [mul_nonneg (sub_nonneg.mpr hA) (sub_nonneg.mpr hsmall),
    mul_nonneg (sub_nonneg.mpr hL) (add_nonneg zero_le_one (h0.trans hA))]

/-- Gegenrechnung ohne Doppelsumme. Die Varianz der restlichen positiven
Terme ist durch das Quadrat ihrer Gewichtssumme beschränkt. -/
theorem coarse_cap (hB : r.B ≤ 1) :
    r.H ≤ (r.A + ((∑ i ∈ r.s, r.a i) ^ 2 + 4 * r.p * farMass r.s r.near r.a)) /
      (1 + r.A) := by
  apply r.with_variance hB
  have h : (∑ i ∈ r.s, r.a i * r.v i ^ 2) ≤ ∑ i ∈ r.s, r.a i :=
    Finset.sum_le_sum (fun i hi => mul_le_of_le_one_right (r.ha i hi) (r.hv i hi))
  linarith only [mul_le_mul_of_nonneg_left h (Finset.sum_nonneg r.ha),
    sq_nonneg (∑ i ∈ r.s, r.a i * r.v i)]

/-- Gruppenweise externe Daten für die beiden Ordnungen. Die Bedingungen
betreffen nur die positiven Gewichte. Der Beweis benötigt keine Ortswerte. -/
def grouped (p S F : ℝ) : Prop :=
  -- 4,5,6,11,14,16,19
  (p ≤ 7.584 ∧ S ≤ 0.257 ∧ F ≤ 0) ∨
  -- 12,13
  (p ≤ 0.061 ∧ S ≤ 0.096 ∧ F ≤ 0.096) ∨
  -- 18, nach Ausschluss der späten Wurzel
  (p ≤ 7.768 ∧ S ≤ 0.061 ∧ F ≤ 0.00384) ∨
  -- 21, H
  (p ≤ 4.1775 ∧ S ≤ 0.0393 ∧ F ≤ 0.03653) ∨
  -- 21, G
  (p ≤ 4.0878 ∧ S ≤ 0.0391 ∧ F ≤ 0.03685)

theorem grouped_inequality {p S F : ℝ} (hp : 0 ≤ p) (hS : 0 ≤ S)
    (hg : grouped p S F) :
    p + S + (S ^ 2 + 4 * p * F) < 0.926 * (1 + (p + S)) := by
  have aux : ∀ P T U : ℝ, p ≤ P → S ≤ T → F ≤ U → 0 ≤ U →
      P + T + (T ^ 2 + 4 * P * U) < 0.926 * (1 + (P + T)) →
      p + S + (S ^ 2 + 4 * p * F) < 0.926 * (1 + (p + S)) := by
    intro P T U h1 h2 h3 h4 h5
    have h6 := mul_le_mul_of_nonneg_left h3 hp
    have h7 := mul_le_mul_of_nonneg_right h1 h4
    have h8 := mul_nonneg (sub_nonneg.mpr h2) (add_nonneg (hS.trans h2) hS)
    linarith only [h1,h2,h5,h6,h7,h8]
  rcases hg with h | h | h | h | h <;>
    exact aux _ _ _ h.1 h.2.1 h.2.2 (by norm_num) (by norm_num)

/-- Das räumliche Moment ist unter allen fünf Gruppenbedingungen
einheitlich und strikt kleiner als 0,926. -/
theorem grouped_obstruction (hB : r.B ≤ 1)
    (hg : grouped r.p (∑ i ∈ r.s, r.a i) (farMass r.s r.near r.a)) :
    r.H < 0.926 := by
  apply lt_of_le_of_lt (r.coarse_cap hB)
  apply (div_lt_iff₀ (add_pos_of_pos_of_nonneg one_pos r.A_nonneg)).mpr
  exact grouped_inequality r.hp (Finset.sum_nonneg r.ha) hg

end Row

/-- Ursprüngliche Variablen. D, X sind die Differenzen am Pivot, p ist
dessen Koeffizient. a und b sind die Beträge der übrigen positiven bzw.
negativen Kopplungen. s, n, near bezeichnen deren Indexmengen bzw. die
Vergleichsmenge innerhalb von s. Die Kegelbedingungen an n sind unnötig. -/
structure Component (ι : Type*) [DecidableEq ι] where
  s : Finset ι
  n : Finset ι
  near : Finset ι
  p : ℝ
  X : ℝ
  D : ℝ
  a : ι → ℝ
  b : ι → ℝ
  d : ι → ℝ
  x : ι → ℝ
  hp : 0 ≤ p
  ha : ∀ i ∈ s, 0 ≤ a i
  hb : ∀ i ∈ n, 0 ≤ b i
  hD : 0 < D
  hd : ∀ i ∈ s, 0 < d i
  hd' : ∀ i ∈ n, 0 < d i
  cone : X ^ 2 ≤ D ^ 2
  others : ∀ i ∈ s, x i ^ 2 ≤ d i ^ 2
  close : ∀ i ∈ s, i ∈ near → d i < D ∧ (X - x i) ^ 2 ≤ (D - d i) ^ 2
  clock : 19 + (p * D ^ 2 + ∑ i ∈ s, a i * d i ^ 2) - (∑ i ∈ n, b i * d i ^ 2) = 0
  mixed : p * D * X + (∑ i ∈ s, a i * d i * x i) - (∑ i ∈ n, b i * d i * x i) = 0

namespace Component
variable (c : Component ι)

theorem speed {X D : ℝ} (hD : 0 < D) (h : X ^ 2 ≤ D ^ 2) :
    (X / D) ^ 2 ≤ 1 := by
  rw [div_pow, div_le_iff₀ (pow_pos hD 2), one_mul]
  exact h

omit [DecidableEq ι] in
theorem sum_quotient (s : Finset ι) (f : ι → ℝ) :
    (∑ i ∈ s, f i) / 19 = ∑ i ∈ s, f i / 19 := by
  rw [div_eq_mul_inv, Finset.sum_mul]
  simp only [div_eq_mul_inv]

omit [DecidableEq ι] in
theorem first_moment (s : Finset ι) (a d x : ι → ℝ) (hd : ∀ i ∈ s, 0 < d i) :
    (∑ i ∈ s, (a i * d i ^ 2 / 19) * (x i / d i)) =
      (∑ i ∈ s, a i * d i * x i) / 19 := by
  rw [sum_quotient]
  apply Finset.sum_congr rfl
  intro i hi
  have hi' := hd i hi
  field_simp

omit [DecidableEq ι] in
theorem second_moment (s : Finset ι) (a d x : ι → ℝ) (hd : ∀ i ∈ s, 0 < d i) :
    (∑ i ∈ s, (a i * d i ^ 2 / 19) * (x i / d i) ^ 2) =
      (∑ i ∈ s, a i * x i ^ 2) / 19 := by
  rw [sum_quotient]
  apply Finset.sum_congr rfl
  intro i hi
  have hi' := hd i hi
  field_simp

def normalized : Row ι where
  s := c.s
  n := c.n
  near := c.near
  p := c.p * c.D ^ 2 / 19
  u := c.X / c.D
  D := c.D
  a := fun i => c.a i * c.d i ^ 2 / 19
  b := fun i => c.b i * c.d i ^ 2 / 19
  d := c.d
  v := fun i => c.x i / c.d i
  hp := div_nonneg (mul_nonneg c.hp (sq_nonneg _)) (by norm_num)
  ha := fun i hi => div_nonneg (mul_nonneg (c.ha i hi) (sq_nonneg _)) (by norm_num)
  hb := fun i hi => div_nonneg (mul_nonneg (c.hb i hi) (sq_nonneg _)) (by norm_num)
  hu := speed c.hD c.cone
  hv := fun i hi => speed (c.hd i hi) (c.others i hi)
  hc := by
    intro i hi hn
    obtain ⟨hlt, hs⟩ := c.close i hi hn
    refine ⟨c.hd i hi, hlt, ?_⟩
    rw [mul_div_cancel₀ _ c.hD.ne', mul_div_cancel₀ _ (c.hd i hi).ne']
    exact hs
  norm := by
    rw [← sum_quotient, ← sum_quotient]
    linarith only [c.clock]
  mixed := by
    rw [first_moment c.n c.b c.d c.x c.hd', first_moment c.s c.a c.d c.x c.hd]
    have ht : c.p * c.D ^ 2 / 19 * (c.X / c.D) = c.p * c.D * c.X / 19 := by
      have hD := c.hD
      field_simp
    rw [ht]
    linarith only [c.mixed]

def space : ℝ := (c.p * c.X ^ 2 + (∑ i ∈ c.s, c.a i * c.x i ^ 2) -
    (∑ i ∈ c.n, c.b i * c.x i ^ 2)) / 19

theorem spatial_moment : c.normalized.H = c.space := by
  simp only [Row.H, normalized, space]
  rw [second_moment c.n c.b c.d c.x c.hd', second_moment c.s c.a c.d c.x c.hd]
  have ht : c.p * c.D ^ 2 / 19 * (c.X / c.D) ^ 2 = c.p * c.X ^ 2 / 19 := by
    have hD := c.hD
    field_simp
  rw [ht]
  ring

theorem no_space (hB : c.normalized.B ≤ 1) (hL : c.normalized.L < 1) :
    c.space < 1 := by
  rw [← c.spatial_moment]
  exact c.normalized.obstruction hB hL

end Component
end
end X6.Frueh
