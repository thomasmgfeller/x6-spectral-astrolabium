-- SPDX-License-Identifier: Apache-2.0
import X6Dynamik.Glied

/-!
# Gemeinsame Variation der drei Randglieder

Der Skalar bei 7 ist auf a₀ festgelegt. Seine Variation ist null.
Die feste äussere Steigung b₀ liefert am freien Ende den Impuls P11 = k m b₀.
Die Zeit bei 7 wird dagegen frei variiert. Der Massstab s bleibt fest.
Die alten Gradienten J und A enthalten nur die Beiträge ausserhalb der
drei neuen Glieder. Weitere Variablen sind in diesem Test festgehalten.
-/
namespace X6Dynamik.Kette
open X6Dynamik.Glied
noncomputable section

structure Point where
  t7 : ℝ
  t8 : ℝ
  t9 : ℝ
  t10 : ℝ
  w8 : ℝ
  w9 : ℝ
  w10 : ℝ
  q8 : ℝ
  q9 : ℝ
  q10 : ℝ

structure Old where
  J7 : ℝ
  J8 : ℝ
  J9 : ℝ
  J10 : ℝ
  A8 : ℝ
  A9 : ℝ
  A10 : ℝ

structure Flux where
  f8 : ℝ
  f9 : ℝ
  f10 : ℝ
  g8 : ℝ
  g9 : ℝ
  g10 : ℝ
  P8 : ℝ
  P9 : ℝ
  P10 : ℝ
  P11 : ℝ

def flux (k m s a₀ b₀ : ℝ) (x : Point) : Flux :=
  ⟨force k x.q8 (x.t8-x.t7-1), force k x.q9 (x.t9-x.t8-1),
   force k x.q10 (x.t10-x.t9-1), force k x.q8 (x.w8/s-1),
   force k x.q9 (x.w9/s-1), force k x.q10 (x.w10/s-1),
   momentum k m x.q8 a₀, momentum k m x.q9 x.q8, momentum k m x.q10 x.q9, k*m*b₀⟩

def link (k m s q p t u w : ℝ) : ℝ := cell k m q p (t-u-1) (w/s-1)

def chain (k m s a₀ b₀ : ℝ) (x : Point) : ℝ :=
  link k m s x.q8 a₀ x.t8 x.t7 x.w8 +
  link k m s x.q9 x.q8 x.t9 x.t8 x.w9 +
  link k m s x.q10 x.q9 x.t10 x.t9 x.w10 - k*m*b₀*x.q10

def base (a : Old) (v : Point) : ℝ :=
  a.J7*v.t7 + a.J8*v.t8 + a.J9*v.t9 + a.J10*v.t10 +
  a.A8*v.w8 + a.A9*v.w9 + a.A10*v.w10

def line (s P f g dq dp dt du dw : ℝ) : ℝ :=
  P*(dq-dp) - f*(dq-(dt-du)) - g*(dq-dw/s)

def combined (s : ℝ) (a : Old) (b : Flux) (v : Point) : ℝ :=
  base a v +
  (line s b.P8 b.f8 b.g8 v.q8 0 v.t8 v.t7 v.w8 +
   line s b.P9 b.f9 b.g9 v.q9 v.q8 v.t9 v.t8 v.w9 +
   line s b.P10 b.f10 b.g10 v.q10 v.q9 v.t10 v.t9 v.w10 - b.P11*v.q10)

def ordered (s : ℝ) (a : Old) (b : Flux) (v : Point) : ℝ :=
  (a.J7-b.f8)*v.t7 + (a.J8+b.f8-b.f9)*v.t8 +
  (a.J9+b.f9-b.f10)*v.t9 + (a.J10+b.f10)*v.t10 +
  (a.A8+b.g8/s)*v.w8 + (a.A9+b.g9/s)*v.w9 + (a.A10+b.g10/s)*v.w10 +
  (b.P8-b.P9-b.f8-b.g8)*v.q8 + (b.P9-b.P10-b.f9-b.g9)*v.q9 +
  (b.P10-b.P11-b.f10-b.g10)*v.q10

theorem regroup (s : ℝ) (a : Old) (b : Flux) (v : Point) :
    combined s a b v = ordered s a b v := by
  unfold combined base line ordered
  ring

theorem link_variation (k m s : ℝ) {q p t u w : ℝ → ℝ} {z dq dp dt du dw : ℝ}
    (hq : HasDerivAt q dq z) (hp : HasDerivAt p dp z) (ht : HasDerivAt t dt z)
    (hu : HasDerivAt u du z) (hw : HasDerivAt w dw z) :
    HasDerivAt (fun y => link k m s (q y) (p y) (t y) (u y) (w y))
      (line s (momentum k m (q z) (p z)) (force k (q z) (t z-u z-1))
        (force k (q z) (w z/s-1)) dq dp dt du dw) z := by
  have h := Glied.variation k m hq hp ((ht.fun_sub hu).sub_const 1)
    ((hw.div_const s).sub_const 1)
  convert h using 1
  unfold line momentum force
  ring

