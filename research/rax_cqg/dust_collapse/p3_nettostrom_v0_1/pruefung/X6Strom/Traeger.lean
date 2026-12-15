-- SPDX-License-Identifier: Apache-2.0
import Mathlib.Analysis.Calculus.Deriv.Add
import Mathlib.Analysis.Calculus.Deriv.Comp
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Analysis.Calculus.Deriv.Pow
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
# Nettostrom und zusätzliche Trägeruhr

J₇ enthält die bisherige Stellerreaktion. Der Zusatz zur Wirkung ist das
Negative der Energie. Eine positive Steigung der Energie in ℓ = t₇−t₀
erzeugt deshalb bei 7 die Reaktion −δ und bei 0 die Reaktion +δ.
Die Umkehrung einer einzelnen Bilanz legt noch kein Materialgesetz fest.
-/
namespace X6Strom.Traeger
noncomputable section

def needed (J7 J8 J9 J10 : ℝ) := J7+J8+J9+J10

variable {J7 J8 J9 J10 f8 δ ε ℓ K t0 t7 u a b : ℝ}

/-- Notwendiger Zusatz, wenn die drei bisherigen Ausgangsgleichungen gelten. -/
theorem required (hf : f8 = -(J8+J9+J10)) :
    J7-f8-δ = 0 ↔ δ = needed J7 J8 J9 J10 := by
  unfold needed
  constructor <;> intro h <;> linarith only [hf,h]

theorem reference (hj : J7 = 0) (hf : f8 = -(J8+J9+J10))
    (h : J7-f8-δ = 0) : δ = -f8 ∧ δ = J8+J9+J10 := by
  constructor <;> linarith only [hj,hf,h]

/-- U ist der von 7 kommende Beitrag zur Hauptkette. Die übrigen Quellen
werden zu R zusammengefasst. Das Vorzeichen entspricht der Korrektur in #537. -/
theorem sixth {U R r7 : ℝ} (hj : J7 = U-r7) (hf : f8 = U+R) :
    J7-f8-δ = 0 ↔ -(r7+δ) = R := by
  constructor <;> intro h <;> linarith only [hj,hf,h]

/-- Die Form 8D w₈ = B+δ ist das Resultat der Zeilenelimination aus #537.
Hier ist B der unverschobene Zähler. -/
theorem threshold {D w B : ℝ} (hd : 0 ≤ D) (hw : 0 ≤ w)
    (he : 8*D*w = B+δ) (hb : B < -ε) : ε < δ := by
  linarith only [he,hb,mul_nonneg hd hw]

/-- Die Ableitung der Zusatzwirkung in Richtung einer gemeinsamen Verschiebung
ist die Summe aller Zeitreaktionen. Freie stationäre innere Uhren tragen
nichts bei. Die äusseren Reaktionen summieren sich daher ebenfalls zu null. -/
theorem free_sum {ι κ : Type*} (V : Finset ι) (W : Finset κ)
    (S : (ι → ℝ) → (κ → ℝ) → ℝ) (t F : ι → ℝ) (v G : κ → ℝ)
    (hs : ∀ h : ℝ, S (fun i => t i+h) (fun j => v j+h) = S t v)
    (hd : HasDerivAt (fun h => S (fun i => t i+h) (fun j => v j+h))
      ((∑ i ∈ V, F i) + ∑ j ∈ W, G j) 0)
    (hg : ∀ j ∈ W, G j = 0) : ∑ i ∈ V, F i = 0 := by
  have e : (fun h => S (fun i => t i+h) (fun j => v j+h)) = fun _ : ℝ => S t v :=
    funext hs
  rw [e,Finset.sum_eq_zero hg,add_zero] at hd
  exact hd.unique (hasDerivAt_const (0 : ℝ) (S t v))

/-- Beliebige Zusatzreaktionen auf der Kette mit Summe null können eine
von null verschiedene Differenz der alten Gesamtbilanz nicht ausgleichen. -/
theorem free_chain {g7 g8 g9 g10 : ℝ} (h : g7+g8+g9+g10 = 0)
    (h7 : J7+g7 = 0) (h8 : J8+g8 = 0) (h9 : J9+g9 = 0) (h10 : J10+g10 = 0) :
    needed J7 J8 J9 J10 = 0 := by
  unfold needed
  linarith only [h,h7,h8,h9,h10]

/-- Eine Energie V des Abstands liefert ein entgegengesetztes Kraftpaar. -/
theorem pair {V : ℝ → ℝ} (h : HasDerivAt V δ (t7-t0)) (v0 v7 : ℝ) :
    HasDerivAt (fun s => -V ((t7+s*v7)-(t0+s*v0))) (δ*v0-δ*v7) 0 := by
  have g := hasDerivAt_id' (0 : ℝ)
  have l := ((g.mul_const v7).const_add t7).fun_sub ((g.mul_const v0).const_add t0)
  have hv : HasDerivAt V δ ((t7+0*v7)-(t0+0*v0)) := by simpa using h
  convert (hv.comp 0 l).neg using 1
  ring

