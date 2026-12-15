-- SPDX-License-Identifier: Apache-2.0
import X6Dynamik.Kette

/-!
# Frühinversion mit Rückwirkung bei 7

Die Alterswerte sind dᵢ = t₇−tᵢ. Die sechs Residuen sind Sollreaktion
minus Zeitstrom innerhalb der abgeschlossenen Vergangenheit von 7.
Die Ausgabemomente Xⱼ = wⱼ (tⱼ−t₇) dürfen bei der Eingabe unbekannt sein.
Die Beweise setzen die angegebenen Schnittkoeffizienten und die stationären
Gleichungen voraus. Sie betreffen die Rekonstruktion auf deren Lösungsraum.
-/
namespace X6Prognose.Frueh
open X6Dynamik.Kette
noncomputable section

/-- Es gibt kein Eingabefeld für eine Grösse an 8, 9 oder 10. -/
structure Data where
  d11 : ℝ
  d12 : ℝ
  d13 : ℝ
  d14 : ℝ
  d16 : ℝ
  d17 : ℝ
  d18 : ℝ
  d19 : ℝ
  d20 : ℝ
  d22 : ℝ
  r7 : ℝ
  r11 : ℝ
  r12 : ℝ
  r13 : ℝ
  r14 : ℝ
  r18 : ℝ

structure Output where
  w8 : ℝ
  w9 : ℝ
  w10 : ℝ
  X8 : ℝ
  X9 : ℝ
  X10 : ℝ

def L (y : Output) (d : ℝ) := -8*(y.X8+d*y.w8)
def A (y : Output) (d : ℝ) := 16*y.X8-8*y.X9 + d*(16*y.w8-8*y.w9)
def B (y : Output) (d : ℝ) :=
  -9*y.X8+16*y.X9-8*y.X10 + d*(-9*y.w8+16*y.w9-8*y.w10)

def sumL (x : Data) (y : Output) := L y x.d11 + L y x.d16 + L y x.d17 + L y x.d20
def sumA (x : Data) (y : Output) := A y x.d12 + A y x.d13
def sumB (x : Data) (y : Output) := B y x.d14 + B y x.d18 + B y x.d19 + B y x.d22

structure Five (x : Data) (y : Output) : Prop where
  h11 : x.r11 = L y x.d11
  h12 : x.r12 = A y x.d12
  h13 : x.r13 = A y x.d13
  h14 : x.r14 = B y x.d14
  h18 : x.r18 = B y x.d18

structure Rows (x : Data) (y : Output) : Prop extends Five x y where
  h7 : -x.r7 = sumL x y + sumA x y + sumB x y

/-- Die drei Summen laufen nur über Quellen vor 8. -/
def incoming8 (x : Data) (y : Output) :=
  y.X8 + sumL x y + 16*((y.X8+x.d12*y.w8)+(y.X8+x.d13*y.w8)) -
   9*((y.X8+x.d14*y.w8)+(y.X8+x.d18*y.w8)+(y.X8+x.d19*y.w8)+(y.X8+x.d22*y.w8))

def incoming9 (x : Data) (y : Output) :=
  -9*y.X9 - 8*((y.X9+x.d12*y.w9)+(y.X9+x.d13*y.w9)) +
   16*((y.X9+x.d14*y.w9)+(y.X9+x.d18*y.w9)+(y.X9+x.d19*y.w9)+(y.X9+x.d22*y.w9))

def incoming10 (x : Data) (y : Output) :=
  16*y.X10 -
   8*((y.X10+x.d14*y.w10)+(y.X10+x.d18*y.w10)+(y.X10+x.d19*y.w10)+(y.X10+x.d22*y.w10))

/-- Die drei inneren Ströme werden nur zur Herleitung der Bilanz benutzt.
J7 enthält bereits die bisherige Stellerkraft, aber noch keine Rückwirkung. -/
structure Ledger (x : Data) (y : Output) (a : Old) (i89 i810 i910 : ℝ) : Prop where
  h7 : a.J7 = y.X8-9*y.X9+16*y.X10-x.r7
  h8 : a.J8 = i89+i810-incoming8 x y
  h9 : a.J9 = i910-i89-incoming9 x y
  h10 : a.J10 = -i810-i910-incoming10 x y

variable {x : Data} {y z : Output} {a : Old} {b : Flux} {s i89 i810 i910 : ℝ}

theorem incoming_total (u : Data) (v : Output) :
    incoming8 u v + incoming9 u v + incoming10 u v =
      v.X8-9*v.X9+16*v.X10 + (sumL u v + sumA u v + sumB u v) := by
  unfold incoming8 incoming9 incoming10 sumA sumB A B
  ring

