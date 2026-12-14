import X6.Kernel

/-! A uniform estimate up to the null edge. u = 1 - |Z|/q, 0 < u < 1.
    In this variable 1-F is O(u^2), which is essential for integrability. -/
noncomputable section
open Real Set MeasureTheory
namespace X6

def F (u : ℝ) := 1 - u^2 * (3 - 2*u) / (2*(2-u)^2)
def B (u : ℝ) := (2-u)^2
def C (u : ℝ) := F u * B u

theorem factors {u : ℝ} (h : u ∈ Ioo (0:ℝ) 1) :
    1/2 ≤ C u ∧ C u < B u ∧ B u ≤ 4 ∧ B u - C u ≤ 2*u^2 := by
  rcases h with ⟨hl,hu⟩
  have hd : 0 < 2-u := by linarith
  have e : C u = B u - u^2*(3-2*u)/2 := by
    unfold C F B
    field_simp
  rw [e]
  unfold B
  have h1 : 0 < 3-2*u := by linarith
  have h2 : u^2*(3-2*u) ≤ 1 := by
    nlinarith [mul_nonneg (sq_nonneg (1-u)) (show 0 ≤ 1+2*u by linarith)]
  refine ⟨?_,?_,?_,?_⟩
  · nlinarith
  · nlinarith [mul_pos (pow_pos hl 2) h1]
  · nlinarith
  · nlinarith [pow_pos hl 3]

def dK (z : ℝ) := exp (-z) * (-10 + 25*z - 12*z^2 + 4/3*z^3)
def poly (w : ℝ) := 10 + 25*w + 12*w^2 + 4/3*w^3

theorem K_deriv (z : ℝ) : HasDerivAt K (dK z) z := by
  have i := hasDerivAt_id' z
  have e := (i.neg.exp).mul ((((hasDerivAt_const z (1:ℝ)).sub (i.const_mul 9)).add
    ((i.pow 2).const_mul 8)).sub ((i.pow 3).const_mul (4/3)))
  convert e using 1
  unfold dK
  simp only [Pi.neg_apply, Pi.sub_apply, Pi.add_apply, Pi.pow_apply]
  ring

theorem slope_bound {z v : ℝ} (hv : 0 ≤ v) (hl : v/2 ≤ z) (hu : z ≤ 4*v) :
    |dK z| ≤ exp (-(1/2)*v) * poly (4*v) := by
  have hz : 0 ≤ z := by linarith
  unfold dK
  rw [abs_mul, abs_of_pos (Real.exp_pos _)]
  apply mul_le_mul (exp_le_exp.mpr (by linarith)) _ (abs_nonneg _) (exp_pos _).le
  calc
    _ ≤ poly z := by unfold poly; rw [abs_le]; constructor <;> nlinarith [pow_nonneg hz 3]
    _ ≤ poly (4*v) := by unfold poly; gcongr

theorem kernelDiff {u r : ℝ} (hu : u ∈ Ioo (0:ℝ) 1) :
    |K (C u*r^4) - K (B u*r^4)| ≤
    exp (-(1/2)*r^4) * poly (4*r^4) * (2*u^2*r^4) := by
  obtain ⟨hc,hcb,hb,hd⟩ := factors hu
  by_cases hr : r = 0
  · simp [hr]
  have hv : 0 < r^4 := by positivity
  have hlt := mul_lt_mul_of_pos_right hcb hv
  obtain ⟨z,⟨hz,hy⟩,he⟩ := exists_hasDerivAt_eq_slope K dK hlt
    (fun x _ => (K_deriv x).continuousAt.continuousWithinAt) (fun x _ => K_deriv x)
  have hbnd := slope_bound hv.le
    (show r^4/2 ≤ z by nlinarith [mul_le_mul_of_nonneg_right hc hv.le])
    (show z ≤ 4*r^4 by nlinarith [mul_le_mul_of_nonneg_right hb hv.le])
  have hm := (eq_div_iff (sub_pos.mpr hlt).ne').mp he
  rw [abs_sub_comm, ← hm, abs_mul, abs_of_pos (sub_pos.mpr hlt), ← sub_mul]
  exact mul_le_mul hbnd (mul_le_mul_of_nonneg_right hd hv.le)
    (mul_nonneg (sub_nonneg.mpr hcb.le) hv.le) ((abs_nonneg _).trans hbnd)

def rad (n : ℕ) (r : ℝ) :=
  r^n * (exp (-(1/2)*r^4) * poly (4*r^4) * (2*r^4))

theorem rad_int (n : ℕ) : IntegrableOn (rad n) (Ioi 0) := by
  have h : (0:ℝ)<1/2 := by norm_num
  have e : rad n = fun r => 20 * G (n+4) (1/2) r + 200 * G (n+8) (1/2) r +
      384 * G (n+12) (1/2) r + (512/3) * G (n+16) (1/2) r := by
    funext r
    unfold rad poly G
    simp only [pow_add]
    ring
  rw [e]
  exact ((((G_int _ h).const_mul _).add ((G_int _ h).const_mul _)).add
    ((G_int _ h).const_mul _)).add ((G_int _ h).const_mul _)

end X6
