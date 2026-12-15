-- SPDX-License-Identifier: Apache-2.0
import Mathlib.Data.Nat.Choose.Basic
import X6.Schicht
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.NormNum

/-!
# Bernoulli-Ausdünnung für X6

Die Polynomzertifikate sind Gleichungen über den reellen Zahlen. Ihre
Koeffizienten wurden ausserhalb von Lean gesucht. Lean prüft die Gleichungen
und das Vorzeichen jedes Summanden. Die Voraussetzungen sind am Ende in
`clock_obstruction` zusammengefasst.
-/

namespace X6.Mittel

set_option maxHeartbeats 2000000

/-- Die Schicht 0 trägt 1. Die weiteren hier verwendeten Schichten entstehen
aus den vier Rohgewichten 1, −9, 16, −8 durch Binomialmittelung. -/
def b1 (p : ℝ) := (1-p) - 9*p
def b2 (p : ℝ) := (1-p)^2 - 9*2*p*(1-p) + 16*p^2
def b3 (p : ℝ) := (1-p)^3 - 9*3*p*(1-p)^2 + 16*3*p^2*(1-p) - 8*p^3
def b4 (p : ℝ) := (1-p)^4 - 9*4*p*(1-p)^3 + 16*6*p^2*(1-p)^2 - 8*4*p^3*(1-p)
def b5 (p : ℝ) := (1-p)^5 - 9*5*p*(1-p)^4 + 16*10*p^2*(1-p)^3 - 8*10*p^3*(1-p)^2
def b8 (p : ℝ) := (1-p)^8 - 9*8*p*(1-p)^7 + 16*28*p^2*(1-p)^6 - 8*56*p^3*(1-p)^5

/-- Genau eine negative und drei positive Schichten, da die Schicht 0 positiv ist. -/
def Signature16 (p : ℝ) : Prop :=
  (b1 p < 0 ∧ 0 < b2 p ∧ 0 < b3 p) ∨
  (0 < b1 p ∧ b2 p < 0 ∧ 0 < b3 p) ∨
  (0 < b1 p ∧ 0 < b2 p ∧ b3 p < 0)

theorem b2_left (p : ℝ) (hl : 0 ≤ p) (hr : p ≤ (11/200)) :
    0 < b2 p := by
  have hy : 0 ≤ p-0 := sub_nonneg.mpr hl
  have hz : 0 ≤ (11/200)-p := sub_nonneg.mpr hr
  have cert : b2 p =
      (1/1000000) +
      (90909/275)*((11/200)-p)^2 +
      (7438/25)*(p-0)*((11/200)-p) +
      (534/275)*(p-0)^2 := by
    unfold b2
    ring
  rw [cert]
  positivity

theorem b3_left (p : ℝ) (hl : 0 ≤ p) (hr : p ≤ (19/500)) :
    0 < b3 p := by
  have hy : 0 ≤ p-0 := sub_nonneg.mpr hl
  have hz : 0 ≤ (19/500)-p := sub_nonneg.mpr hr
  have cert : b3 p =
      (1/1000000) +
      (124999875/6859)*((19/500)-p)^3 +
      (232499625/6859)*(p-0)*((19/500)-p)^2 +
      (108952125/6859)*(p-0)^2*((19/500)-p) +
      (876219/6859)*(p-0)^3 := by
    unfold b3
    ring
  rw [cert]
  positivity

theorem b2_gap (p : ℝ) (hl : (277/5000) ≤ p) (hr : p ≤ (129/250)) :
    0 < -b2 p := by
  have hy : 0 ≤ p-(277/5000) := sub_nonneg.mpr hl
  have hz : 0 ≤ (129/250)-p := sub_nonneg.mpr hr
  have cert : -b2 p =
      (1/1000000) +
      (14460/5303809)*((129/250)-p)^2 +
      (185673750/5303809)*(p-(277/5000))*((129/250)-p) +
      (25975/5303809)*(p-(277/5000))^2 := by
    unfold b2
    ring
  rw [cert]
  positivity

