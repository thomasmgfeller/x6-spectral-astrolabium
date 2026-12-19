-- SPDX-License-Identifier: Apache-2.0
import Init

/-!
# X6 • Three finite tests for proposed growth rules

Target: Lean 4.24.0, bundled Init only. Run: lean NoGo.lean
Each result is conditional. The caller must justify the interpretation of the
inputs. These lemmas do not inspect a program, a poset or a physical model.
Nat is unbounded. Integer weights can represent exact rational weights after
clearing a common denominator. There is no floating-point comparison.
-/

set_option autoImplicit false

namespace X6.NoGo

/- 1. Positive Bell ratio test, Rideout and Sorkin, gr-qc/9904062, Eq. (2).
   The first pair belongs to the full parent. The second pair belongs to the
   union of the two precursor sets, with the same two births matched.
   These can be weights with a common normalizer within each parent.
   Check positivity before using the test. Zero-rate cases need separate rules. -/

def BellPair (x y u v : Nat) : Prop :=
  0 < x ∧ 0 < y ∧ 0 < u ∧ 0 < v ∧ x * v = u * y

/-- If the first weight alone is multiplied by N+1, a changed N breaks the ratio. -/
theorem bell_one_sided {a b n m : Nat} (ha : 0 < a) (hb : 0 < b) (hne : n ≠ m) :
    ¬ BellPair (n.succ * a) b (m.succ * a) b := by
  intro h
  have e : n.succ * a = m.succ * a :=
    Nat.eq_of_mul_eq_mul_right hb h.2.2.2.2
  exact hne (Nat.succ.inj (Nat.eq_of_mul_eq_mul_right ha e))

private theorem regroup (k l a b : Nat) :
    (k * a) * (l * b) = (k * l) * (a * b) := by
  rw [Nat.mul_assoc k a (l * b), Nat.mul_left_comm a l b,
      Nat.mul_assoc k l (a * b)]

/-- A common positive factor in each parent cancels, even if it depends on N. -/
theorem bell_common_factor {a b k l : Nat} (ha : 0 < a) (hb : 0 < b)
    (hk : 0 < k) (hl : 0 < l) :
    BellPair (k * a) (k * b) (l * a) (l * b) := by
  refine ⟨Nat.mul_pos hk ha, Nat.mul_pos hk hb, Nat.mul_pos hl ha,
          Nat.mul_pos hl hb, ?_⟩
  rw [regroup k l a b, regroup l k a b, Nat.mul_comm k l]

/- 2. A symmetry of the whole input, including all pre-existing marks, fixes
   x0 but moves every permitted output. A tie, a distribution, or an orbit
   can provide a fixed output in a different output space. -/

theorem no_equivariant_choice {X Y : Type} (act : X → X) (move : Y → Y)
    (x0 : X) (fixed : act x0 = x0) (free : ∀ y, move y ≠ y) :
    ¬ ∃ f : X → Y, ∀ x, f (act x) = move (f x) := by
  intro h
  cases h with
  | intro f hf => exact free (f x0) ((hf x0).symm.trans (congrArg f fixed))

theorem no_two_arm_choice {X : Type} (act : X → X) (x0 : X)
    (fixed : act x0 = x0) :
    ¬ ∃ f : X → Bool, ∀ x, f (act x) = Bool.not (f x) := by
  apply no_equivariant_choice act Bool.not x0 fixed
  intro y
  cases y <;> decide

/- 3. Two positive classes with unfiltered masses a,b. Their retention
   probabilities are r/D and s/D where D > 0 and 0 ≤ r,s ≤ D.
   The common D cancels. Equality of class-A shares is the cross-product
   identity below, provided a*r+b*s > 0. This is a population statement,
   not a finite-sample or Markov-chain convergence theorem. -/

theorem share_identity_iff {a b r s : Nat} (ha : 0 < a) (hb : 0 < b) :
    (a * r) * (a + b) = a * (a * r + b * s) ↔ r = s := by
  rw [Nat.mul_add (a * r) a b, Nat.mul_add a (a * r) (b * s),
      Nat.mul_comm (a * r) a, Nat.mul_assoc a r b, Nat.mul_comm r b]
  constructor
  · intro h
    exact Nat.eq_of_mul_eq_mul_left hb
      (Nat.eq_of_mul_eq_mul_left ha (Nat.add_left_cancel h))
  · intro h
    rw [h]

theorem postselection_changes_share {a b r s : Nat}
    (ha : 0 < a) (hb : 0 < b) (hne : r ≠ s) :
    0 < a * r + b * s ∧ (a * r) * (a + b) ≠ a * (a * r + b * s) := by
  constructor
  · cases r with
    | zero =>
      cases s with
      | zero => exact False.elim (hne rfl)
      | succ t =>
        exact Nat.lt_of_lt_of_le (Nat.mul_pos hb (Nat.succ_pos t))
          (Nat.le_add_left _ _)
    | succ t =>
      exact Nat.lt_of_lt_of_le (Nat.mul_pos ha (Nat.succ_pos t))
        (Nat.le_add_right _ _)
  · intro h
    exact hne ((share_identity_iff ha hb).mp h)

#print axioms bell_one_sided
#print axioms bell_common_factor
#print axioms no_equivariant_choice
#print axioms no_two_arm_choice
#print axioms share_identity_iff
#print axioms postselection_changes_share

end X6.NoGo
