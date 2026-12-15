-- SPDX-License-Identifier: Apache-2.0
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

/-!
# Rekonstruktion aus Zeitreaktionen

Die sechs Gleichungen sind Voraussetzungen über die noch fehlenden Beiträge
zu den Zeitreaktionen. Die Messfunktionen benutzen nur die Residuen r und die
Uhrabstände d zum Ereignis 7. Bei 8 kommt der bereits abgelesene Abstand x
hinzu. Die ersten Momente u, v, z sind auf die Uhr bei 7 bezogen.
-/

namespace X6Kausal.Inversion
noncomputable section

structure Rows (r d : ℕ → ℝ) (u a v b z g : ℝ) : Prop where
  h11 : r 11 = -8 * (u + d 11 * a)
  h12 : r 12 = (16*u-8*v) + d 12 * (16*a-8*b)
  h13 : r 13 = (16*u-8*v) + d 13 * (16*a-8*b)
  h14 : r 14 = (-9*u+16*v-8*z) + d 14 * (-9*a+16*b-8*g)
  h18 : r 18 = (-9*u+16*v-8*z) + d 18 * (-9*a+16*b-8*g)
  h7 : r 7 = u-9*v+16*z

structure Pair where
  w8 : ℝ
  w9 : ℝ
  x : ℝ
  y : ℝ
  contrast : ℝ

structure Full where
  pair : Pair
  w10 : ℝ
  t10 : ℝ

def target (a b x y : ℝ) : Pair := ⟨a, b, x, y, (a-b)/(a+b)⟩

def fit (d e r s : ℝ) : ℝ × ℝ :=
  let m := (r-s)/(d-e)
  (r-d*m, m)

/-- Bei 7 benötigt nur die absolute Zeit des Ereignisses 10 den Ursprung t7. -/
def look7 (r d : ℕ → ℝ) (t7 : ℝ) : Full :=
  let pm := fit (d 12) (d 13) (r 12) (r 13)
  let qh := fit (d 14) (d 18) (r 14) (r 18)
  let u := (r 7 + 23/8 * pm.1 + 2 * qh.1) / 29
  let a := (-r 11/8-u)/d 11
  let b := 2*a-pm.2/8
  let v := 2*u-pm.1/8
  let z := (23*u-2*pm.1-qh.1)/8
  let g := (23*a-2*pm.2-qh.2)/8
  ⟨target a b (u/a) (v/b), g, t7+z/g⟩

/-- Bei 8 ersetzen der gemessene Abstand x und eine einzelne Zeile die zweite
Gerade und die Bilanz bei 7. -/
def look8 (r d : ℕ → ℝ) (x : ℝ) : Pair :=
  let pm := fit (d 12) (d 13) (r 12) (r 13)
  let a := -r 11/(8*(x+d 11))
  let u := x*a
  let b := 2*a-pm.2/8
  let v := 2*u-pm.1/8
  target a b x (v/b)

theorem fit_exact {d e r s p m : ℝ} (hd : d ≠ e)
    (hr : r = p+d*m) (hs : s = p+e*m) : fit d e r s = (p,m) := by
  have he : (r-s)/(d-e) = m := by
    rw [div_eq_iff (sub_ne_zero.mpr hd), hr, hs]
    ring
  simp only [fit, he]
  rw [hr, add_sub_cancel_right]

variable {r d : ℕ → ℝ} {a b g x y t u v z : ℝ}

/-- Rückgewinnung beider Gewichte und Uhrabstände sowie der Zeit und des
Gewichts bei 10. Für einen physikalischen Kontrast verlangt man a,b positiv. -/
theorem exact7 (t7 : ℝ) (h : Rows r d (a*x) a (b*y) b (g*t) g)
    (hd : d 11 ≠ 0) (hp : d 12 ≠ d 13) (hq : d 14 ≠ d 18)
    (ha : a ≠ 0) (hb : b ≠ 0) (hg : g ≠ 0) :
    look7 r d t7 = ⟨target a b x y, g, t7+t⟩ := by
  have hu : (r 7 + 23/8 * (16*(a*x)-8*(b*y)) +
      2 * (-9*(a*x)+16*(b*y)-8*(g*t))) / 29 = a*x := by
    rw [h.h7]
    ring
  have hw : (-r 11/8-a*x)/d 11 = a := by
    rw [div_eq_iff hd, h.h11]
    ring
  have hw9 : 2*a-(16*a-8*b)/8 = b := by ring
  have hv : 2*(a*x)-(16*(a*x)-8*(b*y))/8 = b*y := by ring
  have hw10 : (23*a-2*(16*a-8*b)-(-9*a+16*b-8*g))/8 = g := by ring
  have hz : (23*(a*x)-2*(16*(a*x)-8*(b*y))-(-9*(a*x)+16*(b*y)-8*(g*t)))/8 =
      g*t := by ring
  simp only [look7, fit_exact hp h.h12 h.h13, fit_exact hq h.h14 h.h18,
    hu, hw, hw9, hv, hw10, hz, mul_div_cancel_left₀ _ ha,
    mul_div_cancel_left₀ _ hb, mul_div_cancel_left₀ _ hg]

/-- Die verkürzte Rekonstruktion benötigt nur drei Restgleichungen. -/
theorem exact8 (h11 : r 11 = -8 * (a*x + d 11 * a))
    (h12 : r 12 = (16*(a*x)-8*(b*y)) + d 12 * (16*a-8*b))
    (h13 : r 13 = (16*(a*x)-8*(b*y)) + d 13 * (16*a-8*b))
    (hd : x + d 11 ≠ 0) (hp : d 12 ≠ d 13) (hb : b ≠ 0) :
    look8 r d x = target a b x y := by
  have hw : -r 11/(8*(x+d 11)) = a := by
    rw [div_eq_iff (mul_ne_zero (by norm_num : (8:ℝ) ≠ 0) hd), h11]
    ring
  have hw9 : 2*a-(16*a-8*b)/8 = b := by ring
  have hv : 2*(x*a)-(16*(a*x)-8*(b*y))/8 = b*y := by ring
  simp only [look8, fit_exact hp h12 h13, hw, hw9, hv, mul_div_cancel_left₀ _ hb]

/-- Auf den fünf Zeilen ohne die Bilanz 7 bleibt eine freie Richtung.
Dies ist eine algebraische Aussage über diese Zeilen und allein noch keine
Familie stationärer Lösungen der gesamten Dynamik. -/
theorem free_direction (h : Rows r d u a v b z g) (δ : ℝ) :
    let e := -(d 11)*δ
    Rows (fun i => if i = 7 then r 7 + 29*e else r i) d
      (u+e) (a+δ) (v+2*e) (b+2*δ) (z+23/8*e) (g+23/8*δ) := by
  dsimp only
  constructor <;> norm_num
  · rw [h.h11]
    ring
  · rw [h.h12]
    ring
  · rw [h.h13]
    ring
  · rw [h.h14]
    ring
  · rw [h.h18]
    ring
  · rw [h.h7]
    ring

end
end X6Kausal.Inversion
