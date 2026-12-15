-- SPDX-License-Identifier: Apache-2.0
import X6Dynamik.Kette

/-!
# Rückwärtseinsetzen aus den Uhrdaten der Kette

Die Eingabe enthält die drei Zeitdifferenzen, die drei Gewichtsableitungen
der alten Wirkung und sechs Schnittkoeffizienten. Bei festen Kopplungen
lassen sich alle zwölf Zahlen allein aus den Zeiten berechnen. Als
Voraussetzungen werden die drei Gleichungen der über den jeweiligen
Kettenrest summierten Zeitreaktionen ausdrücklich genannt.
-/
namespace X6Dynamik.Auslese
open X6Dynamik.Kette X6Dynamik.Glied
noncomputable section

structure Data where
  d8 : ℝ
  d9 : ℝ
  d10 : ℝ
  A8 : ℝ
  A9 : ℝ
  A10 : ℝ
  D88 : ℝ
  D89 : ℝ
  D810 : ℝ
  D99 : ℝ
  D910 : ℝ
  D1010 : ℝ

/-- Fehlende Kopplungen haben Wert null. Im Schnitt i entfallen die
internen Beiträge der Knoten i bis j−1 aus der Spalte j. -/
def coeff (n : ℕ) (c : ℕ → ℕ → ℝ) (t : ℕ → ℝ) (i j : ℕ) : ℝ :=
  ∑ l ∈ Finset.range n, if i ≤ l ∧ l < j then 0 else c l j * (t j - t l)

def amplitude (n : ℕ) (c : ℕ → ℕ → ℝ) (t : ℕ → ℝ) (j : ℕ) : ℝ :=
  -(19 + ∑ l ∈ Finset.range n, c l j * (t j - t l)^2) / 2

def ofTimes (n : ℕ) (c : ℕ → ℕ → ℝ) (t : ℕ → ℝ) : Data :=
  let A := amplitude n c t
  let D := coeff n c t
  ⟨t 8 - t 7, t 9 - t 8, t 10 - t 9, A 8, A 9, A 10,
    D 8 8, D 8 9, D 8 10, D 9 9, D 9 10, D 10 10⟩

/-- Der Nullpunkt der Uhr geht in keine Eingabe ein. -/
theorem translation (n : ℕ) (c : ℕ → ℕ → ℝ) (t : ℕ → ℝ) (z : ℝ) :
    ofTimes n c (fun i => t i + z) = ofTimes n c t := by
  simp only [ofTimes, amplitude, coeff, add_sub_add_right_eq_sub]

structure Cuts (d : Data) (a : Old) (x : Point) : Prop where
  t8 : d.d8 = x.t8-x.t7
  t9 : d.d9 = x.t9-x.t8
  t10 : d.d10 = x.t10-x.t9
  w8 : d.A8 = a.A8
  w9 : d.A9 = a.A9
  w10 : d.A10 = a.A10
  cut8 : -(a.J8+a.J9+a.J10) = d.D88*x.w8 + d.D89*x.w9 + d.D810*x.w10
  cut9 : -(a.J9+a.J10) = d.D99*x.w9 + d.D910*x.w10
  cut10 : -a.J10 = d.D1010*x.w10

structure Regular (k s : ℝ) (d : Data) : Prop where
  d8 : k/s - d.D88 ≠ 0
  d9 : k/s - d.D99 ≠ 0
  d10 : k/s - d.D1010 ≠ 0

structure Reading where
  w8 : ℝ
  w9 : ℝ
  w10 : ℝ
  q8 : ℝ
  q9 : ℝ
  q10 : ℝ

def hidden (x : Point) : Reading := ⟨x.w8, x.w9, x.w10, x.q8, x.q9, x.q10⟩

def recover (k s : ℝ) (d : Data) : Reading :=
  let w10 := (k*d.d10 + s*d.A10) / (k/s - d.D1010)
  let w9 := (k*d.d9 + s*d.A9 + d.D910*w10) / (k/s - d.D99)
  let w8 := (k*d.d8 + s*d.A8 + d.D89*w9 + d.D810*w10) / (k/s - d.D88)
  ⟨w8, w9, w10, w8/s - 1 - s*d.A8/k, w9/s - 1 - s*d.A9/k, w10/s - 1 - s*d.A10/k⟩

def mass (s : ℝ) (d : Data) (v : Reading) : ℝ :=
  (2*v.q9 - (d.d9-1) - (v.w9/s-1)) / (2*v.q9 - v.q8 - v.q10)