theorem b3_gap (p : ℝ) (hl : (11/200) ≤ p) (hr : p ≤ (1/10)) :
    0 < -b3 p := by
  have hy : 0 ≤ p-(11/200) := sub_nonneg.mpr hl
  have hz : 0 ≤ (1/10)-p := sub_nonneg.mpr hr
  have cert : -b3 p =
      (1/1000000) +
      (2770796/729)*((1/10)-p)^3 +
      (5076272/243)*(p-(11/200))*((1/10)-p)^2 +
      (6889592/243)*(p-(11/200))^2*((1/10)-p) +
      (8271992/729)*(p-(11/200))^3 := by
    unfold b3
    ring
  rw [cert]
  positivity

theorem b3_right (p : ℝ) (hl : (211/250) ≤ p) (hr : p ≤ 1) :
    0 < -b3 p := by
  have hy : 0 ≤ p-(211/250) := sub_nonneg.mpr hl
  have hz : 0 ≤ 1-p := sub_nonneg.mpr hr
  have cert : -b3 p =
      (1/1000000) +
      (3311507/474552)*(1-p)^3 +
      (213057875/158184)*(p-(211/250))*(1-p)^2 +
      (531999875/158184)*(p-(211/250))^2*(1-p) +
      (999999875/474552)*(p-(211/250))^3 := by
    unfold b3
    ring
  rw [cert]
  positivity

theorem b4_low (p : ℝ) (hl : (19/500) ≤ p) (hr : p ≤ (277/5000)) :
    0 < -b4 p := by
  have hy : 0 ≤ p-(19/500) := sub_nonneg.mpr hl
  have hz : 0 ≤ (277/5000)-p := sub_nonneg.mpr hr
  have cert : -b4 p =
      (1/1000000) +
      (48927488450000/19096587)*((277/5000)-p)^4 +
      (96000016180000/6365529)*(p-(19/500))*((277/5000)-p)^3 +
      (186505106741000/6365529)*(p-(19/500))^2*((277/5000)-p)^2 +
      (451081684880600/19096587)*(p-(19/500))^3*((277/5000)-p) +
      (43545257936915/6365529)*(p-(19/500))^4 := by
    unfold b4
    ring
  rw [cert]
  positivity

theorem b5_low (p : ℝ) (hl : (19/500) ≤ p) (hr : p ≤ (277/5000)) :
    0 < -b5 p := by
  have hy : 0 ≤ p-(19/500) := sub_nonneg.mpr hl
  have hz : 0 ≤ (277/5000)-p := sub_nonneg.mpr hr
  have cert : -b5 p =
      (1/1000000) +
      (1371855950181400000/4984209207)*((277/5000)-p)^5 +
      (8319834888763100000/4984209207)*(p-(19/500))*((277/5000)-p)^4 +
      (19313623000068460000/4984209207)*(p-(19/500))^2*((277/5000)-p)^3 +
      (21752251313336518000/4984209207)*(p-(19/500))^3*((277/5000)-p)^2 +
      (11983472675976994700/4984209207)*(p-(19/500))^4*((277/5000)-p) +
      (2596866849611069902/4984209207)*(p-(19/500))^5 := by
    unfold b5
    ring
  rw [cert]
  positivity

theorem b8_low (p : ℝ) (hl : (19/500) ≤ p) (hr : p ≤ (277/5000)) :
    0 < -b8 p := by
  have hy : 0 ≤ p-(19/500) := sub_nonneg.mpr hl
  have hz : 0 ≤ (277/5000)-p := sub_nonneg.mpr hr
  have cert : -b8 p =
      (1/1000000) +
      (335994084581607249327100000000/3282116715437121)*((277/5000)-p)^8 +
      (2847840164168537746383440000000/3282116715437121)*(p-(19/500))*((277/5000)-p)^7 +
      (10463725662264070040368132000000/3282116715437121)*(p-(19/500))^2*((277/5000)-p)^6 +
      (21799894496163218089767711200000/3282116715437121)*(p-(19/500))^3*((277/5000)-p)^5 +
      (28198093259364023280310473700000/3282116715437121)*(p-(19/500))^4*((277/5000)-p)^4 +
      (23209212581367691511725946168000/3282116715437121)*(p-(19/500))^5*((277/5000)-p)^3 +
      (11878947171996549491002131917200/3282116715437121)*(p-(19/500))^6*((277/5000)-p)^2 +
      (3458582658558109069211007905360/3282116715437121)*(p-(19/500))^7*((277/5000)-p) +
      (438769722048125984983009085911/3282116715437121)*(p-(19/500))^8 := by
    unfold b8
    ring
  rw [cert]
  positivity

