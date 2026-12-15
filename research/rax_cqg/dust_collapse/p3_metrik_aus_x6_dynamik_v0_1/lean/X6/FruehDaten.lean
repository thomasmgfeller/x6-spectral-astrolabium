-- SPDX-License-Identifier: Apache-2.0
import X6.Frueh
import Mathlib.Tactic.NormNum

/-!
# Gewichtsgrenzen für die elf frühen Stellen

Beide Ordnungen haben dort dieselben eingehenden Kopplungen. Stellen
4, 5 und 6 teilen eine Zeile. Bei 21 bleiben die beiden Reihen getrennt.
Die Eingaben sind auf Millionstel aufgerundete Zeitdifferenzen. Das
Hilfsprogramm zuordnung.py prüft sie gegen die Quader der Vorstudie.
-/
namespace X6.FruehDaten
open X6.Frueh
noncomputable section

inductive Site where
  | s456 | s11 | s12 | s13 | s14 | s16 | s18 | s19 | s21H | s21G

structure Data where
  pivot : ℕ
  coeff : ℕ
  gap : ℕ
  other : List (ℕ × ℕ)
  afterPivot : List ℕ

/-- Pivotindex, dessen Koeffizient und Abstandsschranke,
übrige positive Indizes mit Abstandsschranken, Vergleichsmenge. -/
def data : Site → Data
  | .s456 => ⟨1, 16, 2870855, [(3,705855)], [3]⟩
  | .s11 => ⟨3, 16, 1583376, [(4,881526),(5,881526)], [4,5]⟩
  | .s12 => ⟨6, 1, 1071057, [(11,215804)], []⟩
  | .s13 => ⟨4, 1, 951153, [(5,951153),(6,951153)], []⟩
  | .s14 => ⟨6, 16, 2554997, [(12,1505592),(13,1613878)], [12,13]⟩
  | .s16 => ⟨1, 16, 3000260, [(15,1000275)], [15]⟩
  | .s18 => ⟨2, 16, 3037016, [(16,1037260),(17,190647),(20,190647)], [16]⟩
  | .s19 => ⟨2, 16, 3000733, [(16,1000977)], [16]⟩
  | .s21H => ⟨15, 16, 2227268, [(19,227970),(22,93712)], [19]⟩
  | .s21G => ⟨15, 16, 2203226, [(19,203357),(22,94123)], [19]⟩

/-- Die kleinen Abzüge von 1 können für positive obere Schranken entfallen. -/
def coeffBound (i : ℕ) : ℝ := if i = 22 then 20225 / 256 else 1

namespace Data

def s (t : Data) := (t.other.map Prod.fst).toFinset
def near (t : Data) := t.afterPivot.toFinset
def D (t : Data) : ℝ := (t.gap : ℝ) / 1000000
def d (t : Data) (i : ℕ) : ℝ := ((t.other.lookup i).getD 0 : ℕ) / (1000000 : ℝ)
def weight (t : Data) (i : ℕ) : ℝ := coeffBound i * t.d i ^ 2 / 19

def valid (t : Data) : Prop :=
  (∑ i ∈ t.s, if i ∈ t.near then coeffBound i * t.d i * t.D / 19 else 0) ≤ 1 ∧
  Row.grouped (t.coeff * t.D ^ 2 / 19) (∑ i ∈ t.s, t.weight i)
    (farMass t.s t.near t.weight)

end Data

set_option maxHeartbeats 2400000 in
theorem valid_table (j : Site) : (data j).valid := by
  cases j <;>
    norm_num [Data.valid, data, Data.s, Data.near, Data.weight, Data.d, Data.D,
      coeffBound, farMass, Row.grouped, List.lookup, Bool.beq_eq_decide_eq, Finset.sum_insert]

/-- Kein unterstelltes Momentresultat. Nur die beiden Indexmengen, die
Koeffizientenobergrenzen und die oberen Zeitabstände werden vorausgesetzt. -/
structure Fits (c : Component ℕ) (t : Data) : Prop where
  support : c.s = t.s
  near : c.near = t.near
  pivot : c.p ≤ (t.coeff : ℝ)
  origin : c.D ≤ t.D
  coeff : ∀ i ∈ c.s, c.a i ≤ coeffBound i
  gaps : ∀ i ∈ c.s, c.d i ≤ t.d i

