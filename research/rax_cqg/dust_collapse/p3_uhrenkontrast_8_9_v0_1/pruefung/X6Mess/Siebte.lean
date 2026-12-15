-- SPDX-License-Identifier: Apache-2.0
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-!
# Lokale Auslese aus der Zeitgleichung an 7

u, v, y sind die Zeitabstände von 7 zu 8, 9 und 10. a ist der
Abstand zur Sollzeit. G ist die gegebene Eingangssumme an 7.
Die lokale Gleichung J7 = K a wird vorausgesetzt. Die Aussagen über
Mehrdeutigkeit und Tausch betreffen allein diese Zeile bei festen Zeiten.
Die veränderten Gewichte müssen keine weiteren X6-Zeilen lösen.
-/
namespace X6Mess.Siebte
noncomputable section

def J7 (u v y G w7 w8 w9 w10 : ℝ) :=
  w8*u - 9*w9*v + 16*w10*y - w7*G

def numerator (u v y a G K w7 s w10 : ℝ) :=
  2*(K*a+w7*G-16*w10*y) - (u-9*v)*s

def readout (u v y a G K w7 s w10 : ℝ) :=
  numerator u v y a G K w7 s w10 / (u+9*v)

def admissible (w : ℝ) : Prop := 0 < w ∧ w < 1

variable {u v y a G K w7 w8 w9 w10 s : ℝ}

theorem denominator_pos (hu : 0 < u) (hv : u < v) : 0 < u+9*v := by
  linarith

/-- Exakte Residuenidentität, auch ausserhalb der stationären Lösung. -/
theorem residual (u v y a G K w7 w8 w9 w10 : ℝ) :
    numerator u v y a G K w7 (w8+w9) w10 - (u+9*v)*(w8-w9) =
      2*(K*a - J7 u v y G w7 w8 w9 w10) := by
  unfold numerator J7
  ring