/-- Beide äusseren Vorzeichenfenster, einschliesslich der jeweils notwendigen Vorzeichen. -/
theorem windows (p : ℝ) (hp : 0 ≤ p) (hu : p ≤ 1) (hs : Signature16 p) :
    (19/500 ≤ p ∧ p ≤ 277/5000 ∧ 0 < b1 p ∧ 0 < b2 p ∧ b3 p < 0) ∨
    (129/250 ≤ p ∧ p ≤ 211/250 ∧ b1 p < 0 ∧ 0 < b2 p ∧ 0 < b3 p) := by
  have h1 : b1 p = 1 - 10*p := by unfold b1; ring
  by_cases h : p ≤ 1/10
  · left
    have hb : 0 ≤ b1 p := by linarith
    have lo : 19/500 ≤ p := by
      by_contra! hlow
      have h2 := b2_left p hp (by linarith)
      have h3 := b3_left p hp hlow.le
      rcases hs with ⟨a, _, _⟩ | ⟨_, a, _⟩ | ⟨_, _, a⟩ <;> linarith
    have hi : p ≤ 277/5000 := by
      by_contra! hhigh
      have h2 := b2_gap p hhigh.le (by linarith)
      have h3 := b3_gap p (by linarith) h
      rcases hs with ⟨_, a, _⟩ | ⟨_, _, a⟩ | ⟨_, a, _⟩ <;> linarith
    refine ⟨lo, hi, ?_⟩
    rcases hs with ⟨a, _, _⟩ | ⟨_, h2, h3⟩ | last
    · linarith
    · rcases le_total p (11/200) with hle | hge
      · exact False.elim ((not_lt_of_ge (b2_left p hp hle).le) h2)
      · have hn := b3_gap p hge h
        exact False.elim (by linarith)
    · exact last
  · right
    have hb : b1 p < 0 := by linarith
    rcases hs with first | ⟨a, _, _⟩ | ⟨a, _, _⟩
    · refine ⟨?_, ?_, first⟩
      · by_contra! hlow
        have h2 := b2_gap p (by linarith) hlow.le
        exact (not_lt_of_ge first.2.1.le) (neg_pos.mp h2)
      · by_contra! hhigh
        have h3 := b3_right p hhigh.le hu
        exact (not_lt_of_ge first.2.2.le) (neg_pos.mp h3)
    · linarith
    · linarith

/-- Zeitquader aus der stationären X6-Rechnung, mit nominellen Zeiten bei 0 und 1. -/
structure Box (t : ℕ → ℝ) : Prop where
  t0 : 0 ≤ t 0 ∧ t 0 ≤ 0
  t1 : 1 ≤ t 1 ∧ t 1 ≤ 1
  t2 : (99999/50000) ≤ t 2 ∧ t 2 ≤ (100001/50000)
  t15 : (149999/50000) ≤ t 15 ∧ t 15 ≤ (150001/50000)
  t16 : (39997/10000) ≤ t 16 ∧ t 16 ≤ (40003/10000)
  t17 : (121/25) ≤ t 17 ∧ t 17 ≤ (122/25)
  t19 : (4999/1000) ≤ t 19 ∧ t 19 ≤ (5001/1000)
  t20 : (121/25) ≤ t 20 ∧ t 20 ≤ (122/25)
  t21 : (5203/1000) ≤ t 21 ∧ t 21 ≤ (1307/250)
  t22 : (51/10) ≤ t 22 ∧ t 22 ≤ (257/50)

