-- SPDX-License-Identifier: Apache-2.0
import X6.Ordnung
import X6.Variation

/-! Normierte Felddifferenzen auf dem gesamten zu j gehörenden Bereich. -/
namespace X6.Ansatz
abbrev Field := ℕ → ℝ
def box (g : Positiv.Serie) (t : Field) (n j : ℕ) : Prop :=
  ∀ i, i ∈ (j :: Ordnung.past n j) →
    ((Basis.bounds g i).1 : ℝ) ≤ 1000000000000 * t i ∧
    1000000000000 * t i ≤ ((Basis.bounds g i).2 : ℝ)
def diff (t : Field) (j : ℕ) : Field := fun i => t j - t i
noncomputable def B (n j : ℕ) (u v : Field) :=
  Variation.G (Ordnung.past n j).toFinset (Ordnung.link n j) u v
def cone (n j : ℕ) (t x y : Field) : Prop :=
  ∀ k, k ∈ (j :: Ordnung.past n j) → ∀ i, i ∈ Ordnung.past n k →
    (x i-x k)^2 + (y i-y k)^2 ≤ (t k - t i)^2
end X6.Ansatz
