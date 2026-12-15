-- SPDX-License-Identifier: Apache-2.0
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/-!
# Zwei Raumspalten an 23 bzw. 24

Die 11 aktiven Vorgänger tragen ihre ursprünglichen Ereignisnummern.
C und K sind die konkreten Bilinearformen von §4.1. Die beiden
Quadratzerlegungen werden als Polynomidentitäten über ℝ nachgerechnet.
Die benötigten Dual- und Budgetzertifikate folgen anschliessend
aus den expliziten Zeitboxen durch Summen von Quadraten. Die letzte
Aussage no_two_robust benötigt keine externen Spektralannahmen.
-/

noncomputable section
namespace X6.Traegheit

abbrev Vec := ℕ → ℝ

/-- Koeffizienten der X6-Gewichtsgleichung an den späten Stellen. -/
def C (x y : Vec) : ℝ :=
  -8*x 3*y 3 + x 4*y 4 + x 5*y 5 + x 6*y 6 - 8*x 15*y 15 +
  16*x 16*y 16 + 16*x 17*y 17 - 9*x 19*y 19 + 16*x 20*y 20 +
  x 21*y 21 - 9*x 22*y 22

/-- Hilfsform auf neun Vergleichen. Das Ziel hat die Ortskoordinate null. -/
def K (x y : Vec) : ℝ :=
  2*(x 3-x 4)*(y 3-y 4) + 2*(x 3-x 5)*(y 3-y 5) +
  2*(x 3-x 6)*(y 3-y 6) + 32/5*(x 16-x 19)*(y 16-y 19) +
  15*(x 17-x 22)*(y 17-y 22) + 15*(x 20-x 22)*(y 20-y 22) +
  24*(x 19-x 21)*(y 19-y 21) + 66*(x 22-x 21)*(y 22-y 21) +
  4*x 21*y 21

def A (l : ℝ) (x y : Vec) := K x y - l * C x y
def mix (a b : ℝ) (x y : Vec) : Vec := fun i => a * x i + b * y i

/-- Die Koordinaten der einzigen negativen Diagonalstelle für 9/25
sowie der zwei negativen Diagonalstellen für 7/10. -/
def p (x : Vec) : ℝ := x 19 + 200/253*x 21
def u (x : Vec) : ℝ := x 16 + 4/3*x 19
def v (x : Vec) : ℝ := x 22

set_option maxHeartbeats 2000000 in
theorem ldl_low (x : Vec) :
    A (9/25) x x + 759/25*(p x)^2 =
      222/25*(x 3 - 25/111*(x 4 + x 5 + x 6))^2 +
      3301/2775*(x 4 - 1250/3301*(x 5 + x 6))^2 +
      84091/82525*(x 5 - 1250/2051*x 6)^2 + 32841/51275*(x 6)^2 +
      72/25*(x 15)^2 + 16/25*(x 16 - 10*x 19)^2 +
      231/25*(x 17 - 125/77*x 22)^2 + 231/25*(x 20 - 125/77*x 22)^2 +
      712273/6325*(x 21 - 417450/712273*x 22)^2 +
      16257880851/1371125525*(x 22)^2 := by
  unfold A K C p
  ring

set_option maxHeartbeats 2000000 in
theorem ldl_high (x : Vec) :
    A (7/10) x x + 24/5*(u x)^2 + 4859931501/69241130*(v x)^2 =
      58/5*(x 3 - 5/29*(x 4 + x 5 + x 6))^2 +
      277/290*(x 4 - 100/277*(x 5 + x 6))^2 +
      2301/2770*(x 5 - 100/177*x 6)^2 + 1001/1770*(x 6)^2 +
      28/5*(x 15)^2 +
      19/5*(x 17 - 75/19*x 22)^2 + 19/5*(x 20 - 75/19*x 22)^2 +
      1357/30*(x 19 - 720/1357*x 21)^2 +
      1093281/13570*(x 21 - 298540/364427*x 22)^2 := by
  unfold A K C u v
  ring

theorem low_kernel {x : Vec} (h : p x = 0) : 0 ≤ A (9/25) x x := by
  have e := ldl_low x
  rw [h, zero_pow (by decide : 2 ≠ 0), mul_zero, add_zero] at e
  rw [e]
  positivity

theorem high_kernel {x : Vec} (h : u x = 0) (k : v x = 0) :
    0 ≤ A (7/10) x x := by
  have e := ldl_high x
  rw [h, k, zero_pow (by decide : 2 ≠ 0), mul_zero, add_zero, mul_zero, add_zero] at e
  rw [e]
  positivity

set_option maxHeartbeats 2000000 in
theorem K_mix (a b : ℝ) (x y : Vec) :
    K (mix a b x y) (mix a b x y) =
      a^2 * K x x + 2*a*b * K x y + b^2 * K y y := by
  unfold K mix
  ring

set_option maxHeartbeats 1000000 in
theorem C_mix (a b : ℝ) (x y : Vec) :
    C (mix a b x y) (mix a b x y) =
      a^2 * C x x + 2*a*b * C x y + b^2 * C y y := by
  unfold C mix
  ring

set_option maxHeartbeats 1000000 in
theorem C_right (a b : ℝ) (d x y : Vec) :
    C d (mix a b x y) = a * C d x + b * C d y := by
  unfold C mix
  ring

theorem A_mix (l a b : ℝ) (x y : Vec) :
    A l (mix a b x y) (mix a b x y) =
      a^2 * A l x x + 2*a*b * A l x y + b^2 * A l y y := by
  unfold A
  rw [K_mix, C_mix]
  ring

/-- Das duale Zertifikat lässt sich durch z = (K - l C)⁻¹ C d belegen.
Die strikte Negativität ist die im Intervallprogramm geprüfte Bedingung. -/
def Dual (l : ℝ) (d z : Vec) : Prop :=
  (∀ w : Vec, A l z w = C d w) ∧ C d z < 0

/-- Die orthogonale Komponente kann keinen negativen Wert haben,
wenn eine geeignete Kombination mit dem negativen Vektor positiv semidefinit ist. -/
theorem remove_negative {a b l : ℝ} {z x d : Vec}
    (hz : Dual l d z) (hx : C d x = 0) (hb : b ≠ 0)
    (hn : 0 ≤ A l (mix a b z x) (mix a b z x)) : 0 ≤ A l x x := by
  rw [A_mix, hz.1 z, hz.1 x, hx, mul_zero, add_zero] at hn
  have nonpos := mul_nonpos_of_nonneg_of_nonpos (sq_nonneg a) hz.2.le
  by_contra! h
  exact (not_lt_of_ge hn) (add_neg_of_nonpos_of_neg nonpos
    (mul_neg_of_pos_of_neg (sq_pos_of_ne_zero hb) h))