/-- Gemittelte unskalierte Uhrnorm an 16. -/
def q16 (p : ℝ) (t : ℕ → ℝ) : ℝ :=
  b3 p*(t 16 - t 0)^2 +
  b2 p*(t 16 - t 1)^2 +
  b1 p*(t 16 - t 2)^2 +
  1*(t 16 - t 15)^2

/-- Gemittelte unskalierte Uhrnorm an 19. -/
def q19 (p : ℝ) (t : ℕ → ℝ) : ℝ :=
  b4 p*(t 19 - t 0)^2 +
  b3 p*(t 19 - t 1)^2 +
  b2 p*(t 19 - t 2)^2 +
  b1 p*(t 19 - t 15)^2 +
  1*(t 19 - t 16)^2

/-- Gemittelte unskalierte Uhrnorm an 21. -/
def q21 (p : ℝ) (t : ℕ → ℝ) : ℝ :=
  b8 p*(t 21 - t 0)^2 +
  b5 p*(t 21 - t 1)^2 +
  b3 p*(t 21 - t 2)^2 +
  b2 p*(t 21 - t 15)^2 +
  b1 p*(t 21 - t 16)^2 +
  b1 p*(t 21 - t 17)^2 +
  1*(t 21 - t 19)^2 +
  b1 p*(t 21 - t 20)^2 +
  1*(t 21 - t 22)^2

noncomputable def lowerI (p : ℝ) : ℝ :=
  b3 p*(40003/10000)^2 +
  b2 p*(29997/10000)^2 +
  b1 p*(6249/3125)^2 +
  1*(3124/3125)^2

theorem lowerI_bound (p : ℝ) (t : ℕ → ℝ) (ht : Box t)
    (hb1 : 0 < b1 p)
    (hb2 : 0 < b2 p)
    (hb3 : b3 p < 0) :
    lowerI p ≤ q16 p t := by
  have g0 : (t 16 - t 0)^2 ≤ (40003/10000)^2 :=
    pow_le_pow_left₀ (by linarith only [ht.t16.1, ht.t0.2]) (by linarith only [ht.t16.2, ht.t0.1]) 2
  have w0 := mul_le_mul_of_nonpos_left g0 hb3.le
  have g1 : (29997/10000)^2 ≤ (t 16 - t 1)^2 :=
    pow_le_pow_left₀ (by norm_num) (by linarith only [ht.t16.1, ht.t1.2]) 2
  have w1 := mul_le_mul_of_nonneg_left g1 hb2.le
  have g2 : (6249/3125)^2 ≤ (t 16 - t 2)^2 :=
    pow_le_pow_left₀ (by norm_num) (by linarith only [ht.t16.1, ht.t2.2]) 2
  have w2 := mul_le_mul_of_nonneg_left g2 hb1.le
  have g15 : (3124/3125)^2 ≤ (t 16 - t 15)^2 :=
    pow_le_pow_left₀ (by norm_num) (by linarith only [ht.t16.1, ht.t15.2]) 2
  have w15 := mul_le_mul_of_nonneg_left g15 (show (0 : ℝ) ≤ 1 by norm_num)
  unfold q16 lowerI
  exact add_le_add (add_le_add (add_le_add (w0) w1) w2) w15

noncomputable def upperI19 (p : ℝ) : ℝ :=
  b4 p*(4999/1000)^2 +
  b3 p*(3999/1000)^2 +
  b2 p*(150051/50000)^2 +
  b1 p*(100051/50000)^2 +
  1*(10013/10000)^2

