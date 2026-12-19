/- SPDX-License-Identifier: Apache-2.0
   X6-SCALE. Entwurf mit Mathlib. Stand der Auslieferung UNGEPRÜFT.
   Reihenfolge der Zeilen 11, 12, 13, 14, 18, 7.
   d und w bezeichnen Differenzen zweier Fortsetzungen.
   d_j entspricht der Differenz der Produkte w_j t_j.
-/
import Mathlib

namespace X6.A7Six

theorem twoRows (a b s t : ℝ) (hst : s ≠ t)
    (hs : a - s * b = 0) (ht : a - t * b = 0) :
    a = 0 ∧ b = 0 := by
  have hprod : (s - t) * b = 0 := by
    linear_combination ht - hs
  have hb : b = 0 :=
    (mul_eq_zero.mp hprod).resolve_left (sub_ne_zero.mpr hst)
  rw [hb, mul_zero, sub_zero] at hs
  exact ⟨hs, hb⟩

/-- Trivialer Kern der in N25 und N26 verwendeten sechs Zeilen.
    Die drei Ungleichheiten der Zeiten sind explizite Hypothesen. -/
theorem homogeneous
    (t11 t12 t13 t14 t18 t7 d8 d9 d10 w8 w9 w10 : ℝ)
    (hA : t12 ≠ t13) (hB : t14 ≠ t18) (hC : t11 ≠ t7)
    (h11 : (-8 * d8) - t11 * (-8 * w8) = 0)
    (h12 : (16 * d8 - 8 * d9) - t12 * (16 * w8 - 8 * w9) = 0)
    (h13 : (16 * d8 - 8 * d9) - t13 * (16 * w8 - 8 * w9) = 0)
    (h14 : (-9 * d8 + 16 * d9 - 8 * d10) -
      t14 * (-9 * w8 + 16 * w9 - 8 * w10) = 0)
    (h18 : (-9 * d8 + 16 * d9 - 8 * d10) -
      t18 * (-9 * w8 + 16 * w9 - 8 * w10) = 0)
    (h7 : (d8 - 9 * d9 + 16 * d10) -
      t7 * (w8 - 9 * w9 + 16 * w10) = 0) :
    d8 = 0 ∧ d9 = 0 ∧ d10 = 0 ∧ w8 = 0 ∧ w9 = 0 ∧ w10 = 0 := by
  obtain ⟨dA, wA⟩ := twoRows _ _ t12 t13 hA h12 h13
  obtain ⟨dB, wB⟩ := twoRows _ _ t14 t18 hB h14 h18
  have r11 : d8 - t11 * w8 = 0 := by
    linear_combination (-1 / 8 : ℝ) * h11
  have r7 : d8 - t7 * w8 = 0 := by
    linear_combination (1 / 29 : ℝ) * h7 + (23 / 232 : ℝ) * dA +
      (2 / 29 : ℝ) * dB - (23 * t7 / 232) * wA - (2 * t7 / 29) * wB
  obtain ⟨d0, w0⟩ := twoRows d8 w8 t11 t7 hC r11 r7
  have d1 : d9 = 0 := by
    linear_combination 2 * d0 - (1 / 8 : ℝ) * dA
  have w1 : w9 = 0 := by
    linear_combination 2 * w0 - (1 / 8 : ℝ) * wA
  have d2 : d10 = 0 := by
    linear_combination (-9 / 8 : ℝ) * d0 + 2 * d1 - (1 / 8 : ℝ) * dB
  have w2 : w10 = 0 := by
    linear_combination (-9 / 8 : ℝ) * w0 + 2 * w1 - (1 / 8 : ℝ) * wB
  exact ⟨d0, d1, d2, w0, w1, w2⟩

/-- Nach dem Gewichtsvergleich folgt die Gleichheit der Zeiten. -/
theorem recoverTime (w t u : ℝ) (hw : 0 < w) (hd : w * t - w * u = 0) :
    t = u := by
  rw [← mul_sub] at hd
  exact sub_eq_zero.mp ((mul_eq_zero.mp hd).resolve_left (ne_of_gt hw))

/-- Konkrete reelle Vorzeichen- und Betragssymmetrie. -/
theorem swapSigns (a b : ℝ) : a - b = -(b - a) ∧ |a - b| = |b - a| := by
  exact ⟨(neg_sub b a).symm, abs_sub_comm a b⟩

#print axioms twoRows
#print axioms homogeneous
#print axioms recoverTime
#print axioms swapSigns

end X6.A7Six
