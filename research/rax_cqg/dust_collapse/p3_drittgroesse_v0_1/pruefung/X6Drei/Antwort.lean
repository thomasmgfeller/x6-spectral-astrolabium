-- SPDX-License-Identifier: Apache-2.0
import Mathlib.Analysis.Calculus.Deriv.Add
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Analysis.Calculus.Deriv.Pow
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
# Dreieckige Antwort der Kette 7 → 8 → 9 → 10

Die drei Komponenten stehen in der Reihenfolge 8, 9, 10. Die Zeit bei 7
und die Vorgeschichte bleiben bei der Variation fest. p sind Linktakte,
y die durch s geteilten Gewichte. f und g bezeichnen die zur Kompensation
der alten Wirkung benötigten Reaktionen auf p und y.
-/
namespace X6Drei.Antwort
noncomputable section

structure Triple where
  a : ℝ
  b : ℝ
  c : ℝ

def dot (x y : Triple) := x.a*y.a + x.b*y.b + x.c*y.c

def mismatch (p y : Triple) : Triple := ⟨y.a-p.a, y.b-p.b, y.c-p.c⟩

def clocks (p : Triple) : Triple := ⟨p.a, p.a+p.b, p.a+p.b+p.c⟩

def localJ (s : ℝ) (p h y : Triple) : Triple :=
  ⟨y.b*s*p.b - 9*y.c*s*(p.b+p.c) - y.a*h.a,
   y.c*s*p.c - y.b*h.b, -y.c*h.c⟩

def suffix (J : Triple) : Triple :=
  ⟨-(J.a+J.b+J.c), -(J.b+J.c), -J.c⟩

/-- Hauptdiagonale h und drei Einträge darunter. -/
def h98 (s : ℝ) (p h : Triple) := h.b - s*p.b
def h109 (s : ℝ) (p h : Triple) := h.c - s*p.c
def h108 (s : ℝ) (p h : Triple) := h.c - s*p.c + 9*s*(p.b+p.c)

def forward (s : ℝ) (p h v : Triple) : Triple :=
  ⟨h.a*v.a, h98 s p h*v.a + h.b*v.b,
   h108 s p h*v.a + h109 s p h*v.b + h.c*v.c⟩

def transpose (s : ℝ) (p h y : Triple) : Triple :=
  ⟨h.a*y.a + h98 s p h*y.b + h108 s p h*y.c,
   h.b*y.b + h109 s p h*y.c, h.c*y.c⟩

def invert (s : ℝ) (p h f : Triple) : Triple :=
  let y10 := f.c / h.c
  let y9 := (f.b - h109 s p h*y10)/h.b
  let y8 := (f.a - h98 s p h*y9 - h108 s p h*y10)/h.a
  ⟨y8,y9,y10⟩

def regular (h : Triple) : Prop := h.a ≠ 0 ∧ h.b ≠ 0 ∧ h.c ≠ 0

theorem triangle (s : ℝ) (p h y : Triple) :
    suffix (localJ s p h y) = transpose s p h y := by
  simp only [suffix, localJ, transpose, h98, h109, h108, Triple.mk.injEq]
  constructor
  · ring
  constructor <;> ring

theorem dual (s : ℝ) (p h y v : Triple) :
    dot y (forward s p h v) = dot (transpose s p h y) v := by
  unfold dot forward transpose
  ring

theorem substitution (s : ℝ) (p h y : Triple) (hr : regular h) :
    invert s p h (transpose s p h y) = y := by
  obtain ⟨ha,hb,hc⟩ := hr
  have b : (h.b*y.b + h109 s p h*y.c - h109 s p h*y.c)/h.b = y.b := by
    rw [add_sub_cancel_right, mul_div_cancel_left₀ _ hb]
  have a : (h.a*y.a + h98 s p h*y.b + h108 s p h*y.c -
      h98 s p h*y.b - h108 s p h*y.c)/h.a = y.a := by
    rw [div_eq_iff ha]
    ring
  simp only [invert, transpose, mul_div_cancel_left₀ _ hc, b, a]