theorem upperI19_bound (p : ℝ) (t : ℕ → ℝ) (ht : Box t)
    (hb1 : 0 < b1 p)
    (hb2 : 0 < b2 p)
    (hb3 : b3 p < 0)
    (hb4 : b4 p < 0) :
    q19 p t ≤ upperI19 p := by
  have g0 : (4999/1000)^2 ≤ (t 19 - t 0)^2 :=
    pow_le_pow_left₀ (by norm_num) (by linarith only [ht.t19.1, ht.t0.2]) 2
  have w0 := mul_le_mul_of_nonpos_left g0 hb4.le
  have g1 : (3999/1000)^2 ≤ (t 19 - t 1)^2 :=
    pow_le_pow_left₀ (by norm_num) (by linarith only [ht.t19.1, ht.t1.2]) 2
  have w1 := mul_le_mul_of_nonpos_left g1 hb3.le
  have g2 : (t 19 - t 2)^2 ≤ (150051/50000)^2 :=
    pow_le_pow_left₀ (by linarith only [ht.t19.1, ht.t2.2]) (by linarith only [ht.t19.2, ht.t2.1]) 2
  have w2 := mul_le_mul_of_nonneg_left g2 hb2.le
  have g15 : (t 19 - t 15)^2 ≤ (100051/50000)^2 :=
    pow_le_pow_left₀ (by linarith only [ht.t19.1, ht.t15.2]) (by linarith only [ht.t19.2, ht.t15.1]) 2
  have w15 := mul_le_mul_of_nonneg_left g15 hb1.le
  have g16 : (t 19 - t 16)^2 ≤ (10013/10000)^2 :=
    pow_le_pow_left₀ (by linarith only [ht.t19.1, ht.t16.2]) (by linarith only [ht.t19.2, ht.t16.1]) 2
  have w16 := mul_le_mul_of_nonneg_left g16 (show (0 : ℝ) ≤ 1 by norm_num)
  unfold q19 upperI19
  exact add_le_add (add_le_add (add_le_add (add_le_add (w0) w1) w2) w15) w16

noncomputable def upperI21 (p : ℝ) : ℝ :=
  b8 p*(5203/1000)^2 +
  b5 p*(4203/1000)^2 +
  b3 p*(160149/50000)^2 +
  b2 p*(111401/50000)^2 +
  b1 p*(12283/10000)^2 +
  b1 p*(97/250)^2 +
  1*(229/1000)^2 +
  b1 p*(97/250)^2 +
  1*(16/125)^2

theorem upperI21_bound (p : ℝ) (t : ℕ → ℝ) (ht : Box t)
    (hb1 : 0 < b1 p)
    (hb2 : 0 < b2 p)
    (hb3 : b3 p < 0)
    (hb5 : b5 p < 0)
    (hb8 : b8 p < 0) :
    q21 p t ≤ upperI21 p := by
  have g0 : (5203/1000)^2 ≤ (t 21 - t 0)^2 :=
    pow_le_pow_left₀ (by norm_num) (by linarith only [ht.t21.1, ht.t0.2]) 2
  have w0 := mul_le_mul_of_nonpos_left g0 hb8.le
  have g1 : (4203/1000)^2 ≤ (t 21 - t 1)^2 :=
    pow_le_pow_left₀ (by norm_num) (by linarith only [ht.t21.1, ht.t1.2]) 2
  have w1 := mul_le_mul_of_nonpos_left g1 hb5.le
  have g2 : (160149/50000)^2 ≤ (t 21 - t 2)^2 :=
    pow_le_pow_left₀ (by norm_num) (by linarith only [ht.t21.1, ht.t2.2]) 2
  have w2 := mul_le_mul_of_nonpos_left g2 hb3.le
  have g15 : (t 21 - t 15)^2 ≤ (111401/50000)^2 :=
    pow_le_pow_left₀ (by linarith only [ht.t21.1, ht.t15.2]) (by linarith only [ht.t21.2, ht.t15.1]) 2
  have w15 := mul_le_mul_of_nonneg_left g15 hb2.le
  have g16 : (t 21 - t 16)^2 ≤ (12283/10000)^2 :=
    pow_le_pow_left₀ (by linarith only [ht.t21.1, ht.t16.2]) (by linarith only [ht.t21.2, ht.t16.1]) 2
  have w16 := mul_le_mul_of_nonneg_left g16 hb1.le
  have g17 : (t 21 - t 17)^2 ≤ (97/250)^2 :=
    pow_le_pow_left₀ (by linarith only [ht.t21.1, ht.t17.2]) (by linarith only [ht.t21.2, ht.t17.1]) 2
  have w17 := mul_le_mul_of_nonneg_left g17 hb1.le
  have g19 : (t 21 - t 19)^2 ≤ (229/1000)^2 :=
    pow_le_pow_left₀ (by linarith only [ht.t21.1, ht.t19.2]) (by linarith only [ht.t21.2, ht.t19.1]) 2
  have w19 := mul_le_mul_of_nonneg_left g19 (show (0 : ℝ) ≤ 1 by norm_num)
  have g20 : (t 21 - t 20)^2 ≤ (97/250)^2 :=
    pow_le_pow_left₀ (by linarith only [ht.t21.1, ht.t20.2]) (by linarith only [ht.t21.2, ht.t20.1]) 2
  have w20 := mul_le_mul_of_nonneg_left g20 hb1.le
  have g22 : (t 21 - t 22)^2 ≤ (16/125)^2 :=
    pow_le_pow_left₀ (by linarith only [ht.t21.1, ht.t22.2]) (by linarith only [ht.t21.2, ht.t22.1]) 2
  have w22 := mul_le_mul_of_nonneg_left g22 (show (0 : ℝ) ≤ 1 by norm_num)
  unfold q21 upperI21
  exact add_le_add (add_le_add (add_le_add (add_le_add (add_le_add (add_le_add (add_le_add (add_le_add (w0) w1) w2) w15) w16) w17) w19) w20) w22