theorem restricted_low {z x d : Vec} (hz : Dual (9/25) d z)
    (hx : C d x = 0) : 0 ≤ A (9/25) x x := by
  have h : p z ≠ 0 := by
    intro he
    have e := low_kernel he
    rw [hz.1 z] at e
    exact (not_lt_of_ge e) hz.2
  apply remove_negative (a := -p x) hz hx h
  apply low_kernel
  unfold p mix
  ring

/-- Eine einzige zusätzliche lineare Bedingung für die stärkere Schranke. -/
def line (z x : Vec) := u z * v x - v z * u x

theorem restricted_high {z x d : Vec} (hz : Dual (7/10) d z)
    (hx : C d x = 0) (hl : line z x = 0) : 0 ≤ A (7/10) x x := by
  unfold line at hl
  by_cases he : u z = 0
  · have hv : v z ≠ 0 := by
      intro hh
      have e := high_kernel he hh
      rw [hz.1 z] at e
      exact (not_lt_of_ge e) hz.2
    apply remove_negative (a := -v x) hz hx hv
    apply high_kernel
    · unfold u v mix at *
      linarith only [hl]
    · unfold v mix
      ring
  · apply remove_negative (a := -u x) hz hx he
    apply high_kernel
    · unfold u mix
      ring
    · unfold u v mix at *
      linarith only [hl]

theorem direction (z x y : Vec) : ∃ a b : ℝ,
    0 < a^2+b^2 ∧ line z (mix a b x y) = 0 := by
  by_cases h : line z x = 0
  · refine ⟨1, 0, by norm_num, ?_⟩
    simpa [line, u, v, mix] using h
  · refine ⟨line z y, -line z x, ?_, ?_⟩
    · exact add_pos_of_nonneg_of_pos (sq_nonneg _)
        (sq_pos_of_ne_zero (neg_ne_zero.mpr h))
    · unfold line u v mix
      ring

/-- Ohne Wurzelziehen, indem die beiden gedrehten Spalten einen
gemeinsamen positiven Normfaktor behalten. -/
theorem trace_lower {d z w x y : Vec}
    (hz : Dual (9/25) d z) (hw : Dual (7/10) d w)
    (hx : C d x = 0) (hy : C d y = 0)
    (hxx : C x x = 19) (hxy : C x y = 0) (hyy : C y y = 19) :
    1007/50 ≤ K x x + K y y := by
  obtain ⟨a,b,hpos,hl⟩ := direction w x y
  have hh := restricted_high hw (x := mix a b x y)
    (by rw [C_right, hx, hy]; ring) hl
  have hs := restricted_low hz (x := mix (-b) a x y)
    (by rw [C_right, hx, hy]; ring)
  unfold A at hh hs
  rw [C_mix, K_mix, hxx, hxy, hyy] at hh hs
  apply (mul_le_mul_iff_right₀ hpos).mp
  linarith only [hh, hs]

/-- Neun notwendige Kegelbedingungen, dᵢ = tⱼ - tᵢ und xⱼ = yⱼ = 0. -/
def Nine (d x y : Vec) : Prop :=
  (x 3-x 4)^2 + (y 3-y 4)^2 ≤ (d 3-d 4)^2 ∧
  (x 3-x 5)^2 + (y 3-y 5)^2 ≤ (d 3-d 5)^2 ∧
  (x 3-x 6)^2 + (y 3-y 6)^2 ≤ (d 3-d 6)^2 ∧
  (x 16-x 19)^2 + (y 16-y 19)^2 ≤ (d 16-d 19)^2 ∧
  (x 17-x 22)^2 + (y 17-y 22)^2 ≤ (d 17-d 22)^2 ∧
  (x 20-x 22)^2 + (y 20-y 22)^2 ≤ (d 20-d 22)^2 ∧
  (x 19-x 21)^2 + (y 19-y 21)^2 ≤ (d 19-d 21)^2 ∧
  (x 22-x 21)^2 + (y 22-y 21)^2 ≤ (d 22-d 21)^2 ∧
  (x 21)^2 + (y 21)^2 ≤ (d 21)^2

set_option maxHeartbeats 1000000 in
theorem trace_upper {d x y : Vec} (hc : Nine d x y) :
    K x x + K y y ≤ K d d := by
  obtain ⟨h₁,h₂,h₃,h₄,h₅,h₆,h₇,h₈,h₉⟩ := hc
  unfold K
  linarith only [h₁,h₂,h₃,h₄,h₅,h₆,h₇,h₈,h₉]

/-- Der Ausschluss für die beiden späten Zeilentypen. -/
theorem no_two_columns {d z w x y : Vec}
    (hz : Dual (9/25) d z) (hw : Dual (7/10) d w)
    (budget : K d d ≤ 969/50)
    (hx : C d x = 0) (hy : C d y = 0)
    (hxx : C x x = 19) (hxy : C x y = 0) (hyy : C y y = 19)
    (hc : Nine d x y) : False := by
  have h := trace_lower hz hw hx hy hxx hxy hyy
  have k := trace_upper hc
  linarith only [h,k,budget]

/-!
## Explizite Zertifikate für beide Zeitbereiche

Der Index 23 bezeichnet hier das jeweilige Ziel, also auch 24 in N26
nach blosser Umbenennung des Ziels. Die inversen Spalten und die rationale
Zerlegung des Restpolynoms werden direkt nachgerechnet. Auf einem
Intervall [l,u] ist (x-l)(x-u) nichtpositiv. Mit positiven Multiplikatoren
ergibt das den ebenfalls nichtpositiven Term cost. Wird nach Addition
von cost zur gewünschten Differenz eine streng positive Konstante plus
eine Summe von Quadraten nachgewiesen, gilt die strenge Ungleichung
auf dem ganzen Quader. Alle folgenden Polynomidentitäten
wurden aus rationalen Matrizen aufgebaut und werden von Lean geprüft.
-/

def gap (t : Vec) : Vec := fun i => t 23 - t i