theorem backreaction (h : Ledger x y a i89 i810 i910) (st : Equations s a b) :
    b.f8 = incoming8 x y + incoming9 x y + incoming10 x y := by
  rw [(telescope st).1,h.h8,h.h9,h.h10]
  ring

/-- Der Beitrag von 7 zu den Ausgangsspalten hebt sich genau auf. -/
theorem seventh (h : Ledger x y a i89 i810 i910) (st : Equations s a b) :
    -x.r7 = sumL x y + sumA x y + sumB x y := by
  have e := backreaction h st
  rw [incoming_total] at e
  linarith only [e,st.t7,h.h7]

def spacing (x : Data) := x.d16+x.d17+x.d20-3*x.d11

structure Regular (x : Data) : Prop where
  ha : x.d12 ≠ x.d13
  hb : x.d14 ≠ x.d18
  hd : spacing x ≠ 0

def fit (d e r s : ℝ) : ℝ × ℝ :=
  let m := (r-s)/(d-e)
  (r-d*m,m)

def fitA (x : Data) := fit x.d12 x.d13 x.r12 x.r13
def fitB (x : Data) := fit x.d14 x.d18 x.r14 x.r18
def extendB (x : Data) (d : ℝ) := (fitB x).1 + d*(fitB x).2

/-- Die Summe der vier L-Ströme aus den sechs bekannten Resten. -/
def recoverL (x : Data) :=
  -x.r7 - (x.r12+x.r13) - (x.r14+x.r18+extendB x x.d19+extendB x x.d22)

def firstWeight (x : Data) := (4*x.r11-recoverL x)/(8*spacing x)

def read (x : Data) : Output :=
  let p := fitA x
  let q := fitB x
  let w := firstWeight x
  let u := -x.r11/8 - x.d11*w
  ⟨w, 2*w-p.2/8, (23*w-2*p.2-q.2)/8, u,
      2*u-p.1/8, (23*u-2*p.1-q.1)/8⟩

theorem affine {d e r s p m : ℝ} (hne : d ≠ e)
    (hr : r = p+d*m) (hs : s = p+e*m) : fit d e r s = (p,m) := by
  have he : (r-s)/(d-e) = m := by
    rw [div_eq_iff (sub_ne_zero.mpr hne),hr,hs]
    ring
  simp only [fit, he]
  rw [hr,add_sub_cancel_right]

theorem fitA_exact (h : Five x y) (ha : x.d12 ≠ x.d13) :
    fitA x = (16*y.X8-8*y.X9,16*y.w8-8*y.w9) :=
  affine ha h.h12 h.h13

theorem fitB_exact (h : Five x y) (hb : x.d14 ≠ x.d18) :
    fitB x = (-9*y.X8+16*y.X9-8*y.X10,-9*y.w8+16*y.w9-8*y.w10) :=
  affine hb h.h14 h.h18

theorem extend_exact (h : Five x y) (hb : x.d14 ≠ x.d18) (d : ℝ) :
    extendB x d = B y d := by
  rw [extendB,fitB_exact h hb]
  rfl

theorem recover_exact (h : Rows x y) (hb : x.d14 ≠ x.d18) :
    recoverL x = sumL x y := by
  rw [recoverL,h.h7,h.h12,h.h13,h.h14,h.h18,
    extend_exact h.toFive hb,extend_exact h.toFive hb]
  unfold sumA sumB
  ring

theorem numerator (h : Rows x y) (hb : x.d14 ≠ x.d18) :
    4*x.r11-recoverL x = 8*spacing x*y.w8 := by
  rw [recover_exact h hb,h.h11]
  unfold sumL L spacing
  ring

/-- Jede nichtnegative Fortsetzung braucht einen nichtnegativen Zähler. -/
theorem obstruction (five : Five x y) (h : Ledger x y a i89 i810 i910)
    (st : Equations s a b) (hb : x.d14 ≠ x.d18) (hd : 0 ≤ spacing x)
    (hn : 4*x.r11-recoverL x < 0) : y.w8 < 0 := by
  rw [numerator (y := y) ⟨five,seventh h st⟩ hb] at hn
  exact lt_of_not_ge fun hw => (not_le.mpr hn) (mul_nonneg (mul_nonneg (by norm_num) hd) hw)