noncomputable def lowerII (p : ℝ) : ℝ :=
  b3 p*(39997/10000)^2 +
  b2 p*(29997/10000)^2 +
  b1 p*(6251/3125)^2 +
  1*(3124/3125)^2

theorem lowerII_bound (p : ℝ) (t : ℕ → ℝ) (ht : Box t)
    (hb1 : b1 p < 0)
    (hb2 : 0 < b2 p)
    (hb3 : 0 < b3 p) :
    lowerII p ≤ q16 p t := by
  have g0 : (39997/10000)^2 ≤ (t 16 - t 0)^2 :=
    pow_le_pow_left₀ (by norm_num) (by linarith only [ht.t16.1, ht.t0.2]) 2
  have w0 := mul_le_mul_of_nonneg_left g0 hb3.le
  have g1 : (29997/10000)^2 ≤ (t 16 - t 1)^2 :=
    pow_le_pow_left₀ (by norm_num) (by linarith only [ht.t16.1, ht.t1.2]) 2
  have w1 := mul_le_mul_of_nonneg_left g1 hb2.le
  have g2 : (t 16 - t 2)^2 ≤ (6251/3125)^2 :=
    pow_le_pow_left₀ (by linarith only [ht.t16.1, ht.t2.2]) (by linarith only [ht.t16.2, ht.t2.1]) 2
  have w2 := mul_le_mul_of_nonpos_left g2 hb1.le
  have g15 : (3124/3125)^2 ≤ (t 16 - t 15)^2 :=
    pow_le_pow_left₀ (by norm_num) (by linarith only [ht.t16.1, ht.t15.2]) 2
  have w15 := mul_le_mul_of_nonneg_left g15 (show (0 : ℝ) ≤ 1 by norm_num)
  unfold q16 lowerII
  exact add_le_add (add_le_add (add_le_add (w0) w1) w2) w15
theorem bound_II (p : ℝ) (hl : (129/250) ≤ p) (hr : p ≤ (211/250)) :
    0 < lowerII p - 383/25 := by
  have hy : 0 ≤ p-(129/250) := sub_nonneg.mpr hl
  have hz : 0 ≤ (211/250)-p := sub_nonneg.mpr hr
  have cert : lowerII p - 383/25 =
      (1/1000000) +
      (198369820779/13784200000000)*((211/250)-p)^3 +
      (36545299496468183/13784200000000)*(p-(129/250))*((211/250)-p)^2 +
      (69496239273695497/13784200000000)*(p-(129/250))^2*((211/250)-p) +
      (14427952137559541/13784200000000)*(p-(129/250))^3 := by
    unfold lowerII b1 b2 b3
    ring
  rw [cert]
  positivity