def solveLow (d : Vec) : Vec
  | 3 => -4100/801*d 3 + 625/801*d 4 + 625/801*d 5 + 625/801*d 6
  | 4 => -5000/801*d 3 + 51275/32841*d 4 + 31250/32841*d 5 + 31250/32841*d 6
  | 5 => -5000/801*d 3 + 31250/32841*d 4 + 51275/32841*d 5 + 31250/32841*d 6
  | 6 => -5000/801*d 3 + 31250/32841*d 4 + 31250/32841*d 5 + 51275/32841*d 6
  | 15 => -25/9*d 15
  | 16 => 164895461275/16257880851*d 16 - 55000000000/5419293617*d 17 + 4529091750/5419293617*d 19 - 55000000000/5419293617*d 20 - 1621450000/5419293617*d 21 + 19057500000/5419293617*d 22
  | 17 => -55000000000/5419293617*d 16 + 2206474565600/417285608509*d 17 + 3093750000/5419293617*d 19 + 4451706250000/1251856825527*d 20 + 434843750/5419293617*d 21 - 6677559375/5419293617*d 22
  | 19 => -24155156000/16257880851*d 16 - 5500000000/5419293617*d 17 + 452909175/5419293617*d 19 - 5500000000/5419293617*d 20 - 162145000/5419293617*d 21 + 1905750000/5419293617*d 22
  | 20 => -55000000000/5419293617*d 16 + 4451706250000/1251856825527*d 17 + 3093750000/5419293617*d 19 + 2206474565600/417285608509*d 20 + 434843750/5419293617*d 21 - 6677559375/5419293617*d 22
  | 21 => -25943200000/5419293617*d 16 + 6957500000/5419293617*d 17 + 1459305000/5419293617*d 19 + 6957500000/5419293617*d 20 + 205113425/5419293617*d 21 - 2410773750/5419293617*d 22
  | 22 => -33880000000/5419293617*d 16 + 35613650000/16257880851*d 17 + 1905750000/5419293617*d 19 + 35613650000/16257880851*d 20 + 267863750/5419293617*d 21 - 4113376575/5419293617*d 22
  | _ => 0

set_option maxHeartbeats 8000000 in
theorem low_inverse (d x : Vec) :
    A (9/25) (solveLow d) x = C d x := by
  simp only [A, K, C, solveLow]
  ring

def solveHigh (d : Vec) : Vec
  | 3 => -260/77*d 3 + 50/77*d 4 + 50/77*d 5 + 50/77*d 6
  | 4 => -400/77*d 3 + 1770/1001*d 4 + 1000/1001*d 5 + 1000/1001*d 6
  | 5 => -400/77*d 3 + 1000/1001*d 4 + 1770/1001*d 5 + 1000/1001*d 6
  | 6 => -400/77*d 3 + 1000/1001*d 4 + 1000/1001*d 5 + 1770/1001*d 6
  | 15 => -10/7*d 15
  | 16 => -1448079590/539992389*d 16 + 281600000/539992389*d 17 + 49485240/179997463*d 19 + 281600000/539992389*d 20 - 3267200/1619977167*d 21 - 13376000/179997463*d 22
  | 17 => 281600000/539992389*d 16 + 6756691120/10259855391*d 17 + 39600000/179997463*d 19 - 36442700000/10259855391*d 20 - 74635000/1619977167*d 21 + 91106750/179997463*d 22
  | 19 => -87973760/179997463*d 16 - 70400000/179997463*d 17 - 37113930/179997463*d 19 - 70400000/179997463*d 20 + 816800/539992389*d 21 + 10032000/179997463*d 22
  | 20 => 281600000/539992389*d 16 - 36442700000/10259855391*d 17 + 39600000/179997463*d 19 + 6756691120/10259855391*d 20 - 74635000/1619977167*d 21 + 91106750/179997463*d 22
  | 21 => -52275200/1619977167*d 16 - 1194160000/1619977167*d 17 - 2450400/179997463*d 19 - 1194160000/1619977167*d 20 + 13854970/4859931501*d 21 + 56722600/539992389*d 22
  | 22 => 214016000/1619977167*d 16 - 1457708000/1619977167*d 17 + 10032000/179997463*d 19 - 1457708000/1619977167*d 20 - 56722600/4859931501*d 21 + 69241130/539992389*d 22
  | _ => 0

set_option maxHeartbeats 8000000 in
theorem high_inverse (d x : Vec) :
    A (7/10) (solveHigh d) x = C d x := by
  simp only [A, K, C, solveHigh]
  ring


def slab (l u x : ℝ) : Prop := l/10000 ≤ x ∧ x ≤ u/10000

def penalty (l u x : ℝ) := (x - l/10000)*(x - u/10000)

theorem penalty_nonpos {l u x : ℝ} (h : slab l u x) :
    penalty l u x ≤ 0 :=
  mul_nonpos_of_nonneg_of_nonpos (sub_nonneg.mpr h.1) (sub_nonpos.mpr h.2)

def BoxH (t : Vec) : Prop :=
  slab 31650 31690 (t 3) ∧
  slab 38668 38709 (t 4) ∧
  slab 38668 38709 (t 5) ∧
  slab 38668 38709 (t 6) ∧
  slab 29999 30001 (t 15) ∧
  slab 39997 40003 (t 16) ∧
  slab 48749 48751 (t 17) ∧
  slab 49992 50008 (t 19) ∧
  slab 48749 48751 (t 20) ∧
  slab 52262 52273 (t 21) ∧
  slab 51335 51344 (t 22) ∧
  slab 64384 64641 (t 23)