theorem shift (V : ℝ → ℝ) (s : ℝ) :
    -V ((t7+s)-(t0+s)) = -V (t7-t0) := by rw [add_sub_add_right_eq_sub]

/-- Wird auch die Ankeruhr bei 0 freigegeben, muss die Gegenkraft dort
durch die restliche Dynamik kompensiert werden. -/
theorem anchor {J0 : ℝ} (h : J0+δ = 0) (hp : 0 < δ) : J0 < 0 := by
  linarith only [h,hp]

/-- Monotonie und Nullreaktion bei sieben schliessen einen positiven
Strom unterhalb von sieben in der gewählten Orientierung aus. -/
theorem passive {law : ℝ → ℝ} (hm : Monotone law) (h7 : law 7 = 0)
    (hl : ℓ ≤ 7) : law ℓ ≤ 0 := (hm hl).trans_eq h7

theorem no_passive {law : ℝ → ℝ} (hm : Monotone law) (h7 : law 7 = 0)
    (hl : ℓ < 7) (hp : 0 < δ) : law ℓ ≠ δ :=
  ne_of_lt (lt_of_le_of_lt (passive hm h7 hl.le) hp)

/-- Zwei elastische Glieder mit der inneren Uhr u. -/
def energy (K a b t0 t7 u : ℝ) :=
  K/2 * ((t7-u-a)^2 + (u-t0-b)^2)

def centre (a b t0 t7 : ℝ) := (t7+t0-a+b)/2
def reduced (K a b ℓ : ℝ) := K/4*(ℓ-a-b)^2
def current (K a b ℓ : ℝ) := K/2*(ℓ-a-b)

theorem joint_shift (s : ℝ) :
    energy K a b (t0+s) (t7+s) (u+s) = energy K a b t0 t7 u := by
  simp only [energy,add_sub_add_right_eq_sub]

theorem decomposition :
    energy K a b t0 t7 u = reduced K a b (t7-t0) + K*(u-centre a b t0 t7)^2 := by
  unfold energy reduced centre
  ring