variable {s k m a₀ b₀ : ℝ} {x : Point} {a : Old} {d : Data}

/-- Die Differenz der beiden Kräfte beseitigt das unbekannte Feld q. -/
theorem eliminate {q w u A : ℝ} (hg : force k q (w/s-1) = -s*A) :
    k/s*w = k*u + s*A + force k q (u-1) := by
  unfold force at *
  simp only [div_eq_mul_inv] at *
  linarith only [hg]

/-- Die drei Zeilen vor jeder Division, auch bei singulärer Diagonale gültig. -/
theorem triangular (hs : 0 < s) (h : Equations s a (flux k m s a₀ b₀ x))
    (c : Cuts d a x) :
    (k/s - d.D1010)*x.w10 = k*d.d10 + s*d.A10 ∧
    (k/s - d.D99)*x.w9 = k*d.d9 + s*d.A9 + d.D910*x.w10 ∧
    (k/s - d.D88)*x.w8 = k*d.d8 + s*d.A8 + d.D89*x.w9 + d.D810*x.w10 := by
  obtain ⟨f8, f9, f10, _, _⟩ := telescope h
  obtain ⟨g8, g9, g10⟩ := weights hs h
  rw [c.cut8] at f8
  rw [c.cut9] at f9
  rw [c.cut10] at f10
  simp only [flux] at f8 f9 f10 g8 g9 g10
  rw [c.t8, c.t9, c.t10, c.w8, c.w9, c.w10]
  refine ⟨?_, ?_, ?_⟩
  · linarith only [eliminate (u := x.t10-x.t9) g10, f10]
  · linarith only [eliminate (u := x.t9-x.t8) g9, f9]
  · linarith only [eliminate (u := x.t8-x.t7) g8, f8]

theorem field_value {q w A : ℝ} (hk : 0 < k)
    (hg : force k q (w/s-1) = -s*A) :
    w/s - 1 - s*A/k = q := by
  unfold force at hg
  rw [sub_eq_iff_eq_add', ← sub_eq_iff_eq_add, eq_div_iff hk.ne']
  linarith only [hg]

theorem reconstruct (hs : 0 < s) (hk : 0 < k) (h : Equations s a (flux k m s a₀ b₀ x))
    (c : Cuts d a x) (hd : Regular k s d) : recover k s d = hidden x := by
  obtain ⟨u10, u9, u8⟩ := triangular hs h c
  obtain ⟨g8, g9, g10⟩ := weights hs h
  simp only [flux] at g8 g9 g10
  have h10 := (div_eq_iff hd.d10).mpr (u10.symm.trans (mul_comm _ _))
  have h9 := (div_eq_iff hd.d9).mpr (u9.symm.trans (mul_comm _ _))
  have h8 := (div_eq_iff hd.d8).mpr (u8.symm.trans (mul_comm _ _))
  simp only [recover, h10, h9, h8]
  rw [c.w8, c.w9, c.w10, field_value hk g8, field_value hk g9, field_value hk g10]
  rfl

/-- Die innere Feldgleichung enthält weder den Wert bei 7 noch den Endimpuls. -/
theorem middle (hk : 0 < k) (h : Equations s a (flux k m s a₀ b₀ x)) :
    m*(2*x.q9-x.q8-x.q10) = 2*x.q9 - (x.t9-x.t8-1) - (x.w9/s-1) := by
  have e := h.q9
  simp only [flux, momentum, force] at e
  apply mul_left_cancel₀ hk.ne'
  linarith only [e]

theorem identify (hs : 0 < s) (hk : 0 < k) (h : Equations s a (flux k m s a₀ b₀ x))
    (c : Cuts d a x) (hd : Regular k s d) (hn : 2*x.q9-x.q8-x.q10 ≠ 0) :
    mass s d (recover k s d) = m := by
  rw [reconstruct hs hk h c hd]
  simp only [mass, hidden, c.t9]
  exact (div_eq_iff hn).mpr (middle hk h).symm

/-- Bei verschwindender zweiter Differenz ist auch der Zähler null. -/
theorem degenerate (hk : 0 < k) (h : Equations s a (flux k m s a₀ b₀ x))
    (hz : 2*x.q9-x.q8-x.q10 = 0) :
    2*x.q9 - (x.t9-x.t8-1) - (x.w9/s-1) = 0 := by
  rw [← middle hk h, hz, mul_zero]

end
end X6Dynamik.Auslese
