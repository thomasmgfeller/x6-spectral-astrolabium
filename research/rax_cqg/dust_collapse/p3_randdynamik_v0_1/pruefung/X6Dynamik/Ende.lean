-- SPDX-License-Identifier: Apache-2.0
import X6Dynamik.Kette

/-!
# Notwendiger Impulssprung am letzten Ereignis

Die Spalte bei 10 geht als ausdrückliche Annahme ein. Der Nachweis benötigt
keine Gleichungen bei 7, 8 oder 9. Die drei Endwerte t10, w10 und q10 werden
frei variiert. Ein vorgegebener Anschluss kann den Impuls k m b eintragen.
-/
namespace X6Dynamik.Ende
open X6Dynamik.Kette X6Dynamik.Glied
noncomputable section

structure Past where
  t14 : ℝ
  t18 : ℝ
  t19 : ℝ
  t22 : ℝ

structure Window (x : Point) (t : Past) : Prop where
  h14 : t.t14 ≤ x.t7
  h18 : t.t18 ≤ x.t7
  h19 : 8/5 ≤ x.t7 - t.t19
  h22 : t.t22 ≤ x.t7
  h8 : x.t7 < x.t8
  h9 : x.t8 < x.t9
  h10 : x.t9 < x.t10

def G (x : Point) (t : Past) : ℝ :=
  (x.t10-x.t9) - 9*(x.t10-x.t8) + 16*(x.t10-x.t7) -
    8*((x.t10-t.t14)+(x.t10-t.t18)+(x.t10-t.t19)+(x.t10-t.t22))

def F (x : Point) (t : Past) : ℝ :=
  19 + (x.t10-x.t9)^2 - 9*(x.t10-x.t8)^2 + 16*(x.t10-x.t7)^2 -
    8*((x.t10-t.t14)^2+(x.t10-t.t18)^2+(x.t10-t.t19)^2+(x.t10-t.t22)^2)

/-- 10 ist ein Endereignis der ursprünglichen Ordnung. -/
structure Column (x : Point) (t : Past) (a : Old) : Prop where
  time : a.J10 = -x.w10 * G x t
  weight : a.A10 = -F x t / 2

/-- Lokale Gleichungen mit freiem q10 und Anschlussimpuls P11. -/
structure Terminal (s : ℝ) (a : Old) (u : Flux) : Prop where
  time : a.J10 + u.f10 = 0
  weight : a.A10 + u.g10/s = 0
  field : u.P10 - u.P11 = u.f10 + u.g10

variable {x : Point} {t : Past} {a : Old} {u : Flux} {s k m a₀ b₀ : ℝ}

theorem linear_bound (h : Window x t) :
    G x t < -16*(x.t10-x.t7) - 8*(x.t10-x.t8) - 64/5 := by
  unfold G
  linarith only [h.h9, h.h14, h.h18, h.h19, h.h22]

theorem quadratic_bound (h : Window x t) :
    F x t < -16*(x.t10-x.t7)^2 - 8*(x.t10-x.t8)^2 - 128/5*(x.t10-x.t7) - 37/25 := by
  have z : 0 < x.t10-x.t9 := sub_pos.mpr h.h10
  have d : 0 < x.t10-x.t7 := sub_pos.mpr (h.h8.trans (h.h9.trans h.h10))
  have j : (x.t10-x.t9)^2 < (x.t10-x.t8)^2 :=
    pow_lt_pow_left₀ (sub_lt_sub_left h.h9 _) z.le (by decide)
  have aux (v : ℝ) (hv : v ≤ x.t7) : (x.t10-x.t7)^2 ≤ (x.t10-v)^2 :=
    pow_le_pow_left₀ d.le (sub_le_sub_left hv _) 2
  have r : (x.t10-x.t7+8/5)^2 ≤ (x.t10-t.t19)^2 :=
    pow_le_pow_left₀ (by linarith only [d]) (by linarith only [h.h19]) 2
  unfold F
  linarith only [j, r, aux _ h.h14, aux _ h.h18, aux _ h.h22]

theorem column_bounds (h : Window x t) : G x t < -64/5 ∧ F x t < -37/25 := by
  have d : 0 < x.t10-x.t7 := sub_pos.mpr (h.h8.trans (h.h9.trans h.h10))
  have e : 0 < x.t10-x.t8 := sub_pos.mpr (h.h9.trans h.h10)
  constructor
  · linarith only [linear_bound h,d,e]
  · linarith only [quadratic_bound h,d,sq_nonneg (x.t10-x.t7),sq_nonneg (x.t10-x.t8)]