theorem bound_I19 (p : ℝ) (hl : (19/500) ≤ p) (hr : p ≤ (277/5000)) :
    0 < 6*lowerI p - upperI19 p - 61/50 := by
  have hy : 0 ≤ p-(19/500) := sub_nonneg.mpr hl
  have hz : 0 ≤ (277/5000)-p := sub_nonneg.mpr hr
  have cert : 6*lowerI p - upperI19 p - 61/50 =
      (1/1000000) +
      (445820536189012283/1145795220)*((277/5000)-p)^4 +
      (3297368397078915977/2864488050)*(p-(19/500))*((277/5000)-p)^3 +
      (4334675247610382269/3819317400)*(p-(19/500))^2*((277/5000)-p)^2 +
      (106828557142705177967/286448805000)*(p-(19/500))^3*((277/5000)-p) +
      (337524153506957567/11457952200000)*(p-(19/500))^4 := by
    unfold lowerI upperI19 b1 b2 b3 b4
    ring
  rw [cert]
  positivity

theorem bound_I21 (p : ℝ) (hl : (19/500) ≤ p) (hr : p ≤ (277/5000)) :
    0 < 16*lowerI p - upperI21 p - 41/25 := by
  have hy : 0 ≤ p-(19/500) := sub_nonneg.mpr hl
  have hz : 0 ≤ (277/5000)-p := sub_nonneg.mpr hr
  have cert : 16*lowerI p - upperI21 p - 41/25 =
      (1/1000000) +
      (16403191595085295237174677821300/1094038905145707)*((277/5000)-p)^8 +
      (4237387810620336832752439486160/40519959449841)*(p-(19/500))*((277/5000)-p)^7 +
      (341939986609241894471766379437196/1094038905145707)*(p-(19/500))^2*((277/5000)-p)^6 +
      (2838365498001964328214617035578068/5470194525728535)*(p-(19/500))^3*((277/5000)-p)^5 +
      (1884569237623572367135319673246337/3646796350485690)*(p-(19/500))^4*((277/5000)-p)^4 +
      (42224893161199090720470910070278213/136754863143213375)*(p-(19/500))^5*((277/5000)-p)^3 +
      (280283819656111671867401678605076579/2735097262864267500)*(p-(19/500))^6*((277/5000)-p)^2 +
      (66443180083674537720097940078684417/4558495438107112500)*(p-(19/500))^7*((277/5000)-p) +
      (601642944307517108613387865212133/1094038905145707000000)*(p-(19/500))^8 := by
    unfold lowerI upperI21 b1 b2 b3 b5 b8
    ring
  rw [cert]
  positivity


/-- Die gemeinsame Skalierung kann die Uhrnormen in beiden Fenstern nicht retten. -/
theorem split_bounds (p : ℝ) (t : ℕ → ℝ) (ht : Box t)
    (hp : 0 ≤ p) (hu : p ≤ 1) (hs : Signature16 p) :
    (q19 p t - 6*q16 p t < -61/50 ∧ q21 p t - 16*q16 p t < -41/25) ∨
    383/25 < q16 p t := by
  rcases windows p hp hu hs with ⟨hl, hr, h1, h2, h3⟩ | ⟨hl, hr, h1, h2, h3⟩
  · left
    have ql := lowerI_bound p t ht h1 h2 h3
    have h4 := neg_pos.mp (b4_low p hl hr)
    have h5 := neg_pos.mp (b5_low p hl hr)
    have h8 := neg_pos.mp (b8_low p hl hr)
    constructor
    · linarith only [ql, upperI19_bound p t ht h1 h2 h3 h4, bound_I19 p hl hr]
    · linarith only [ql, upperI21_bound p t ht h1 h2 h3 h5 h8, bound_I21 p hl hr]
  · right
    linarith only [lowerII_bound p t ht h1 h2 h3, bound_II p hl hr]