/-- Falls allein die sechste Bilanz um λ verschoben wird, folgt eine
untere Schranke für die fehlende Reaktion, unabhängig von κ und m. -/
theorem correction (five : Five x y) {δ ε : ℝ}
    (extra : -(x.r7+δ) = sumL x y + sumA x y + sumB x y)
    (hb : x.d14 ≠ x.d18) (hd : 0 ≤ spacing x) (hw : 0 ≤ y.w8)
    (hn : 4*x.r11-recoverL x < -ε) : ε < δ := by
  have r : Rows {x with r7 := x.r7+δ} y :=
    ⟨⟨five.h11,five.h12,five.h13,five.h14,five.h18⟩,extra⟩
  have e : 4*x.r11 - recoverL x + δ = 8*spacing x*y.w8 := by
    have step : 4*x.r11-recoverL {x with r7 := x.r7+δ} = 8*spacing x*y.w8 :=
      numerator r hb
    rw [← step]
    simp only [recoverL, extendB, fitB]
    ring
  linarith only [hn,e,mul_nonneg (mul_nonneg (show (0:ℝ) ≤ 8 by norm_num) hd) hw]

theorem weight_exact (h : Rows x y) (hb : x.d14 ≠ x.d18) (hd : spacing x ≠ 0) :
    firstWeight x = y.w8 := by
  rw [firstWeight,numerator h hb]
  exact mul_div_cancel_left₀ _ (mul_ne_zero (by norm_num) hd)

/-- Für die Gewichte und Momente wird durch kein Gewicht geteilt. -/
theorem exact_read (h : Rows x y) (reg : Regular x) : read x = y := by
  have hu : -x.r11/8 - x.d11*y.w8 = y.X8 := by
    rw [h.h11,L]
    ring
  simp only [read,fitA_exact h.toFive reg.ha,fitB_exact h.toFive reg.hb,
    weight_exact h reg.hb reg.hd,hu]
  cases y
  congr 1 <;> ring

theorem from_stationarity (five : Five x y) (h : Ledger x y a i89 i810 i910)
    (st : Equations s a b) (reg : Regular x) : read x = y :=
  exact_read ⟨five,seventh h st⟩ reg

theorem unique (hy : Rows x y) (hz : Rows x z) (reg : Regular x) : y = z :=
  (exact_read hy reg).symm.trans (exact_read hz reg)

/-- Drei zusätzliche Divisionen liefern die Uhrabstände bei Gewichten ungleich null. -/
def times (x : Data) : ℝ × ℝ × ℝ :=
  let o := read x
  (o.X8/o.w8,o.X9/o.w9,o.X10/o.w10)

theorem times_exact {w8 w9 w10 t8 t9 t10 : ℝ}
    (h : Rows x ⟨w8,w9,w10,w8*t8,w9*t9,w10*t10⟩) (reg : Regular x)
    (h8 : w8 ≠ 0) (h9 : w9 ≠ 0) (h10 : w10 ≠ 0) :
    times x = (t8,t9,t10) := by
  simp only [times,exact_read h reg,mul_div_cancel_left₀ _ h8,
    mul_div_cancel_left₀ _ h9,mul_div_cancel_left₀ _ h10]

/-- Ist die Abstandskombination null, bleibt in diesen sechs Zeilen eine
freie Richtung. Dies behauptet keine zweite vollständige stationäre Lösung. -/
def move (x : Data) (y : Output) (δ : ℝ) : Output :=
  let e := -(x.d11)*δ
  ⟨y.w8+δ,y.w9+2*δ,y.w10+23/8*δ,y.X8+e,y.X9+2*e,y.X10+23/8*e⟩

theorem singular (h : Rows x y) (hz : spacing x = 0) (δ : ℝ) :
    Rows x (move x y δ) := by
  constructor
  · constructor
    · rw [h.h11]
      unfold L move
      dsimp only
      ring
    · rw [h.h12]
      unfold A move
      dsimp only
      ring
    · rw [h.h13]
      unfold A move
      dsimp only
      ring
    · rw [h.h14]
      unfold B move
      dsimp only
      ring
    · rw [h.h18]
      unfold B move
      dsimp only
      ring
  · rw [h.h7]
    unfold sumL sumA sumB L A B move
    dsimp only
    unfold spacing at hz
    linarith only [congrArg (fun t => t*δ) hz]

theorem ambiguous (h : Rows x y) (hz : spacing x = 0) :
    ∃ v : Output, Rows x v ∧ v.w8 ≠ y.w8 := by
  refine ⟨move x y 1,singular h hz 1,?_⟩
  change y.w8+1 ≠ y.w8
  linarith

end
end X6Prognose.Frueh