set_option maxHeartbeats 30000000 in
theorem low_H {t : Vec} (h : BoxH t) :
    C (gap t) (solveLow (gap t)) < 0 := by
  let cost : ℝ :=
    43267*penalty 31650 31690 (t 3) +
    5664*penalty 38668 38709 (t 4) +
    5664*penalty 38668 38709 (t 5) +
    5664*penalty 38668 38709 (t 6) +
    769823*penalty 29999 30001 (t 15) +
    92784*penalty 39997 40003 (t 16) +
    1866113*penalty 48749 48751 (t 17) +
    71262*penalty 49992 50008 (t 19) +
    1866113*penalty 48749 48751 (t 20) +
    14307*penalty 52262 52273 (t 21) +
    177590*penalty 51335 51344 (t 22) +
    11150*penalty 64384 64641 (t 23)
  have hcost : cost ≤ 0 := by
    obtain ⟨h3,h4,h5,h6,h15,h16,h17,h19,h20,h21,h22,h23⟩ := h
    unfold cost
    linarith only [penalty_nonpos h3, penalty_nonpos h4, penalty_nonpos h5, penalty_nonpos h6, penalty_nonpos h15, penalty_nonpos h16, penalty_nonpos h17, penalty_nonpos h19, penalty_nonpos h20, penalty_nonpos h21, penalty_nonpos h22, penalty_nonpos h23]
  have identity : (0 : ℝ) + cost - C (gap t) (solveLow (gap t)) =
      (34624067/801)*(t 3 + 5000/34624067*t 4 + 5000/34624067*t 5 + 5000/34624067*t 6 + 17800/34624067*t 23 - 109758297789/34624067000)^2 +
      (8038321639583/1419586747)*(t 4 - 1352093750/8038321639583*t 5 - 1352093750/8038321639583*t 6 - 3947852075/8038321639583*t 23 - 19424718847187938/5023951024739375)^2 +
      (1866176291572876767/329571187222903)*(t 5 - 1352093750/8036969545833*t 6 - 3947852075/8036969545833*t 23 - 19424718847187938/5023105966145625)^2 +
      (45508837481859037/8036969545833)*(t 6 - 96289075/195990669563*t 23 - 473773630419218/122494168476875)^2 +
      (6928207/9)*(t 15 + 200/6928207*t 23 - 20785221/6928207)^2 +
      (1505832889498784/16257880851)*(t 16 + 7500000000/4277934345167*t 17 - 6793637625/47057277796837*t 19 + 7500000000/4277934345167*t 20 + 2432175000/47057277796837*t 21 - 371250000/611133477881*t 22 - 99209113475/94114555593674*t 23 - 188558902109898/47057277796837)^2 +
      (87810203260236071781/47057277796837)*(t 17 - 47635500000000/9756689251137341309*t 19 - 8072488900000000/263430609780708215343*t 20 - 60808907500000/87810203260236071781*t 21 + 310790822650000/29270067753412023927*t 22 - 4236340122911600/263430609780708215343*t 23 - 1141502922016755499553/234160542027296191416)^2 +
      (53537215173669390167617941/751265072337575280793)*(t 19 - 6844676765085500000000/53537215173669390167617941*t 20 - 67261949989381115000/17845738391223130055872647*t 21 + 263520055455791750000/5948579463741043351957549*t 22 + 21018708639326986469825/53537215173669390167617941*t 23 - 29750764129642266890926870/5948579463741043351957549)^2 +
      (899117535740339069122390104126397/481834936563024511508561469)*(t 20 - 1444508378692500000/2085801606304872436400699*t 21 + 22148259898468050000/2085801606304872436400699*t 22 - 33539696006479338800/2085801606304872436400699*t 23 - 81347045032739086571864061/16686412850438979491205592)^2 +
      (29841484114514393133961152118/2085801606304872436400699)*(t 21 + 467008514812854549995625/14920742057257196566980576059*t 22 - 73224899090400255933325/445395285291259599014345554*t 23 - 623853855788324351275360725997851/119365936458057572535844608472000)^2 +
      (2649672136503603060714644654756335/14920742057257196566980576059)*(t 22 + 59675150628924720809339320920/529934427300720612142928930951267*t 23 - 54416084904771411155571724667332546973/10598688546014412242858578619025340000)^2 +
      (1242774418114164292685716575975065947255968517675006725/110704437455615088687120661695573912728606529454838)*(t 23 - 85351741604204947743185500363477910589446120860124500413/13256260459884419121980976810400703437396997521866738400)^2 +
      1011238786488265074516314876265044564533852526359030772562528981/86165692989248724292876349267604572343080483892133799600000000 := by
    simp only [cost, penalty, gap, C, solveLow]
    ring
  have pos : 0 < (0 : ℝ) + cost - C (gap t) (solveLow (gap t)) := by
    rw [identity]
    positivity
  exact lt_of_lt_of_le (sub_pos.mp pos) (add_le_of_nonpos_right hcost)

set_option maxHeartbeats 30000000 in
theorem high_H {t : Vec} (h : BoxH t) :
    C (gap t) (solveHigh (gap t)) < 0 := by
  let cost : ℝ :=
    24353*penalty 31650 31690 (t 3) +
    3596*penalty 38668 38709 (t 4) +
    3596*penalty 38668 38709 (t 5) +
    3596*penalty 38668 38709 (t 6) +
    395909*penalty 29999 30001 (t 15) +
    248027*penalty 39997 40003 (t 16) +
    380091*penalty 48749 48751 (t 17) +
    30079*penalty 49992 50008 (t 19) +
    380091*penalty 48749 48751 (t 20) +
    4181*penalty 52262 52273 (t 21) +
    45939*penalty 51335 51344 (t 22) +
    3258*penalty 64384 64641 (t 23)
  have hcost : cost ≤ 0 := by
    obtain ⟨h3,h4,h5,h6,h15,h16,h17,h19,h20,h21,h22,h23⟩ := h
    unfold cost
    linarith only [penalty_nonpos h3, penalty_nonpos h4, penalty_nonpos h5, penalty_nonpos h6, penalty_nonpos h15, penalty_nonpos h16, penalty_nonpos h17, penalty_nonpos h19, penalty_nonpos h20, penalty_nonpos h21, penalty_nonpos h22, penalty_nonpos h23]
  have identity : (0 : ℝ) + cost - C (gap t) (solveHigh (gap t)) =
      (1873101/77)*(t 3 + 400/1873101*t 4 + 400/1873101*t 5 + 400/1873101*t 6 + 880/1873101*t 23 - 5938698227/1873101000)^2 +
      (87520641538/24350313)*(t 4 - 12176500/43760320769*t 5 - 12176500/43760320769*t 6 - 17422795/43760320769*t 23 - 153804483927809/39782109790000)^2 +
      (2044700766844522/568884169997)*(t 5 - 12176500/43748144269*t 6 - 17422795/43748144269*t 23 - 1691849323205899/437481442690000)^2 +
      (157240897045194/43748144269)*(t 6 - 1340215/3364305213*t 23 - 130142255631223/33643052130000)^2 +
      (2771283/7)*(t 15 + 80/2771283*t 23 - 2771363/923761)^2 +
      (133955861539943/539992389)*(t 16 - 4505600000/133955861539943*t 17 - 2375291520/133955861539943*t 19 - 4505600000/133955861539943*t 20 + 52275200/401867584619829*t 21 + 642048000/133955861539943*t 22 - 37326764960/401867584619829*t 23 - 535730769066012/133955861539943)^2 +
      (967366111180938294407/2545161369258917)*(t 17 - 8959470854400000/967366111180938294407*t 19 + 144644680718400000/967366111180938294407*t 20 + 1876158774160000/967366111180938294407*t 21 - 20611867002372000/967366111180938294407*t 22 - 68897981010260960/967366111180938294407*t 23 - 37729003716470979436433/7738928889447506355256)^2 +
      (29095609988010973002085823/967366111180938294407)*(t 19 - 3404810651114822400000/29095609988010973002085823*t 20 + 13176420909305733600/29095609988010973002085823*t 21 + 485185517783862192000/29095609988010973002085823*t 22 + 12361673584083215193690/29095609988010973002085823*t 23 - 145520645847198935990288605/29095609988010973002085823)^2 +
      (11058672651061637362052486368133/29095609988010973002085823)*(t 20 + 2969979998230960000/1531576866073236908404517*t 21 - 32628505353961932000/1531576866073236908404517*t 22 - 109060000911823801760/1531576866073236908404517*t 23 - 59725866642939237988399523/12252614928585895267236136)^2 +
      (19210555519052969691079823261/4594730598219710725213551)*(t 21 - 482503254935551580273400/19210555519052969691079823261*t 22 - 6488580327139747808599530/19210555519052969691079823261*t 23 - 401499654645790639912994997075017/76842222076211878764319293044000)^2 +
      (882535872695564067043448725751409/19210555519052969691079823261)*(t 22 + 86166378817660039541090421690/294178624231854689014482908583803*t 23 - 30214459807362935565087259613002924547/5883572484637093780289658171676060000)^2 +
      (1003166896636181373597547579414436511786946337643564/304750810517272070464465797154163175814837563893)*(t 23 - 2583637548846493357343364432785833842345523421094889447/401266758654472549439019031765774604714778535057425600)^2 +
      1163518542684176827186290439890876365250037923381633723199/802533517308945098878038063531549209429557070114851200000 := by
    simp only [cost, penalty, gap, C, solveHigh]
    ring
  have pos : 0 < (0 : ℝ) + cost - C (gap t) (solveHigh (gap t)) := by
    rw [identity]
    positivity
  exact lt_of_lt_of_le (sub_pos.mp pos) (add_le_of_nonpos_right hcost)