/-- Normfehler unabhängig vom Ursprung der beiden quadratischen Momente. -/
theorem error_floor (u v a : ℝ) (ha : 0 < a)
    (h : v < 16*u ∨ 0 < u) :
    15/17 < max |1 + a*u| |1 + a*v| := by
  by_contra! bad
  obtain ⟨left, right⟩ := max_le_iff.mp bad
  have upper := (abs_le.mp left).2
  have lower := (abs_le.mp right).1
  rcases h with ratio | pos
  · linarith only [upper, lower, mul_lt_mul_of_pos_left ratio ha]
  · linarith only [upper, mul_pos ha pos]

/-- Satz für alle Wahrscheinlichkeiten und jede gemeinsame positive Skala.
Die Box enthält die von der X6-Gleichung zugelassenen Zeiten als Voraussetzung. -/
theorem clock_obstruction (p a : ℝ) (t : ℕ → ℝ) (ht : Box t)
    (hp : 0 ≤ p) (hu : p ≤ 1) (hs : Signature16 p) (ha : 0 < a) :
    15/17 < max |1 + a*q16 p t| |1 + a*q21 p t| := by
  apply error_floor _ _ _ ha
  rcases split_bounds p t ht hp hu hs with h | h
  · left
    linarith only [h.2]
  · right
    linarith only [h]

/-! ## Kopplung an die Binomialverteilung und die 4D-Kongruenz -/

/-- Punktwahrscheinlichkeit für genau m überlebende Zwischenereignisse. -/
def pmf (p : ℝ) (n m : ℕ) : ℝ :=
  (n.choose m : ℝ) * p^m * (1-p)^(n-m)

/-- Die Faktoren für das Überleben des Vorgängers und für die gemeinsame
Normierung werden in die positive Skala a aufgenommen. -/
def beta (p : ℝ) (n : ℕ) : ℝ :=
  pmf p n 0 - 9*pmf p n 1 + 16*pmf p n 2 - 8*pmf p n 3

theorem binomial_identities (p : ℝ) :
    beta p 0 = 1 ∧ beta p 1 = b1 p ∧ beta p 2 = b2 p ∧ beta p 3 = b3 p ∧
    beta p 4 = b4 p ∧ beta p 5 = b5 p ∧ beta p 8 = b8 p := by
  norm_num [beta, pmf, b1, b2, b3, b4, b5, b8, Nat.choose]
  all_goals repeat' apply And.intro
  all_goals ring

def weights16 (p a : ℝ) : Schicht.Four :=
  ⟨a*beta p 0, a*beta p 1, a*beta p 2, a*beta p 3⟩

/-- Die geforderte Signatur folgt aus einer reellen 4×4-Kongruenz. -/
theorem sign_from_congruence (p a : ℝ) (A : Schicht.Array4) (ha : 0 < a)
    (h : Schicht.Lorentz A (weights16 p a)) : Signature16 p := by
  have neg (x : ℝ) : a*x < 0 ↔ x < 0 := by
    simpa only [mul_zero] using (mul_lt_mul_iff_right₀ ha : a*x < a*0 ↔ x < 0)
  have signs := Schicht.lorentz_signs h
  obtain ⟨e0, e1, e2, e3, _, _, _⟩ := binomial_identities p
  simpa only [Schicht.OneNegative, weights16, e0, e1, e2, e3, Signature16,
    mul_pos_iff_of_pos_left ha, neg, one_pos, not_lt_of_ge zero_le_one,
    false_and, true_and, false_or] using signs

/-- Endgültiger Ausschluss mit den expliziten vier Schichtgewichten an 16.
Es wird keine Intervallgrenze für einen Bernstein-Koeffizienten vorausgesetzt. -/
theorem lorentz_clock_obstruction (p a : ℝ) (t : ℕ → ℝ) (A : Schicht.Array4)
    (ht : Box t) (hp : 0 ≤ p) (hu : p ≤ 1) (ha : 0 < a)
    (h : Schicht.Lorentz A (weights16 p a)) :
    15/17 < max |1 + a*q16 p t| |1 + a*q21 p t| :=
  clock_obstruction p a t ht hp hu (sign_from_congruence p a A ha h) ha
end X6.Mittel