theorem reactions (h : Window x t) (c : Column x t a) (hw : 0 < x.w10) :
    64/5*x.w10 < a.J10 ∧ 37/50 < a.A10 := by
  obtain ⟨g,f⟩ := column_bounds h
  rw [c.time,c.weight]
  constructor
  · linarith only [mul_lt_mul_of_pos_left g hw]
  · linarith only [f]

theorem forces (hs : 0 < s) (h : Terminal s a u) :
    u.f10 = -a.J10 ∧ u.g10 = -s*a.A10 := by
  constructor
  · linarith only [h.time]
  · have e : u.g10/s = -a.A10 := by linarith only [h.weight]
    rw [(div_eq_iff hs.ne').mp e]
    ring

theorem jump (h : Window x t) (c : Column x t a) (hw : 0 < x.w10)
    (hs : 0 < s) (l : Terminal s a u) :
    64/5*x.w10 + 37/50*s < u.P11 - u.P10 := by
  obtain ⟨j,b⟩ := reactions h c hw
  obtain ⟨f,g⟩ := forces hs l
  linarith only [j,mul_lt_mul_of_pos_left b hs,l.field,f,g]

theorem magnitude (h : Window x t) (c : Column x t a) (hw : 0 < x.w10)
    (hs : 0 < s) (l : Terminal s a u) :
    u.P10 - u.P11 < 0 ∧ 64/5*x.w10 + 37/50*s < |u.P10-u.P11| := by
  have d := jump h c hw hs l
  have neg : u.P10-u.P11 < 0 := by linarith only [d,hw,hs]
  rw [abs_of_neg neg, neg_sub]
  exact ⟨neg,d⟩

theorem terminal (l : Equations s a u) : Terminal s a u :=
  ⟨l.t10, l.w10, by linarith only [l.q10]⟩

/-- Der notwendige Sprung gilt für jeden Anfangswert a₀ und jede Steigung b₀. -/
theorem required (h : Window x t) (c : Column x t a) (hw : 0 < x.w10)
    (hs : 0 < s) (l : Terminal s a (flux k m s a₀ b₀ x)) :
    64/5*x.w10 + 37/50*s < k*m*(b₀ - (x.q10-x.q9)) := by
  rw [mul_sub]
  exact jump h c hw hs l

theorem static_impossible (h : Window x t) (c : Column x t a) (hw : 0 < x.w10)
    (hs : 0 < s) (k a₀ b₀ : ℝ) : ¬ Terminal s a (flux k 0 s a₀ b₀ x) := by
  intro l
  have z := required h c hw hs l
  linarith only [z,hw,hs]

/-- Keine stationäre Gesamtvariation für das algebraische Modell. -/
theorem no_stationarity (h : Window x t) (c : Column x t a) (hw : 0 < x.w10)
    (hs : 0 < s) (k a₀ b₀ : ℝ) :
    ¬ ∀ v : Point, combined s a (flux k 0 s a₀ b₀ x) v = 0 := by
  intro full
  exact static_impossible h c hw hs k a₀ b₀ (terminal ((stationary_iff _ _ _).mp full))

/-- Bei endlichem Restfehler ε der drei Endgleichungen und ohne Impulssprung
ist ε streng positiv. Die Gewichtsgleichung trägt den Faktor s. -/
theorem residual_floor (h : Window x t) (c : Column x t a) (hw : 0 < x.w10)
    (hs : 0 < s) (zero : u.P10 = u.P11) {ε : ℝ}
    (ht : |a.J10 + u.f10| ≤ ε) (hg : |a.A10 + u.g10/s| ≤ ε)
    (hq : |u.P10-u.P11-u.f10-u.g10| ≤ ε) :
    (64/5*x.w10 + 37/50*s)/(2+s) < ε := by
  obtain ⟨j,b⟩ := reactions h c hw
  have tg := mul_le_mul_of_nonneg_left (le_trans (le_abs_self _) hg) hs.le
  rw [mul_add, mul_div_cancel₀ _ hs.ne'] at tg
  rw [zero,sub_self] at hq
  rw [div_lt_iff₀ (by linarith only [hs] : 0 < 2+s)]
  linarith only [j,mul_lt_mul_of_pos_left b hs,tg,
    le_trans (le_abs_self _) ht,le_trans (le_abs_self _) hq]

/-- Bei Nullfluss und positivem k m muss der Skalar im letzten Schritt fallen. -/
theorem free_end (h : Window x t) (c : Column x t a) (hw : 0 < x.w10)
    (hs : 0 < s) (hk : 0 < k) (hm : 0 < m)
    (l : Equations s a (flux k m s a₀ 0 x)) :
    (64/5*x.w10 + 37/50*s)/(k*m) < x.q9-x.q10 := by
  have d := required h c hw hs (terminal l)
  rw [div_lt_iff₀ (mul_pos hk hm)]
  linarith only [d]

end
end X6Dynamik.Ende