theorem right_inverse (s : ℝ) (p h f : Triple) (hr : regular h) :
    transpose s p h (invert s p h f) = f := by
  obtain ⟨ha,hb,hc⟩ := hr
  let y := invert s p h f
  have c : h.c*y.c = f.c := mul_div_cancel₀ _ hc
  have b : h.b*y.b = f.b - h109 s p h*y.c := mul_div_cancel₀ _ hb
  have a : h.a*y.a = f.a - h98 s p h*y.b - h108 s p h*y.c := mul_div_cancel₀ _ ha
  change transpose s p h y = f
  calc
    _ = ⟨f.a, f.b, f.c⟩ := by
      simp only [transpose, Triple.mk.injEq, a, b, c]
      constructor
      · ring
      constructor
      · ring
      · trivial
    _ = f := rfl

theorem unique (s : ℝ) (p h : Triple) (hr : regular h) :
    Function.Injective (transpose s p h) := by
  intro y z eq
  exact (substitution s p h y hr).symm.trans
    ((congrArg (invert s p h) eq).trans (substitution s p h z hr))

theorem reconstruct (s : ℝ) (p h y : Triple) (hr : regular h) :
    let f := suffix (localJ s p h y)
    invert s p h f = y ∧
    mismatch p (invert s p h f) = ⟨y.a-p.a, y.b-p.b, y.c-p.c⟩ := by
  dsimp only
  rw [triangle, substitution s p h y hr]
  exact ⟨rfl,rfl⟩

/-- Gegenkraft zur alten Gewichtsableitung A bei w = s y. -/
def counter (s : ℝ) (A : Triple) : Triple := ⟨-s*A.a, -s*A.b, -s*A.c⟩

theorem work (s : ℝ) (p h y A v u : Triple) :
    dot (localJ s p h y) (clocks v) + s*dot A u =
      -(dot (transpose s p h y) v + dot (counter s A) u) := by
  rw [← triangle]
  unfold dot suffix clocks counter
  ring

/-- Schreibt man die Abweichung als d = y − p, ist δy = δp + δd. -/
theorem change_coordinates (f g v u : Triple) :
    dot f v + dot g u = dot ⟨f.a+g.a, f.b+g.b, f.c+g.c⟩ v +
      dot g (mismatch v u) := by
  unfold dot mismatch
  ring

/-!
Anteile aus der Vergangenheit bis einschliesslich 7 sind je ein Polynom
A + 2 B z + C z² in z = tᵢ−t₇. Der konstante Anteil enthält die 19.
Die drei internen Koeffizienten lauten 1, −9 und 1.
-/
structure Poly where
  A : ℝ
  B : ℝ
  C : ℝ

def value (l : Poly) (z : ℝ) : ℝ := l.A + 2*l.B*z + l.C*z^2

def slope (l : Poly) (z : ℝ) : ℝ := l.B + l.C*z

/-- Die bekannten Ausgangskoeffizienten c und Alter dᵢ = t₇−tᵢ
genügen für den gesamten Anteil der Vergangenheit bis 7. -/
def moments {ι : Type*} (S : Finset ι) (c d : ι → ℝ) : Poly :=
  ⟨19 + ∑ i ∈ S, c i * (d i)^2, ∑ i ∈ S, c i * d i, ∑ i ∈ S, c i⟩

theorem moment_value {ι : Type*} (S : Finset ι) (c d : ι → ℝ) (z : ℝ) :
    value (moments S c d) z = 19 + ∑ i ∈ S, c i * (z+d i)^2 := by
  simp only [value, moments, Finset.mul_sum, Finset.sum_mul, add_assoc,
    ← Finset.sum_add_distrib]
  congr 1
  apply Finset.sum_congr rfl
  intro i _
  ring