/-- Die zehn Richtungswerte sind die Komponenten der Ableitung einer Kurve. -/
structure Tangent (x : ℝ → Point) (v : Point) (z : ℝ) : Prop where
  t7 : HasDerivAt (fun y => (x y).t7) v.t7 z
  t8 : HasDerivAt (fun y => (x y).t8) v.t8 z
  t9 : HasDerivAt (fun y => (x y).t9) v.t9 z
  t10 : HasDerivAt (fun y => (x y).t10) v.t10 z
  w8 : HasDerivAt (fun y => (x y).w8) v.w8 z
  w9 : HasDerivAt (fun y => (x y).w9) v.w9 z
  w10 : HasDerivAt (fun y => (x y).w10) v.w10 z
  q8 : HasDerivAt (fun y => (x y).q8) v.q8 z
  q9 : HasDerivAt (fun y => (x y).q9) v.q9 z
  q10 : HasDerivAt (fun y => (x y).q10) v.q10 z

theorem variation (k m s a₀ b₀ : ℝ) {z : ℝ} {x : ℝ → Point} {v : Point}
    {I : ℝ → ℝ} {a : Old} (h : Tangent x v z) (hi : HasDerivAt I (base a v) z) :
    HasDerivAt (fun y => I y + chain k m s a₀ b₀ (x y))
      (ordered s a (flux k m s a₀ b₀ (x z)) v) z := by
  rw [← regroup]
  have h8 := link_variation k m s h.q8 (hasDerivAt_const z a₀) h.t8 h.t7 h.w8
  have h9 := link_variation k m s h.q9 h.q8 h.t9 h.t8 h.w9
  have h10 := link_variation k m s h.q10 h.q9 h.t10 h.t9 h.w10
  exact hi.fun_add (((h8.fun_add h9).fun_add h10).fun_sub (h.q10.const_mul (k*m*b₀)))

/-- Die letzte Impulsgleichung folgt aus dem freien Endwert q10. -/
structure Equations (s : ℝ) (a : Old) (b : Flux) : Prop where
  t7 : a.J7-b.f8 = 0
  t8 : a.J8+b.f8-b.f9 = 0
  t9 : a.J9+b.f9-b.f10 = 0
  t10 : a.J10+b.f10 = 0
  w8 : a.A8+b.g8/s = 0
  w9 : a.A9+b.g9/s = 0
  w10 : a.A10+b.g10/s = 0
  q8 : b.P8-b.P9-b.f8-b.g8 = 0
  q9 : b.P9-b.P10-b.f9-b.g9 = 0
  q10 : b.P10-b.P11-b.f10-b.g10 = 0

theorem stationary_iff (s : ℝ) (a : Old) (b : Flux) :
    (∀ v : Point, combined s a b v = 0) ↔ Equations s a b := by
  simp only [regroup]
  constructor
  · intro h
    constructor
    · simpa [ordered] using h ⟨1,0,0,0,0,0,0,0,0,0⟩
    · simpa [ordered] using h ⟨0,1,0,0,0,0,0,0,0,0⟩
    · simpa [ordered] using h ⟨0,0,1,0,0,0,0,0,0,0⟩
    · simpa [ordered] using h ⟨0,0,0,1,0,0,0,0,0,0⟩
    · simpa [ordered] using h ⟨0,0,0,0,1,0,0,0,0,0⟩
    · simpa [ordered] using h ⟨0,0,0,0,0,1,0,0,0,0⟩
    · simpa [ordered] using h ⟨0,0,0,0,0,0,1,0,0,0⟩
    · simpa [ordered] using h ⟨0,0,0,0,0,0,0,1,0,0⟩
    · simpa [ordered] using h ⟨0,0,0,0,0,0,0,0,1,0⟩
    · simpa [ordered] using h ⟨0,0,0,0,0,0,0,0,0,1⟩
  · intro h v
    simp only [ordered, h.t7, h.t8, h.t9, h.t10, h.w8, h.w9, h.w10, h.q8, h.q9,
      h.q10, zero_mul, add_zero]

variable {s : ℝ} {a : Old} {b : Flux}

theorem telescope (h : Equations s a b) :
    b.f8 = -(a.J8+a.J9+a.J10) ∧ b.f9 = -(a.J9+a.J10) ∧ b.f10 = -a.J10 ∧
    a.J7 = b.f8 ∧ b.P8-b.P11 = b.f8+b.f9+b.f10+b.g8+b.g9+b.g10 := by
  refine ⟨?_, ?_, ?_, sub_eq_zero.mp h.t7, ?_⟩
  · linarith only [h.t8, h.t9, h.t10]
  · linarith only [h.t9, h.t10]
  · linarith only [h.t10]
  · linarith only [h.q8, h.q9, h.q10]

theorem weights (hs : 0 < s) (h : Equations s a b) :
    b.g8 = -s*a.A8 ∧ b.g9 = -s*a.A9 ∧ b.g10 = -s*a.A10 := by
  have aux (A g : ℝ) (h₀ : A + g/s = 0) : g = -s*A := by
    have h₁ : g/s = -A := by linarith only [h₀]
    rw [(div_eq_iff hs.ne').mp h₁]
    ring
  exact ⟨aux _ _ h.w8, aux _ _ h.w9, aux _ _ h.w10⟩

theorem entrance (hs : 0 < s) (h : Equations s a b) :
    a.J7+a.J8+a.J9+a.J10 = 0 ∧
    b.P8-b.P11 = -(a.J8+2*a.J9+3*a.J10) - s*(a.A8+a.A9+a.A10) := by
  obtain ⟨f8,f9,f10,j,p⟩ := telescope h
  obtain ⟨g8,g9,g10⟩ := weights hs h
  constructor
  · linarith only [j,f8]
  · rw [p,f8,f9,f10,g8,g9,g10]
    ring

end
end X6Dynamik.Kette
