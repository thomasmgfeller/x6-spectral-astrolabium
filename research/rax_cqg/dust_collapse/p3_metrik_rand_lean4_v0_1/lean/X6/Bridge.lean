import X6.Geometry
import X6.Counts
/-! Correctness of the integer tests, also for negative mass estimates.
    No interval is rounded to decimal radius before comparison. -/
noncomputable section
open X6
namespace X6.Rows

theorem Spos : (0:ℝ) < (S:ℝ) := by norm_num [S]

private theorem cube_order {x y : ℝ} : x^3 ≤ y^3 ↔ x ≤ y :=
  (Odd.strictMono_pow (R:=ℝ) (show Odd 3 by decide)).le_iff_le

private theorem tol (x m d : ℝ) :
    (m-d ≤ x ∧ x ≤ m+d) ↔ |x/1000 - m/1000| ≤ d/1000 := by
  rw [abs_le]
  constructor <;> rintro ⟨h₁,h₂⟩ <;> constructor <;> linarith

theorem massTest (m d b : Int) :
    insideMass m d b = true ↔ |(b:ℝ)/S - (m:ℝ)/1000| ≤ (d:ℝ)/1000 := by
  simp only [insideMass, decide_eq_true_eq]
  rw [← Int.cast_le (R:=ℝ), ← Int.cast_le (R:=ℝ)]
  push_cast
  have hp := Spos
  rw [← le_div_iff₀ hp, ← div_le_iff₀ hp, tol]
  rw [show (1000:ℝ)*b/S/1000 = (b:ℝ)/S by ring]

theorem cubeTest (V m d a : Int) {r : ℝ} (hr : (V:ℝ) = 32*r^3) :
    insideCube V m d a = true ↔
      |mass r ((a:ℝ)/S) - (m:ℝ)/1000| ≤ (d:ℝ)/1000 := by
  simp only [insideCube, decide_eq_true_eq]
  rw [← Int.cast_le (R:=ℝ), ← Int.cast_le (R:=ℝ)]
  push_cast
  have hp := Spos
  have h : (0:ℝ) < 256*(S:ℝ)^3 := by positivity
  rw [← le_div_iff₀ h, ← div_le_iff₀ h]
  have eq : (V:ℝ)*(1000*((S:ℝ)-a))^3 / (256*(S:ℝ)^3) =
      (1000*mass r ((a:ℝ)/S))^3 := by
    rw [hr]
    unfold mass
    field_simp
    ring
  rw [eq, cube_order, cube_order, tol, mul_div_cancel_left₀ _ (by norm_num : (1000:ℝ) ≠ 0)]

theorem radii :
    (32000:ℝ) = 32*(1000*(1-0/8)^2) ∧
    (28125:ℝ) = 32*(1000*(1-(1/2)/8)^2) ∧
    (24500:ℝ) = 32*(1000*(1-1/8)^2) ∧
    (18000:ℝ) = 32*(1000*(1-2/8)^2) := by norm_num

end X6.Rows