set_option maxHeartbeats 30000000 in
theorem budget_H {t : Vec} (h : BoxH t) :
    K (gap t) (gap t) < 969/50 := by
  let cost : ℝ :=
    2118*penalty 31650 31690 (t 3) +
    689*penalty 38668 38709 (t 4) +
    689*penalty 38668 38709 (t 5) +
    689*penalty 38668 38709 (t 6) +
    1*penalty 29999 30001 (t 15) +
    21357*penalty 39997 40003 (t 16) +
    38925*penalty 48749 48751 (t 17) +
    1247*penalty 49992 50008 (t 19) +
    38925*penalty 48749 48751 (t 20) +
    12402*penalty 52262 52273 (t 21) +
    3836*penalty 51335 51344 (t 22) +
    386*penalty 64384 64641 (t 23)
  have hcost : cost ≤ 0 := by
    obtain ⟨h3,h4,h5,h6,h15,h16,h17,h19,h20,h21,h22,h23⟩ := h
    unfold cost
    linarith only [penalty_nonpos h3, penalty_nonpos h4, penalty_nonpos h5, penalty_nonpos h6, penalty_nonpos h15, penalty_nonpos h16, penalty_nonpos h17, penalty_nonpos h19, penalty_nonpos h20, penalty_nonpos h21, penalty_nonpos h22, penalty_nonpos h23]
  have identity : (969/50 : ℝ) + cost - K (gap t) (gap t) =
      (2112)*(t 3 + 1/1056*t 4 + 1/1056*t 5 + 1/1056*t 6 - 1117951/352000)^2 +
      (362735/528)*(t 4 - 1/362735*t 5 - 1/362735*t 6 - 7020514131/1813675000)^2 +
      (249198258/362735)*(t 5 - 1/362734*t 6 - 7020514131/1813670000)^2 +
      (249197571/362734)*(t 6 - 2340171377/604555000)^2 +
      (1)*(t 15 - 3)^2 +
      (106753/5)*(t 16 + 32/106753*t 19 - 427140/106753)^2 +
      (38910)*(t 17 + 1/2594*t 22 - 101205/20752)^2 +
      (129875495/106753)*(t 19 + 2562072/129875495*t 21 - 38992427/7639735)^2 +
      (38910)*(t 20 + 1/2594*t 22 - 101205/20752)^2 +
      (1598446102732/129875495)*(t 21 + 4285891335/799223051366*t 22 + 129875495/399611525683*t 23 - 3361160145024993/639378441092800)^2 +
      (1938238161944668160/518296148810851)*(t 22 - 1111760212299/193823816194466816*t 23 - 199031621640434163966719/38764763238893363200000)^2 +
      (37020222894042061121/96911908097233408)*(t 23 - 9572047156688255307412231/1480808915761682444840000)^2 +
      93032916005388034684852156175767/2557801240195154086972132000000000 := by
    simp only [cost, penalty, gap, K]
    ring
  have pos : 0 < (969/50 : ℝ) + cost - K (gap t) (gap t) := by
    rw [identity]
    positivity
  exact lt_of_lt_of_le (sub_pos.mp pos) (add_le_of_nonpos_right hcost)

theorem no_two_H {t x y : Vec} (h : BoxH t)
    (hx : C (gap t) x = 0) (hy : C (gap t) y = 0)
    (hxx : C x x = 19) (hxy : C x y = 0) (hyy : C y y = 19)
    (hc : Nine (gap t) x y) : False :=
  no_two_columns (z := solveLow (gap t)) (w := solveHigh (gap t))
    ⟨low_inverse (gap t), low_H h⟩ ⟨high_inverse (gap t), high_H h⟩
    (budget_H h).le hx hy hxx hxy hyy hc

def BoxG (t : Vec) : Prop :=
  slab 31650 31690 (t 3) ∧
  slab 38674 38703 (t 4) ∧
  slab 38674 38703 (t 5) ∧
  slab 38674 38703 (t 6) ∧
  slab 29999 30001 (t 15) ∧
  slab 39999 40001 (t 16) ∧
  slab 48463 48464 (t 17) ∧
  slab 49998 50002 (t 19) ∧
  slab 48463 48464 (t 20) ∧
  slab 52030 52033 (t 21) ∧
  slab 51091 51093 (t 22) ∧
  slab 63866 63970 (t 23)

