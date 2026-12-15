-- SPDX-License-Identifier: Apache-2.0
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
Die Bilanz bei 7 ändert die beiden lokalen Kraftanforderungen auf der
Dreierkette nicht, sobald alle Werte der Kette festliegen.
-/
namespace X6Strom.Kopplung
noncomputable section

/-- e ist der Takt, r die relative Gewichtsabweichung. -/
structure Row where
  f : ℝ
  g : ℝ
  d : ℝ

def triple (x y z : Row) : ℝ :=
  (y.f*z.g-y.g*z.f)*x.d + (z.f*x.g-z.g*x.f)*y.d + (x.f*y.g-x.g*y.f)*z.d

def law (a b c k u v : ℝ) : Row :=
  ⟨a*u+b*v,c*u+k*v,u-v⟩

/-- Gilt auch für singuläre, unsymmetrische oder indefinite Matrizen. -/
theorem common (a b c k u v p q r s : ℝ) :
    triple (law a b c k u v) (law a b c k p q) (law a b c k r s) = 0 := by
  simp only [triple, law]
  ring

theorem obstruction {x y z : Row} (hn : triple x y z ≠ 0) :
    ¬∃ a b c k u v p q r s : ℝ,
      x = law a b c k u v ∧ y = law a b c k p q ∧ z = law a b c k r s := by
  rintro ⟨a,b,c,k,u,v,p,q,r,s,rfl,rfl,rfl⟩
  exact hn (common a b c k u v p q r s)

theorem difference {u v q e r : ℝ} (h : u = q-e) (j : v = q-r) :
    u-v = r-e := by linarith

theorem wrong_sign {f g d k : ℝ} (h : g < f) (hd : d < 0) (hk : 0 ≤ k) :
    f-g ≠ k*d := by
  have := mul_nonpos_of_nonneg_of_nonpos hk hd.le
  linarith

theorem response {x y z : Row} {p q : ℝ}
    (hx : x.d = p*x.f+q*x.g) (hy : y.d = p*y.f+q*y.g) (hz : z.d = p*z.f+q*z.g) :
    triple x y z = 0 := by
  rw [triple,hx,hy,hz]
  ring

/-- Unabhängig von einer gemeinsamen Vorspannung. -/
theorem order_test {u v d e : ℝ} (ht : v < u) (hd : d < e) :
    ¬∃ F : ℝ → ℝ, Monotone F ∧ F u = d ∧ F v = e := by
  rintro ⟨F,h,rfl,rfl⟩
  exact (not_le.mpr hd) (h ht.le)

theorem separation {u v d e m : ℝ} {F : ℝ → ℝ} (h : Monotone F)
    (ht : v < u) (hd : 2*m < e-d) : m < F u-d ∨ m < e-F v := by
  by_cases hh : m < F u - d
  · exact Or.inl hh
  · exact Or.inr (by linarith only [h ht.le, hd, hh])

/-- Residuen aus der alten Wirkung bestimmen alle relevanten Kräfte. -/
theorem telescope {J8 J9 J10 f8 f9 f10 : ℝ}
    (h8 : J8+f8-f9 = 0) (h9 : J9+f9-f10 = 0) (h10 : J10+f10 = 0) :
    f8 = -(J8+J9+J10) ∧ f9 = -(J9+J10) ∧ f10 = -J10 := by
  constructor
  · linarith
  constructor <;> linarith

theorem set_weight {R D w δ : ℝ} (hD : 0 < D)
    (h : R+δ = 8*D*w) : w = (R+δ)/(8*D) := by
  apply (eq_div_iff (mul_pos (by norm_num) hD).ne').mpr
  rw [h,mul_comm]

end
end X6Strom.Kopplung