theorem minimum (hk : 0 < K) :
    reduced K a b (t7-t0) ≤ energy K a b t0 t7 u ∧
    (energy K a b t0 t7 u = reduced K a b (t7-t0) ↔ u = centre a b t0 t7) := by
  rw [decomposition]
  constructor
  · exact le_add_of_nonneg_right (mul_nonneg hk.le (sq_nonneg _))
  · rw [add_eq_left,mul_eq_zero,or_iff_right hk.ne',sq_eq_zero_iff,sub_eq_zero]

theorem inner_derivative : HasDerivAt (energy K a b t0 t7)
    (2*K*(u-centre a b t0 t7)) u := by
  have e : energy K a b t0 t7 = fun z =>
      reduced K a b (t7-t0)+K*(z-centre a b t0 t7)^2 := funext fun _ => decomposition
  rw [e]
  convert ((((hasDerivAt_id' u).sub_const (centre a b t0 t7)).fun_pow 2).const_mul K).const_add
    (reduced K a b (t7-t0)) using 1
  norm_num
  ring

theorem stationary (hk : 0 < K) :
    HasDerivAt (energy K a b t0 t7) 0 u ↔ u = centre a b t0 t7 := by
  have d := inner_derivative (K := K) (a := a) (b := b) (t0 := t0) (t7 := t7) (u := u)
  constructor
  · intro h
    exact sub_eq_zero.mp ((mul_eq_zero.mp (d.unique h)).resolve_left
      (mul_ne_zero (by norm_num) hk.ne'))
  · intro h
    rwa [show u-centre a b t0 t7 = 0 from sub_eq_zero.mpr h, mul_zero] at d

theorem reduced_derivative :
    HasDerivAt (reduced K a b) (current K a b ℓ) ℓ := by
  unfold reduced current
  convert (((((hasDerivAt_id' ℓ).sub_const a).sub_const b).fun_pow 2).const_mul (K/4)) using 1
  norm_num
  ring

theorem reaction (v0 v7 : ℝ) :
    HasDerivAt (fun s => -reduced K a b ((t7+s*v7)-(t0+s*v0)))
      (current K a b (t7-t0)*v0-current K a b (t7-t0)*v7) 0 :=
  pair reduced_derivative v0 v7

/-- Auch vor dem Eliminieren fällt die Variation der freien Hilfsuhr
am stationären Wert heraus. Das gilt für jede Wahl ihrer Geschwindigkeit. -/
theorem full_reaction (v0 v7 vu : ℝ) :
    HasDerivAt (fun s => -energy K a b (t0+s*v0) (t7+s*v7) (centre a b t0 t7+s*vu))
      (current K a b (t7-t0)*v0-current K a b (t7-t0)*v7) 0 := by
  have d := hasDerivAt_id' (0 : ℝ)
  have p := (d.mul_const v0).const_add t0
  have q := (d.mul_const v7).const_add t7
  have z := (d.mul_const vu).const_add (centre a b t0 t7)
  have h := (((((q.fun_sub z).sub_const a).fun_pow 2).fun_add
    (((z.fun_sub p).sub_const b).fun_pow 2)).const_mul (K/2)).neg
  unfold energy current
  convert h using 1
  unfold centre
  norm_num
  ring

theorem stored (hk : 0 < K) (hc : current K a b ℓ = δ) :
    reduced K a b ℓ = δ^2/K := by
  rw [← hc,eq_div_iff hk.ne']
  unfold current reduced
  ring

theorem energy_floor (hk : 0 < K) (hc : current K a b ℓ = δ)
    (he : 0 ≤ ε) (h : ε < δ) : ε^2/K < reduced K a b ℓ := by
  rw [stored hk hc]
  exact div_lt_div_of_pos_right (pow_lt_pow_left₀ h he (by decide)) hk

theorem generates (hf : f8 = -(J8+J9+J10)) :
    J7-f8-current K a b ℓ = 0 ↔ current K a b ℓ = needed J7 J8 J9 J10 :=
  required hf

theorem monotone (hk : 0 < K) : Monotone (current K a b) := by
  intro x y h
  exact mul_le_mul_of_nonneg_left (show x-a-b ≤ y-a-b by linarith only [h])
    (by linarith only [hk])

/-- Die Summe der Ruhelängen ist bei fester Steifigkeit eindeutig festgelegt. -/
theorem preload (hk : 0 < K) : current K a b ℓ = δ ↔ a+b = ℓ-2*δ/K := by
  unfold current
  have eq : a+b = ℓ-2*δ/K ↔ ℓ-(a+b) = 2*δ/K := by
    constructor <;> intro h <;> linarith only [h]
  rw [eq,eq_div_iff hk.ne']
  constructor <;> intro h <;> linarith only [h]

theorem bias (hk : 0 < K) (hc : current K a b ℓ = δ) :
    7-(a+b) = 7-ℓ+2*δ/K := by
  rw [(preload hk).mp hc]
  ring

theorem necessary_bias (hk : 0 < K) (hc : current K a b ℓ = δ) (h : ε < δ) :
    7-ℓ+2*ε/K < 7-(a+b) := by
  rw [bias hk hc]
  exact add_lt_add_left (div_lt_div_of_pos_right (by linarith only [h]) hk) _

theorem indistinguishable (K a b h : ℝ) :
    current K (a+h) (b-h) = current K a b := by
  funext t
  unfold current
  ring

theorem feasible (hk : 0 < K) :
    (∃ a b : ℝ, 0 < a ∧ 0 < b ∧ current K a b ℓ = δ) ↔ 2*δ < K*ℓ := by
  constructor
  · rintro ⟨p,q,hp,hq,e⟩
    have hs : 2*δ/K < ℓ := by linarith only [hp,hq,(preload hk).mp e]
    rw [div_lt_iff₀ hk,mul_comm ℓ K] at hs
    exact hs
  · intro h
    have hl : 0 < ℓ-2*δ/K := sub_pos.mpr ((div_lt_iff₀ hk).mpr (by linarith only [h]))
    exact ⟨_,_,half_pos hl,half_pos hl,(preload hk).mpr (by ring)⟩

theorem ordered (hk : 0 < K) (ha : 0 < a) (hb : 0 < b)
    (hp : 0 < current K a b (t7-t0)) :
    t0 < centre a b t0 t7 ∧ centre a b t0 t7 < t7 := by
  have h : 0 < t7-t0-a-b := pos_of_mul_pos_right hp (by linarith only [hk])
  unfold centre
  constructor <;> linarith only [h,ha,hb]

/-- Ein zweiter Zustand prüft eine ohne Anpassung übertragene Steifigkeit. -/
theorem transfer (x y : ℝ) :
    current K a b y-current K a b x = K/2*(y-x) := by
  unfold current
  ring

theorem identify {x y : ℝ} (hne : y ≠ x) :
    2*(current K a b y-current K a b x)/(y-x) = K := by
  rw [transfer,div_eq_iff (sub_ne_zero.mpr hne)]
  ring

end
end X6Strom.Traeger