theorem moment_slope {ι : Type*} (S : Finset ι) (c d : ι → ℝ) (z : ℝ) :
    slope (moments S c d) z = ∑ i ∈ S, c i * (z+d i) := by
  simp only [slope, moments, Finset.sum_mul, ← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro i _
  ring

def weightForce (s : ℝ) (l n r : Poly) (p : Triple) : Triple :=
  ⟨s/2 * value l p.a,
   s/2 * (value n (p.a+p.b) + p.b^2),
   s/2 * (value r (p.a+p.b+p.c) - 9*(p.b+p.c)^2 + p.c^2)⟩

def diagonal (s : ℝ) (l n r : Poly) (p : Triple) : Triple :=
  ⟨s * slope l p.a,
   s * (slope n (p.a+p.b) + p.b),
   s * (slope r (p.a+p.b+p.c) - 9*(p.b+p.c) + p.c)⟩

def shift (p v : Triple) (z : ℝ) : Triple :=
  ⟨p.a + z*v.a, p.b + z*v.b, p.c + z*v.c⟩

def energy (s : ℝ) (l n r : Poly) (p y : Triple) : ℝ :=
  -dot (weightForce s l n r p) y

theorem polynomial (l : Poly) {z : ℝ → ℝ} {v : ℝ} (h : HasDerivAt z v 0) :
    HasDerivAt (fun a => value l (z a)) (2*slope l (z 0)*v) 0 := by
  have e := ((hasDerivAt_const (0:ℝ) l.A).fun_add (h.const_mul (2*l.B))).fun_add
    ((h.fun_pow 2).const_mul l.C)
  convert e using 1
  unfold slope
  ring

/-- Die drei Zeilen von H sind die Ableitungen der Gewichtsreaktionen. -/
theorem jacobian (s : ℝ) (l n r : Poly) (p v : Triple) :
    let t := forward s p (diagonal s l n r p) v
    HasDerivAt (fun z => (weightForce s l n r (shift p v z)).a) t.a 0 ∧
    HasDerivAt (fun z => (weightForce s l n r (shift p v z)).b) t.b 0 ∧
    HasDerivAt (fun z => (weightForce s l n r (shift p v z)).c) t.c 0 := by
  have a : HasDerivAt (fun z => (shift p v z).a) v.a 0 := by
    simpa [shift] using ((hasDerivAt_id' (0:ℝ)).mul_const v.a).const_add p.a
  have b : HasDerivAt (fun z => (shift p v z).b) v.b 0 := by
    simpa [shift] using ((hasDerivAt_id' (0:ℝ)).mul_const v.b).const_add p.b
  have c : HasDerivAt (fun z => (shift p v z).c) v.c 0 := by
    simpa [shift] using ((hasDerivAt_id' (0:ℝ)).mul_const v.c).const_add p.c
  have a8 := (polynomial l a).const_mul (s/2)
  have a9 := ((polynomial n (a.fun_add b)).fun_add (b.fun_pow 2)).const_mul (s/2)
  have a10 := (((polynomial r ((a.fun_add b).fun_add c)).fun_sub
    (((b.fun_add c).fun_pow 2).const_mul 9)).fun_add (c.fun_pow 2)).const_mul (s/2)
  refine ⟨?_,?_,?_⟩
  · convert a8 using 1
    simp only [diagonal, forward, shift, zero_mul, add_zero]
    ring
  · convert a9 using 1
    simp only [diagonal, forward, h98, shift, zero_mul, add_zero]
    ring
  · convert a10 using 1
    simp only [diagonal, forward, h108, h109, shift, zero_mul, add_zero]
    ring

/-- Die negative Variation der alten Wirkung liefert beide Gegenkräfte. -/
theorem variation (s : ℝ) (l n r : Poly) (p y v u : Triple) :
    HasDerivAt (fun z => energy s l n r (shift p v z) (shift y u z))
      (-(dot (transpose s p (diagonal s l n r p) y) v +
        dot (weightForce s l n r p) u)) 0 := by
  have a : HasDerivAt (fun z => (shift y u z).a) u.a 0 := by
    simpa [shift] using ((hasDerivAt_id' (0:ℝ)).mul_const u.a).const_add y.a
  have b : HasDerivAt (fun z => (shift y u z).b) u.b 0 := by
    simpa [shift] using ((hasDerivAt_id' (0:ℝ)).mul_const u.b).const_add y.b
  have c : HasDerivAt (fun z => (shift y u z).c) u.c 0 := by
    simpa [shift] using ((hasDerivAt_id' (0:ℝ)).mul_const u.c).const_add y.c
  obtain ⟨f,g,h⟩ := jacobian s l n r p v
  rw [← dual]
  convert (((f.fun_mul a).fun_add (g.fun_mul b)).fun_add (h.fun_mul c)).neg using 1
  have z (x y : Triple) : shift x y 0 = x := by simp [shift]
  simp only [dot, z]
  ring

end
end X6Drei.Antwort