theorem weight_le {p P d D : ℝ} (hp : 0 ≤ p) (hd : 0 < d)
    (h1 : p ≤ P) (h2 : d ≤ D) :
    p * d ^ 2 / 19 ≤ P * D ^ 2 / 19 := by
  apply div_le_div_of_nonneg_right _ (by norm_num)
  exact mul_le_mul h1 (pow_le_pow_left₀ hd.le h2 2) (sq_nonneg _) (hp.trans h1)

/-- Der Faktor d_i kürzt den Nenner. D - d_i ≤ D genügt bereits. -/
theorem overlap_le {a A d D d' D' : ℝ} (ha : 0 ≤ a) (hd : 0 < d) (hD : d < D)
    (ha' : a ≤ A) (hd' : d ≤ d') (hD' : D ≤ D') :
    a * d ^ 2 / 19 * (D / d - 1) ≤ A * d' * D' / 19 := by
  have he : a * d ^ 2 / 19 * (D / d - 1) = a * d * (D - d) / 19 := by
    field_simp
  rw [he]
  apply div_le_div_of_nonneg_right _ (by norm_num)
  have ha0 := ha.trans ha'
  exact mul_le_mul (mul_le_mul ha' hd' hd.le ha0)
    ((sub_le_self D hd.le).trans hD') (sub_nonneg.mpr hD.le)
    (mul_nonneg ha0 (hd.le.trans hd'))

theorem near_bound {c : Component ℕ} {t : Data} (h : Fits c t) (v : t.valid) :
    c.normalized.B ≤ 1 := by
  apply le_trans _ v.1
  simp only [Row.B, Component.normalized, nearBudget, ← h.support, ← h.near]
  apply Finset.sum_le_sum
  intro i hi
  by_cases e : i ∈ c.near
  · rw [if_pos e, if_pos e]
    exact overlap_le (c.ha i hi) (c.hd i hi) (c.close i hi e).1
      (h.coeff i hi) (h.gaps i hi) h.origin
  · rw [if_neg e, if_neg e]

theorem grouped_mono {p s f P S F : ℝ} (hp : p ≤ P) (hs : s ≤ S) (hf : f ≤ F)
    (hg : Row.grouped P S F) : Row.grouped p s f := by
  unfold Row.grouped at *
  rcases hg with h | h | h | h | h
  · exact .inl ⟨hp.trans h.1, hs.trans h.2.1, hf.trans h.2.2⟩
  · exact .inr (.inl ⟨hp.trans h.1, hs.trans h.2.1, hf.trans h.2.2⟩)
  · exact .inr (.inr (.inl ⟨hp.trans h.1, hs.trans h.2.1, hf.trans h.2.2⟩))
  · exact .inr (.inr (.inr (.inl ⟨hp.trans h.1, hs.trans h.2.1, hf.trans h.2.2⟩)))
  · exact .inr (.inr (.inr (.inr ⟨hp.trans h.1, hs.trans h.2.1, hf.trans h.2.2⟩)))

theorem group_bound {c : Component ℕ} {t : Data} (h : Fits c t) (v : t.valid) :
    Row.grouped c.normalized.p (∑ i ∈ c.s, c.normalized.a i)
      (farMass c.s c.near c.normalized.a) := by
  have hpoint : ∀ i ∈ c.s, c.normalized.a i ≤ t.weight i :=
    fun i hi => weight_le (c.ha i hi) (c.hd i hi) (h.coeff i hi) (h.gaps i hi)
  apply grouped_mono (weight_le c.hp c.hD h.pivot h.origin) _ _ v.2
  · rw [← h.support]
    exact Finset.sum_le_sum hpoint
  · unfold farMass
    rw [← h.support, ← h.near]
    apply Finset.sum_le_sum
    intro i hi
    by_cases e : i ∈ c.near
    · rw [if_pos e, if_pos e]
    · rw [if_neg e, if_neg e]
      exact hpoint i hi

/-- Uniforme Schranke unmittelbar für das aus den Ortsdifferenzen
gebildete Moment. Insbesondere ist keine Raumkomponente mit Wert 1 möglich. -/
theorem all_early (j : Site) (c : Component ℕ) (h : Fits c (data j)) :
    c.space < 0.926 := by
  rw [← c.spatial_moment]
  have v := valid_table j
  exact c.normalized.grouped_obstruction (near_bound h v) (group_bound h v)

end
end X6.FruehDaten
