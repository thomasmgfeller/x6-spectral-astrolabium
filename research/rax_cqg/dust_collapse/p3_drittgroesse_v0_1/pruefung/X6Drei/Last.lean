-- SPDX-License-Identifier: Apache-2.0
import X6Drei.Antwort
import Mathlib.Data.Real.Sqrt

/-!
# Geänderte Anregung der drei Zielspalten

Die Vorgeschichte bis 7 und der Massstab s bleiben fest. u bezeichnet
eine Änderung der jeweiligen Ereigniszeit. Änderungen der Linktakte
folgen durch Differenzbildung. Die Wahl des Lösungszweigs wird explizit
über die Ableitung festgelegt.
-/
namespace X6Drei.Last
open X6Drei.Antwort
noncomputable section

/-- Vorgänger mit Kopplung c, ursprünglichem Zeitabstand T und Zeitänderung v. -/
structure Prior where
  c : ℝ
  T : ℝ
  v : ℝ

def none : Prior := ⟨0,0,0⟩

def correction (j : Prior) (u : ℝ) : ℝ :=
  j.c*(j.v^2 - 2*(j.T+u)*j.v)

def increment (s h K u : ℝ) (j l : Prior) : ℝ :=
  h*u + K*u^2/2 + s/2*(correction j u + correction l u)

def linear (s h : ℝ) (j l : Prior) : ℝ := h - s*(j.c*j.v + l.c*l.v)

def rhs (s G : ℝ) (j l : Prior) : ℝ :=
  G + s*(j.c*(j.T*j.v-j.v^2/2) + l.c*(l.T*l.v-l.v^2/2))

def quad (a K u : ℝ) : ℝ := a*u + K*u^2/2

theorem regroup (s h K u G : ℝ) (j l : Prior) :
    increment s h K u j l - G = quad (linear s h j l) K u - rhs s G j l := by
  unfold increment correction quad linear rhs
  ring

theorem reduce_row (s h K u G : ℝ) (j l : Prior) :
    increment s h K u j l = G ↔ quad (linear s h j l) K u = rhs s G j l := by
  rw [← sub_eq_zero, regroup, sub_eq_zero]

def changed (p u : Triple) : Triple :=
  ⟨p.a + u.a, p.b + u.b - u.a, p.c + u.c - u.b⟩

def curvature (s : ℝ) (l n r : Poly) : Triple :=
  ⟨s*l.C, s*(n.C+1), s*(r.C-8)⟩

def dG (s : ℝ) (p h K u : Triple) : Triple :=
  ⟨increment s h.a K.a u.a none none,
   increment s h.b K.b u.b ⟨1,p.b,u.a⟩ none,
   increment s h.c K.c u.c ⟨-9,p.b+p.c,u.a⟩ ⟨1,p.c,u.b⟩⟩

def nextH (s : ℝ) (h K u : Triple) : Triple :=
  ⟨h.a+K.a*u.a, h.b-s*u.a+K.b*u.b, h.c-s*(-9*u.a+u.b)+K.c*u.c⟩

/-- Der erste interne Vorgänger von 10 hat den Koeffizienten −9. -/
theorem transport_g (s : ℝ) (l n r : Poly) (p u : Triple) :
    let g := weightForce s l n r p
    let z := weightForce s l n r (changed p u)
    dG s p (diagonal s l n r p) (curvature s l n r) u =
      ⟨z.a-g.a,z.b-g.b,z.c-g.c⟩ := by
  simp only [dG, increment, correction, none, diagonal, curvature, weightForce,
    changed, value, slope, Triple.mk.injEq]
  refine ⟨?_,?_,?_⟩ <;> ring

theorem transport_h (s : ℝ) (l n r : Poly) (p u : Triple) :
    nextH s (diagonal s l n r p) (curvature s l n r) u =
      diagonal s l n r (changed p u) := by
  simp only [nextH, diagonal, curvature, changed, slope, Triple.mk.injEq]
  refine ⟨?_,?_,?_⟩ <;> ring

def near (a b r : ℝ) : ℝ := 2*b/(a+r)

variable {a b K r u v : ℝ}