set_option maxHeartbeats 30000000 in
theorem low_G {t : Vec} (h : BoxG t) :
    C (gap t) (solveLow (gap t)) < 0 := by
  let cost : ℝ :=
    42516*penalty 31650 31690 (t 3) +
    7877*penalty 38674 38703 (t 4) +
    7877*penalty 38674 38703 (t 5) +
    7877*penalty 38674 38703 (t 6) +
    754912*penalty 29999 30001 (t 15) +
    292303*penalty 39999 40001 (t 16) +
    3618748*penalty 48463 48464 (t 17) +
    277886*penalty 49998 50002 (t 19) +
    3618748*penalty 48463 48464 (t 20) +
    50971*penalty 52030 52033 (t 21) +
    775806*penalty 51091 51093 (t 22) +
    26806*penalty 63866 63970 (t 23)
  have hcost : cost ≤ 0 := by
    obtain ⟨h3,h4,h5,h6,h15,h16,h17,h19,h20,h21,h22,h23⟩ := h
    unfold cost
    linarith only [penalty_nonpos h3, penalty_nonpos h4, penalty_nonpos h5, penalty_nonpos h6, penalty_nonpos h15, penalty_nonpos h16, penalty_nonpos h17, penalty_nonpos h19, penalty_nonpos h20, penalty_nonpos h21, penalty_nonpos h22, penalty_nonpos h23]
  have identity : (0 : ℝ) + cost - C (gap t) (solveLow (gap t)) =
      (34022516/801)*(t 3 + 1250/8505629*t 4 + 1250/8505629*t 5 + 1250/8505629*t 6 + 4450/8505629*t 23 - 26963296443/8505629000)^2 +
      (2746407627978/348730789)*(t 4 - 55359375/457734604663*t 5 - 55359375/457734604663*t 6 - 969835525/2746407627978*t 23 - 212412923409288281/54928152559560000)^2 +
      (147799274039344416/18767118791183)*(t 5 - 55359375/457679245288*t 6 - 969835525/2746075471728*t 23 - 212412923409288281/54921509434560000)^2 +
      (901106077595469/114419811322)*(t 6 - 23654525/66969349158*t 23 - 5180803009982641/1339386983160000)^2 +
      (6794008/9)*(t 15 + 25/849251*t 23 - 2547828/849251)^2 +
      (4749589019009453/16257880851)*(t 16 + 2640000000000/4749589019009453*t 17 - 217396404000/4749589019009453*t 19 + 2640000000000/4749589019009453*t 20 + 77829600000/4749589019009453*t 21 - 914760000000/4749589019009453*t 22 - 1587345815600/4749589019009453*t 23 - 19008909385559412/4749589019009453)^2 +
      (1323411589918447221746588/365718354463727881)*(t 17 - 834441213375000000/330852897479611805436647*t 19 - 15631052913925000000/992558692438835416309941*t 20 - 117624148324375000/330852897479611805436647*t 21 + 1805386611558337500/330852897479611805436647*t 22 - 8263030871311762700/992558692438835416309941*t 23 - 32068140957772713750650046969/6617057949592236108732940000)^2 +
      (91939636913629965267806265067/330852897479611805436647)*(t 19 - 3019609353300754500000000/91939636913629965267806265067*t 20 - 89020500443843334255000/91939636913629965267806265067*t 21 + 1046294640918711434250000/91939636913629965267806265067*t 22 + 9259728990725859587816175/91939636913629965267806265067*t 23 - 459729281164593559863875468210/91939636913629965267806265067)^2 +
      (2994287313862014706748986408950561844/827456732222669687410256385603)*(t 20 - 1273496766106063125000/3582007364357474287194724613*t 21 + 19546584139690602412500/3582007364357474287194724613*t 22 - 29819697986280143401100/3582007364357474287194724613*t 23 - 347194858746355797923469903657051/71640147287149485743894492260000)^2 +
      (182578361509002798328170872036898/3582007364357474287194724613)*(t 21 + 88712250402265830071249375/10143242306055711018231715113161*t 22 - 8437886340607801549293806425/182578361509002798328170872036898*t 23 - 18999283308514264082195551607083893049/3651567230180055966563417440737960000)^2 +
      (7869118837258863868876790453112888741/10143242306055711018231715113161)*(t 22 + 203254820399284155185237545750900/7869118837258863868876790453112888741*t 23 - 804108307996459596107650583001121170794069/157382376745177277377535809062257774820000)^2 +
      (6015504933623157340273468114565309565164767998703269630634/223773293297994799631852798792518405667820092289885789)*(t 23 - 768376743447013813799174304203695479557224549596149654638583999/120310098672463146805469362291306191303295359974065392612680000)^2 +
      35974509209189691744040763763345130427577429753033877751552883208567/2406201973449262936109387245826123826065907199481307852253600000000 := by
    simp only [cost, penalty, gap, C, solveLow]
    ring
  have pos : 0 < (0 : ℝ) + cost - C (gap t) (solveLow (gap t)) := by
    rw [identity]
    positivity
  exact lt_of_lt_of_le (sub_pos.mp pos) (add_le_of_nonpos_right hcost)

