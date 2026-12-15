-- SPDX-License-Identifier: Apache-2.0
import X6Rand.Variation

/-!
Zwei Auswertungen auf derselben Ereignismenge. Die getrennte Auswertung
setzt die Kopplungen über die Grenze auf null und zählt alle Intervalle auf
ihrer Seite neu. Der folgende Satz gilt sogar für beliebige Paargewichte.
-/
namespace X6Rand.Verklebung
open X6Rand.Variation
noncomputable section
variable {ι : Type*} (V : Finset ι) (a b c d : ι → ι → ℝ) (t w : ι → ℝ)

def geom : ℝ := (V.card : ℝ) - ∑ j ∈ V, ∑ i ∈ V, a i j
def delta (i j : ι) : ℝ := a i j - b i j
def joint (g : ℝ) : ℝ := g * geom V a + I V c t w
def boundary (g : ℝ) : ℝ := -(∑ j ∈ V, ∑ i ∈ V,
  (g * a i j + w j * c i j * (t j - t i)^2 / 2))

theorem geometric :
    geom V a - geom V b = -(∑ j ∈ V, ∑ i ∈ V, delta a b i j) := by
  simp only [geom, delta, Finset.sum_sub_distrib]
  ring

theorem glue (g : ℝ) :
    joint V a c t w g - joint V b d t w g =
      boundary V (delta a b) (delta c d) t w g := by
  simp only [joint, geom, I, S, F, boundary, delta, sub_mul, mul_sub,
    mul_add, div_eq_mul_inv, add_mul, Finset.sum_add_distrib, Finset.sum_sub_distrib,
    Finset.mul_sum, Finset.sum_mul, ← mul_assoc]
  ring

theorem unique (g z : ℝ) :
    joint V a c t w g = joint V b d t w g + z ↔
      z = boundary V (delta a b) (delta c d) t w g := by
  rw [← glue V a b c d t w g]
  constructor <;> intro h <;> linarith only [h]

/-- Für disjunkte Teilmengen gilt die Identität unabhängig von der Reihenfolge
der Verklebung. S darf auch nach dem jeweiligen Einschränken neu zählen. -/
theorem associative (S : Finset ι → ℝ) (P Q R : Finset ι) [DecidableEq ι] :
    (S (P ∪ Q) - S P - S Q) + (S ((P ∪ Q) ∪ R) - S (P ∪ Q) - S R) =
    (S (Q ∪ R) - S Q - S R) + (S (P ∪ (Q ∪ R)) - S P - S (Q ∪ R)) := by
  rw [Finset.union_assoc]
  ring

/-- Das mittlere Ereignis einer Dreierkette liegt auf der anderen Seite.
Die beiden direkten Links tragen −2 bei. Das Auslassen des mittleren
Ereignisses verändert den Beitrag des äusseren Paars um +10. -/
theorem three_chain :
    ((3:ℝ) - (1 + 1 + (-9))) - ((2 - 1) + 1) = -2 + 10 := by
  norm_num
end
end X6Rand.Verklebung