/-- Die Ableitung auf dem gewählten Zweig ist die vorzeichenbehaftete Wurzel.
Die Division durch K wird vermieden. -/
theorem root_slope (hs : r^2 = a^2+2*K*b) (hd : a+r ≠ 0) :
    a+K*near a b r = r := by
  rw [near, ← mul_div_assoc, ← eq_sub_iff_add_eq', div_eq_iff hd]
  linarith only [hs]

theorem root (hs : r^2 = a^2+2*K*b) (hd : a+r ≠ 0) :
    quad a K (near a b r) = b := by
  have he : near a b r * (a+r) = 2*b := div_mul_cancel₀ _ hd
  have h := congrArg (fun z => z*near a b r) (root_slope hs hd)
  unfold quad
  linarith only [he,h]

theorem discriminant (h : quad a K u = b) :
    (a + K*u)^2 = a^2+2*K*b := by
  rw [← h, quad]
  ring

theorem branch_unique (hu : quad a K u = b) (hv : quad a K v = b)
    (same : 0 < (a+K*u)*(a+K*v)) : u = v := by
  have eq : (u-v)*((a+K*u)+(a+K*v)) = 0 := by
    unfold quad at hu hv
    linarith only [hu,hv]
  rcases mul_eq_zero.mp eq with z | z
  · exact sub_eq_zero.mp z
  · have opposite : a+K*u = -(a+K*v) := eq_neg_of_add_eq_zero_left z
    rw [opposite] at same
    linarith only [same, sq_nonneg (a+K*v)]

def signed (a D : ℝ) : ℝ := if a < 0 then -Real.sqrt D else Real.sqrt D

theorem signed_root (ha : a ≠ 0) {D : ℝ} (hD : 0 < D) :
    (signed a D)^2 = D ∧ 0 < a*signed a D ∧ a+signed a D ≠ 0 := by
  have hp := Real.sqrt_pos.2 hD
  have hsq := Real.sq_sqrt hD.le
  rcases lt_or_gt_of_ne ha with h | h
  · rw [signed, if_pos h, neg_sq]
    exact ⟨hsq, mul_pos_of_neg_of_neg h (neg_neg_of_pos hp),
      (add_neg h (neg_neg_of_pos hp)).ne⟩
  · rw [signed, if_neg h.not_gt]
    exact ⟨hsq, mul_pos h hp, (add_pos h hp).ne'⟩

def solve (a K b : ℝ) : ℝ := near a b (signed a (a^2+2*K*b))

theorem solve_exact (ha : a ≠ 0) (hD : 0 < a^2 + 2*K*b) :
    quad a K (solve a K b) = b ∧ 0 < a*(a + K*solve a K b) := by
  obtain ⟨h,hp,hd⟩ := signed_root ha hD
  exact ⟨root h hd, by rwa [solve, root_slope h hd]⟩

/-- Auf dem mit u = 0 verbundenen regulären Zweig gilt die Umkehrformel. -/
theorem recover (hu : quad a K u = b) (same : 0 < a*(a+K*u)) :
    solve a K b = u := by
  have ha : a ≠ 0 := fun h => by rw [h,zero_mul] at same; exact same.false
  have hp : a+K*u ≠ 0 := fun h => by rw [h,mul_zero] at same; exact same.false
  have hD : 0 < a^2+2*K*b := (discriminant hu) ▸ sq_pos_of_ne_zero hp
  obtain ⟨hs,hb⟩ := solve_exact ha hD
  apply branch_unique hs hu
  have hj := mul_pos hb same
  rw [show a*(a+K*solve a K b)*(a*(a+K*u)) =
      a^2*((a+K*solve a K b)*(a+K*u)) by ring] at hj
  exact pos_of_mul_pos_right hj (sq_nonneg _)

def step (s h K G : ℝ) (j l : Prior) : ℝ :=
  solve (linear s h j l) K (rhs s G j l)

theorem step_exact (s h K u G : ℝ) (j l : Prior) (hg : increment s h K u j l = G)
    (hs : 0 < linear s h j l * (linear s h j l + K*u)) :
    step s h K G j l = u := recover ((reduce_row s h K u G j l).mp hg) hs

/-- Die Zeiten werden in kausaler Reihenfolge rekonstruiert. -/
def predict (s : ℝ) (p h K G : Triple) : Triple :=
  let u8 := step s h.a K.a G.a none none
  let u9 := step s h.b K.b G.b ⟨1,p.b,u8⟩ none
  let u10 := step s h.c K.c G.c ⟨-9,p.b+p.c,u8⟩ ⟨1,p.c,u9⟩
  ⟨u8,u9,u10⟩

theorem predict_exact (s : ℝ) (p h K u : Triple)
    (h8 : 0 < h.a*(h.a+K.a*u.a))
    (h9 : 0 < (h.b-s*u.a)*(h.b-s*u.a+K.b*u.b))
    (h10 : 0 < (h.c-s*(-9*u.a+u.b))*(h.c-s*(-9*u.a+u.b)+K.c*u.c)) :
    predict s p h K (dG s p h K u) = u := by
  have a8 := step_exact s h.a K.a u.a _ none none rfl (by simpa [linear,none])
  have a9 := step_exact s h.b K.b u.b _ ⟨1,p.b,u.a⟩ none rfl (by simpa [linear,none])
  have a10 := step_exact s h.c K.c u.c _ ⟨-9,p.b+p.c,u.a⟩ ⟨1,p.c,u.b⟩ rfl
    (by simpa [linear] using h10)
  simp only [predict, dG, a8, a9, a10]

def difference (x y : Triple) : Triple := ⟨x.a-y.a,x.b-y.b,x.c-y.c⟩

/-- Bei festem H ist die Gewichtsänderung exakt linear in der Laständerung. -/
theorem fixed_H (s : ℝ) (p h y z : Triple) (hr : regular h) :
    invert s p h (difference (transpose s p h z) (transpose s p h y)) =
      difference z y := by
  have t : difference (transpose s p h z) (transpose s p h y) =
      transpose s p h (difference z y) := by
    simp only [difference, transpose, Triple.mk.injEq]
    refine ⟨?_, ?_, ?_⟩ <;> ring
  rw [t, substitution s p h _ hr]

end
end X6Drei.Last