set_option maxHeartbeats 30000000 in
theorem high_G {t : Vec} (h : BoxG t) :
    C (gap t) (solveHigh (gap t)) < 0 := by
  let cost : ℝ :=
    23965*penalty 31650 31690 (t 3) +
    5017*penalty 38674 38703 (t 4) +
    5017*penalty 38674 38703 (t 5) +
    5017*penalty 38674 38703 (t 6) +
    388240*penalty 29999 30001 (t 15) +
    724014*penalty 39999 40001 (t 16) +
    746515*penalty 48463 48464 (t 17) +
    116960*penalty 49998 50002 (t 19) +
    746515*penalty 48463 48464 (t 20) +
    14960*penalty 52030 52033 (t 21) +
    202055*penalty 51091 51093 (t 22) +
    7851*penalty 63866 63970 (t 23)
  have hcost : cost ≤ 0 := by
    obtain ⟨h3,h4,h5,h6,h15,h16,h17,h19,h20,h21,h22,h23⟩ := h
    unfold cost
    linarith only [penalty_nonpos h3, penalty_nonpos h4, penalty_nonpos h5, penalty_nonpos h6, penalty_nonpos h15, penalty_nonpos h16, penalty_nonpos h17, penalty_nonpos h19, penalty_nonpos h20, penalty_nonpos h21, penalty_nonpos h22, penalty_nonpos h23]
  have identity : (0 : ℝ) + cost - C (gap t) (solveHigh (gap t)) =
      (1843225/77)*(t 3 + 16/73729*t 4 + 16/73729*t 5 + 16/73729*t 6 + 176/368645*t 23 - 1168816187/368645000)^2 +
      (4806983219/958477)*(t 4 - 958600/4806983219*t 5 - 958600/4806983219*t 6 - 1371630/4806983219*t 23 - 371765431252293/96139664380000)^2 +
      (313405671429609/62490781847)*(t 5 - 958600/4806024619*t 6 - 1371630/4806024619*t 23 - 371765431252293/96120492380000)^2 +
      (24103320012693/4806024619)*(t 6 - 35170/123206821*t 23 - 9532446955187/2464136420000)^2 +
      (2717600/7)*(t 15 + 1/33970*t 23 - 101913/33970)^2 +
      (390985218802886/539992389)*(t 16 - 2252800000/195492609401443*t 17 - 1187645760/195492609401443*t 19 - 2252800000/195492609401443*t 20 + 26137600/586477828204329*t 21 + 321024000/195492609401443*t 22 - 18663382480/586477828204329*t 23 - 781924099058892/195492609401443)^2 +
      (2772786002650930754715/3714359578627417)*(t 17 - 871661218560000/184852400176728716981*t 19 + 42218470383680000/554557200530186150943*t 20 + 1642816440496000/1663671601590558452829*t 21 - 2005377343224800/184852400176728716981*t 22 - 60327898039324576/1663671601590558452829*t 23 - 17917606775692654346500459/3697048003534574339620000)^2 +
      (21619993681875128467401970/184852400176728716981)*(t 19 - 65064945213333120000/2161999368187512846740197*t 20 + 251717159006849680/2161999368187512846740197*t 21 + 9271754692899969600/2161999368187512846740197*t 22 + 236224428630109844987/2161999368187512846740197*t 23 - 10810808949724500207750416/2161999368187512846740197)^2 +
      (4841826503349001975438714408445/6485998104562538540220591)*(t 20 + 91933430154928000/93107538990961084713597*t 21 - 3703338558127711200/341394309633523977283189*t 22 - 37135467099652833248/1024182928900571931849567*t 23 - 3008067320316326951133774561/620716926606407231423980000)^2 +
      (4178665553198025612010705090/279322616972883254140791)*(t 21 - 2933654248888688552940/417866555319802561201070509*t 22 - 39446717087589278094553/417866555319802561201070509*t 23 - 5435044275953585928808050888771/1044666388299506403002676272500)^2 +
      (928757598916096289062719179331415/4596532108517828173211775599)*(t 22 + 12370900874483982078055376586/185751519783219257812543835866283*t 23 - 2372755570757402614981722008379905977/464378799458048144531359589665707500)^2 +
      (612987801200842912810505904494093435846116212797/77743246881845556101910806976963040827017171)*(t 23 - 39149416468701443741934968462758339112880632973685563/6129878012008429128105059044940934358461162127970000)^2 +
      34973956565404626560686492874336854852781722366182535229/49039024096067433024840472359527474867689297023760000000 := by
    simp only [cost, penalty, gap, C, solveHigh]
    ring
  have pos : 0 < (0 : ℝ) + cost - C (gap t) (solveHigh (gap t)) := by
    rw [identity]
    positivity
  exact lt_of_lt_of_le (sub_pos.mp pos) (add_le_of_nonpos_right hcost)

set_option maxHeartbeats 30000000 in
theorem budget_G {t : Vec} (h : BoxG t) :
    K (gap t) (gap t) < 969/50 := by
  let cost : ℝ :=
    2116*penalty 31650 31690 (t 3) +
    973*penalty 38674 38703 (t 4) +
    973*penalty 38674 38703 (t 5) +
    973*penalty 38674 38703 (t 6) +
    1*penalty 29999 30001 (t 15) +
    64020*penalty 39999 40001 (t 16) +
    78900*penalty 48463 48464 (t 17) +
    7674*penalty 49998 50002 (t 19) +
    78900*penalty 48463 48464 (t 20) +
    42454*penalty 52030 52033 (t 21) +
    17058*penalty 51091 51093 (t 22) +
    919*penalty 63866 63970 (t 23)
  have hcost : cost ≤ 0 := by
    obtain ⟨h3,h4,h5,h6,h15,h16,h17,h19,h20,h21,h22,h23⟩ := h
    unfold cost
    linarith only [penalty_nonpos h3, penalty_nonpos h4, penalty_nonpos h5, penalty_nonpos h6, penalty_nonpos h15, penalty_nonpos h16, penalty_nonpos h17, penalty_nonpos h19, penalty_nonpos h20, penalty_nonpos h21, penalty_nonpos h22, penalty_nonpos h23]
  have identity : (969/50 : ℝ) + cost - K (gap t) (gap t) =
      (2110)*(t 3 + 1/1055*t 4 + 1/1055*t 5 + 1/1055*t 6 - 1675343/527500)^2 +
      (1024403/1055)*(t 4 - 2/1024403*t 5 - 2/1024403*t 6 - 15858924743/4097612000)^2 +
      (994693371/1024403)*(t 5 - 2/1024401*t 6 - 15858924743/4097604000)^2 +
      (994691429/1024401)*(t 6 - 15858924743/4097596000)^2 +
      (1)*(t 15 - 3)^2 +
      (320068/5)*(t 16 + 8/80017*t 19 - 320100/80017)^2 +
      (78885)*(t 17 + 1/5259*t 22 - 8497267/1753000)^2 +
      (611617890/80017)*(t 19 + 320068/101936315*t 21 - 102273455/20387263)^2 +
      (78885)*(t 20 + 1/5259*t 22 - 8497267/1753000)^2 +
      (4318014621768/101936315)*(t 21 + 1121299465/719669103628*t 22 + 101936315/1079503655442*t 23 - 2647635480876539/508001720208000)^2 +
      (10699390995376207279/630789969329942)*(t 22 - 3931275924290/10699390995376207279*t 23 - 1093327216760630681555579/213987819907524145580000)^2 +
      (29369816158256815923095/32098172986128621837)*(t 23 - 939392928834372127427749117/146849080791284079615475000)^2 +
      7744907865083939796502002447370090817/12034564121080849589921037962000000000 := by
    simp only [cost, penalty, gap, K]
    ring
  have pos : 0 < (969/50 : ℝ) + cost - K (gap t) (gap t) := by
    rw [identity]
    positivity
  exact lt_of_lt_of_le (sub_pos.mp pos) (add_le_of_nonpos_right hcost)