theorem inversion_iff (hu : 0 < u) (hv : u < v) (hs : w8+w9 = s) :
    J7 u v y G w7 w8 w9 w10 = K*a ↔
      w8-w9 = readout u v y a G K w7 s w10 := by
  rw [readout, eq_div_iff (denominator_pos hu hv).ne', ← hs]
  have h := residual u v y a G K w7 w8 w9 w10
  constructor <;> intro e <;> linarith only [h,e]

theorem inversion (hu : 0 < u) (hv : u < v) (hs : w8+w9 = s)
    (h : J7 u v y G w7 w8 w9 w10 = K*a) :
    w8-w9 = (2*(K*a+w7*G-16*w10*y) - (u-9*v)*s)/(u+9*v) :=
  (inversion_iff hu hv hs).mp h

theorem unique (hu : 0 < u) (hv : u < v) {p q : ℝ}
    (hs : w8+w9 = p+q) (h : J7 u v y G w7 w8 w9 w10 = K*a)
    (h' : J7 u v y G w7 p q w10 = K*a) : w8 = p ∧ w9 = q := by
  have hd := (inversion hu hv hs h).trans (inversion hu hv rfl h').symm
  constructor <;> linarith only [hs,hd]

/-- Bei fester Summe ist die lokale Antwort exakt linear in der Verschiebung. -/
theorem exchange (u v y G w7 w8 w9 w10 δ : ℝ) :
    J7 u v y G w7 (w8+δ) (w9-δ) w10 - J7 u v y G w7 w8 w9 w10 =
      (u+9*v)*δ := by
  unfold J7
  ring

theorem swap (u v y G w7 w8 w9 w10 : ℝ) :
    J7 u v y G w7 w8 w9 w10 - J7 u v y G w7 w9 w8 w10 =
      (u+9*v)*(w8-w9) := by
  unfold J7
  ring

theorem swap_distinct (hu : 0 < u) (hv : u < v) (hd : w8 ≠ w9)
    (h : J7 u v y G w7 w8 w9 w10 = K*a) :
    J7 u v y G w7 w9 w8 w10 ≠ K*a := by
  intro e
  have h₁ := swap u v y G w7 w8 w9 w10
  rw [h,e,sub_self] at h₁
  exact mul_ne_zero (denominator_pos hu hv).ne' (sub_ne_zero.mpr hd) h₁.symm

/-- Alle Zeitdifferenzen einschliesslich Sollabstand und Eingangssumme
werden mit demselben positiven Faktor multipliziert. -/
theorem scaling (u v y a G K w7 s w10 : ℝ) {c : ℝ} (hc : 0 < c) :
    readout (c*u) (c*v) (c*y) (c*a) (c*G) K w7 s w10 =
      readout u v y a G K w7 s w10 := by
  have hn : numerator (c*u) (c*v) (c*y) (c*a) (c*G) K w7 s w10 =
      c*numerator u v y a G K w7 s w10 := by unfold numerator; ring
  unfold readout
  rw [hn, show c*u+9*(c*v) = c*(u+9*v) by ring, mul_div_mul_left _ _ hc.ne']

/-- Genügend kleine positive Änderungen bleiben im offenen Gewichtsintervall. -/
theorem room {w b δ : ℝ} (hw : admissible w) (hb : 0 < b)
    (hδ : 0 < δ) (hd : δ < (1-w)/b) : admissible (w+b*δ) := by
  have h := (lt_div_iff₀ hb).mp hd
  exact ⟨add_pos hw.1 (mul_pos hb hδ), by linarith only [h]⟩

theorem down {w b δ : ℝ} (hw : admissible w) (hb : 0 < b)
    (hδ : 0 < δ) (hd : δ < w/b) : admissible (w-b*δ) := by
  have h := (lt_div_iff₀ hb).mp hd
  exact ⟨by linarith only [h], by linarith only [hw.2,mul_pos hb hδ]⟩

/-- Ohne Kenntnis der Summe bleibt selbst bei 0 < w < 1 eine andere
Lösung derselben Zeitgleichung mit verändertem Kontrast. -/
theorem missing_sum (hu : 0 < u) (hv : u < v) (h8 : admissible w8)
    (h9 : admissible w9) (h : J7 u v y G w7 w8 w9 w10 = K*a) :
    ∃ p q : ℝ, admissible p ∧ admissible q ∧ J7 u v y G w7 p q w10 = K*a ∧
      p+q ≠ w8+w9 ∧ p-q ≠ w8-w9 := by
  have hp : 0 < 9*v := by linarith
  have hmin := lt_min (div_pos (sub_pos.mpr h8.2) hp) (div_pos (sub_pos.mpr h9.2) hu)
  obtain ⟨δ,hδ,hb⟩ := exists_between hmin
  obtain ⟨ha,hb⟩ := lt_min_iff.mp hb
  refine ⟨w8+9*v*δ,w9+u*δ,room h8 hp hδ ha,room h9 hu hδ hb,?_,?_,?_⟩
  · rw [← h]; unfold J7; ring
  · exact ne_of_gt (by linarith only [mul_pos hp hδ,mul_pos hu hδ])
  · have gt : u*δ < 9*v*δ := mul_lt_mul_of_pos_right (by linarith) hδ
    exact ne_of_gt (by linarith only [gt])

/-- Bei y > 0 kann das unbekannte Gewicht 10 eine Verschiebung zwischen
8 und 9 bei unveränderter Summe lokal kompensieren. -/
theorem missing_ten (hu : 0 < u) (hv : u < v) (hy : 0 < y)
    (h8 : admissible w8) (h9 : admissible w9) (h10 : admissible w10)
    (h : J7 u v y G w7 w8 w9 w10 = K*a) :
    ∃ p q r : ℝ, admissible p ∧ admissible q ∧ admissible r ∧
      J7 u v y G w7 p q r = K*a ∧ p+q = w8+w9 ∧ p-q ≠ w8-w9 ∧ r ≠ w10 := by
  have hp : 0 < 16*y := by linarith
  have hq := denominator_pos hu hv
  have hmin := lt_min (div_pos (sub_pos.mpr h8.2) hp)
    (lt_min (div_pos h9.1 hp) (div_pos h10.1 hq))
  obtain ⟨δ,hδ,hb⟩ := exists_between hmin
  obtain ⟨ha,hb⟩ := lt_min_iff.mp hb
  obtain ⟨hb,hc⟩ := lt_min_iff.mp hb
  refine ⟨w8+16*y*δ,w9-16*y*δ,w10-(u+9*v)*δ,room h8 hp hδ ha,
    down h9 hp hδ hb,down h10 hq hδ hc,?_,?_,?_,?_⟩
  · rw [← h]; unfold J7; ring
  · ring
  · exact ne_of_gt (by linarith only [mul_pos hp hδ])
  · exact ne_of_lt (by linarith only [mul_pos hq hδ])

/-- Bei exakten übrigen Daten erzeugt ein Fehler im Sollabstand
die Verstärkung 2K/(u+9v). -/
theorem reference_error (u v y a G K w7 s w10 ε : ℝ) :
    readout u v y (a+ε) G K w7 s w10 - readout u v y a G K w7 s w10 =
      (2*K*ε)/(u+9*v) := by
  unfold readout numerator
  rw [← sub_div]
  ring

/-- N ist der wahre Zähler, D der Nenner, d der wahre Kontrast.
e und f sind die absoluten, vorzeichenbehafteten Änderungen von N und D. -/
theorem ratio_error {N D d e f : ℝ} (h : N = D*d) (hf : |f| < D) :
    |(N+e)/(D+f) - d| ≤ (|e| + |d| * |f|)/(D-|f|) := by
  have hd : 0 < D-|f| := sub_pos.mpr hf
  have hl : D-|f| ≤ D+f := by linarith only [neg_le_abs f]
  have hp := hd.trans_le hl
  have eq : (N+e)/(D+f)-d = (e-d*f)/(D+f) := by
    rw [h]
    field_simp
    ring
  rw [eq,abs_div,abs_of_pos hp]
  have h₁ := abs_sub e (d*f)
  rw [abs_mul] at h₁
  exact (div_le_div_of_nonneg_right h₁ hp.le).trans
    (div_le_div_of_nonneg_left (by positivity) hd hl)

end
end X6Mess.Siebte
