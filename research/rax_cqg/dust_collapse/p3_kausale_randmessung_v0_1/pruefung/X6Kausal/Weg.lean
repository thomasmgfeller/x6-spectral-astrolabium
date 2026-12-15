-- SPDX-License-Identifier: Apache-2.0
import X6Kausal.Ordnung
import X6Kausal.Potential

namespace X6Kausal.Weg
open X6Rand.Variation X6Kausal.Ordnung X6Kausal.Potential
noncomputable section
set_option maxHeartbeats 4000000

def age (t : ℕ → ℝ) (i : ℕ) : ℝ := t 7 - t i

def shell0 (d : ℕ → ℝ) := d 14 + d 18 + d 19 + d 22
def shell1 (d : ℕ → ℝ) := d 12 + d 13
def shell2 (d : ℕ → ℝ) := d 11 + d 16 + d 17 + d 20

def alpha (d : ℕ → ℝ) := -9 * shell0 d + 16 * shell1 d - 8 * shell2 d
def beta (d : ℕ → ℝ) := 16 * shell0 d - 8 * shell1 d
def gamma (d : ℕ → ℝ) :=
  let q := fun i => d i ^ 2
  (25 * shell0 q - 24 * shell1 q + 8 * shell2 q) / 2

/-- Am Ereignis 8, noch ohne die Uhr bei 9. -/
def length8 (d : ℕ → ℝ) (x : ℝ) := (39*x + beta d)/40
def base8 (d : ℕ → ℝ) (x : ℝ) := 37*x^2 + (beta d - alpha d)*x + gamma d

def work (L B z : ℝ) := B + 20*z*(2*L+z)
def forecast (d : ℕ → ℝ) (x y : ℝ) :=
  work (length8 d x) (base8 d x) (y-x)

theorem agrees {n : ℕ} {c : ℕ → ℕ → ℝ} (hn : n = 25 ∨ n = 26)
    (hc : OnColumns n c) (t : ℕ → ℝ) :
    forecast (age t) (t 8 - t 7) (t 9 - t 7) =
    (F (Finset.range n) c t 9 - F (Finset.range n) c t 8) / 2 := by
  rw [row8 hn hc, row9 hn hc]
  unfold forecast work length8 base8 alpha beta gamma
  dsimp only [shell0, shell1, shell2, age]
  ring

theorem telescopes (a b c : ℝ) : (b-a) + (c-b) = c-a := by ring

theorem shift (t : ℕ → ℝ) (a : ℝ) (i : ℕ) :
    age (fun j => t j+a) i = age t i := by simp [age]

theorem scale (d : ℕ → ℝ) (x y k : ℝ) :
    forecast (fun i => k*d i) (k*x) (k*y) = k^2 * forecast d x y := by
  unfold forecast work length8 base8 alpha beta gamma
  dsimp only [shell0, shell1, shell2]
  ring

theorem positive {d : ℕ → ℝ} {x : ℝ} (hx : 0 < x) (h : shell1 d ≤ 2 * shell0 d) :
    0 < length8 d x := by unfold length8 beta; linarith

/-- Das Quadrat des verlängerten Wegs bestimmt die Differenz. -/
theorem difference (L B z h : ℝ) :
    work L B (z+h) - work L B z = 20*h*(2*(L+z)+h) := by unfold work; ring

theorem arc (L B z : ℝ) :
    work L B z - B = 20 * ((L+z)^2-L^2) := by unfold work; ring

theorem slope (L B z : ℝ) :
    HasDerivAt (work L B) (40*(L+z)) z := by
  have e := ((hasDerivAt_id' z).const_mul 20).fun_mul
    ((hasDerivAt_id' z).const_add (2*L))
  convert e.const_add B using 1
  ring

theorem monotone {L z h : ℝ} (B : ℝ) (hl : 0 < L) (hz : 0 ≤ z) (hh : 0 < h) :
    work L B z < work L B (z+h) := by
  rw [← sub_pos, difference]
  exact mul_pos (by linarith) (by linarith)

/-- Ein einziger Wert für identische Vergangenheitsdaten kann nicht zwei
frei gewählte Verzögerungen abdecken. Keine Stationaritätsannahme hier. -/
theorem two_delays {L z h : ℝ} (B p : ℝ) (hl : 0 < L) (hz : 0 ≤ z) (hh : 0 < h) :
    ¬ (p = work L B z ∧ p = work L B (z+h)) := by
  rintro ⟨a,b⟩
  exact (monotone B hl hz hh).ne (a.symm.trans b)

theorem bound {A : ℝ → ℝ → ℝ} {a b L B z p q : ℝ} (hab : a < b)
    (hc : ∀ᶠ y in nhds z, Cancels A (work L B) a b y)
    (hp : HasDerivAt (A b) p z) (hq : HasDerivAt (A a) q z) :
    |(a-b)*(40*(L+z))|/2 ≤ max |p| |q| := by
  rw [← local_reaction hab hc (slope L B z) hp hq]
  exact half_gap _ _

end
end X6Kausal.Weg