theorem no_two_G {t x y : Vec} (h : BoxG t)
    (hx : C (gap t) x = 0) (hy : C (gap t) y = 0)
    (hxx : C x x = 19) (hxy : C x y = 0) (hyy : C y y = 19)
    (hc : Nine (gap t) x y) : False :=
  no_two_columns (z := solveLow (gap t)) (w := solveHigh (gap t))
    ⟨low_inverse (gap t), low_G h⟩ ⟨high_inverse (gap t), high_G h⟩
    (budget_G h).le hx hy hxx hxy hyy hc


/-!
## Einbettung der Originalintervalle

Die Ganzzahlen stammen aus Robust.json des Vorgängerpakets. Die benötigten
Koordinaten sind für N25 und N26 identisch. Bei j = 24 wird die Schranke
der Zeile 23 auf die gleichzeitige Zielstelle in N26 übertragen. Die
Herleitung der Zeitboxen aus den stationären Gleichungen bleibt separat.
-/

def original (l u x : ℝ) : Prop := l/10^18 ≤ x ∧ x ≤ u/10^18

theorem enlarge {a b l u x : ℝ} (h : original a b x)
    (hl : l / 10000 ≤ a / 10^18) (hu : b / 10^18 ≤ u / 10000) :
    slab l u x := ⟨hl.trans h.1, h.2.trans hu⟩

def relabel (t : Vec) (j : ℕ) : Vec := fun i => if i = 23 then t j else t i
def delta (t : Vec) (j : ℕ) : Vec := fun i => t j - t i

def RobustH (t : Vec) (j : ℕ) : Prop :=
  original 3165000000000000000 3169000000000000000 (t 3) ∧
  original 3866850342528000000 3870854368204000000 (t 4) ∧
  original 3866850342528000000 3870854368204000000 (t 5) ∧
  original 3866850342528000000 3870854368204000000 (t 6) ∧
  original 2999984741210000000 3000015258790000000 (t 15) ∧
  original 3999740631309000000 4000259430149000000 (t 16) ∧
  original 4874999999999000000 4875000000001000000 (t 17) ∧
  original 4999283103166000000 5000717429556000000 (t 19) ∧
  original 4874999999999000000 4875000000001000000 (t 20) ∧
  original 5226203714830000000 5227252541291000000 (t 21) ∧
  original 5133541488209000000 5134326299316000000 (t 22) ∧
  original 6438489724471000000 6464044145372000000 (t j)

theorem embed_H {t : Vec} {j : ℕ} (h : RobustH t j) :
    BoxH (relabel t j) := by
  obtain ⟨h3,h4,h5,h6,h15,h16,h17,h19,h20,h21,h22,hj⟩ := h
  refine ⟨enlarge h3 ?_ ?_,
    enlarge h4 ?_ ?_,
    enlarge h5 ?_ ?_,
    enlarge h6 ?_ ?_,
    enlarge h15 ?_ ?_,
    enlarge h16 ?_ ?_,
    enlarge h17 ?_ ?_,
    enlarge h19 ?_ ?_,
    enlarge h20 ?_ ?_,
    enlarge h21 ?_ ?_,
    enlarge h22 ?_ ?_,
    enlarge hj ?_ ?_⟩
  all_goals norm_num

def RobustG (t : Vec) (j : ℕ) : Prop :=
  original 3165000000000000000 3169000000000000000 (t 3) ∧
  original 3867410316167000000 3870292065347000000 (t 4) ∧
  original 3867410316167000000 3870292065347000000 (t 5) ∧
  original 3867410316167000000 3870292065347000000 (t 6) ∧
  original 2999997138976000000 3000002861024000000 (t 15) ∧
  original 3999951363683000000 4000048638468000000 (t 16) ∧
  original 4846353650092000000 4846353650094000000 (t 17) ∧
  original 4999865541250000000 5000134477484000000 (t 19) ∧
  original 4846353650092000000 4846353650094000000 (t 20) ∧
  original 5203000137632000000 5203222289081000000 (t 21) ∧
  original 5109100147412000000 5109242008495000000 (t 22) ∧
  original 6386666458987000000 6396938481397000000 (t j)

theorem embed_G {t : Vec} {j : ℕ} (h : RobustG t j) :
    BoxG (relabel t j) := by
  obtain ⟨h3,h4,h5,h6,h15,h16,h17,h19,h20,h21,h22,hj⟩ := h
  refine ⟨enlarge h3 ?_ ?_,
    enlarge h4 ?_ ?_,
    enlarge h5 ?_ ?_,
    enlarge h6 ?_ ?_,
    enlarge h15 ?_ ?_,
    enlarge h16 ?_ ?_,
    enlarge h17 ?_ ?_,
    enlarge h19 ?_ ?_,
    enlarge h20 ?_ ?_,
    enlarge h21 ?_ ?_,
    enlarge h22 ?_ ?_,
    enlarge hj ?_ ?_⟩
  all_goals norm_num


/-- Für die Zeile 23 und die identische Zeile 24 von N26 genügen
bereits neun der 59 Kegelbedingungen zum Widerspruch in zwei Raumrichtungen. -/
theorem no_two_robust {t x y : Vec} {j : ℕ} (h : RobustH t j ∨ RobustG t j)
    (hx : C (delta t j) x = 0) (hy : C (delta t j) y = 0)
    (hxx : C x x = 19) (hxy : C x y = 0) (hyy : C y y = 19)
    (hc : Nine (delta t j) x y) : False := by
  have hx' : C (gap (relabel t j)) x = 0 := by
    simpa [C, gap, relabel, delta] using hx
  have hy' : C (gap (relabel t j)) y = 0 := by
    simpa [C, gap, relabel, delta] using hy
  have hc' : Nine (gap (relabel t j)) x y := by
    simpa [Nine, gap, relabel, delta] using hc
  rcases h with h | h
  · exact no_two_H (embed_H h) hx' hy' hxx hxy hyy hc'
  · exact no_two_G (embed_G h) hx' hy' hxx hxy hyy hc'

end X6.Traegheit
