-- SPDX-License-Identifier: Apache-2.0
import X6.Anfang
import X6.Spaet

/-!
# Gemeinsamer Ausschluss auf den 25 Paaren aus Ordnung und Auswertestelle
Die Zeitquader und die Zeitordnung sind Eingaben. Die Hypothese betrifft
einen konstanten Tensor auf der gesamten lokalen Vergangenheit samt Ziel.
Alle räumlichen Felder sind relativ zum Ziel und zur Uhr orthonormiert.
-/
namespace X6.Schluss
open X6.Ansatz X6.Ordnung

def Increasing (n j : ℕ) (t : Field) : Prop :=
  ∀ k, k ∈ (j :: past n j) → ∀ i, i ∈ past n k → t i < t k

def OnShell (n j : ℕ) (t : Field) : Prop :=
  Variation.F (past n j).toFinset (link n j) (diff t j) = 0

structure Axis (n j : ℕ) (t x : Field) : Prop where
  origin : x j = 0
  mixed : B n j (diff t j) x = 0
  unit : B n j x x = 1

structure Frame (n j : ℕ) (t x y z : Field) : Prop where
  first : Axis n j t x
  second : Axis n j t y
  third : Axis n j t z
  xy : B n j x y = 0
  xz : B n j x z = 0
  yz : B n j y z = 0
  causal : ∀ k, k ∈ (j :: past n j) → ∀ i, i ∈ past n k →
    (x i-x k)^2 + (y i-y k)^2 + (z i-z k)^2 ≤ (t k - t i)^2

theorem no_two {g : Positiv.Serie} {n j : ℕ} {t x y : Field}
    (hj : (n,j) ∈ casesEarly ++ late) (ht : box g t n j)
    (order : Increasing n j t) (eq : OnShell n j t)
    (ax : Axis n j t x) (ay : Axis n j t y) (xy : B n j x y = 0)
    (hc : cone n j t x y) : False := by
  rcases List.mem_append.mp hj with e | l
  · have clock : B n j (diff t j) (diff t j) = -1 :=
      (Variation.clock_iff _ _ _).mp eq
    have h := Anfang.bound e ht order ax.origin clock ax.mixed hc
    rw [ax.unit] at h
    norm_num at h
  · exact Spaet.exclusion l ht ax.origin ay.origin ax.mixed ay.mixed ax.unit xy ay.unit hc

theorem no_three {g : Positiv.Serie} {n j : ℕ} {t : Field}
    (hj : (n,j) ∈ casesEarly ++ late) (ht : box g t n j)
    (order : Increasing n j t) (eq : OnShell n j t) :
    ¬ ∃ x y z : Field, Frame n j t x y z := by
  rintro ⟨x,y,z,frame⟩
  apply no_two hj ht order eq frame.first frame.second frame.xy
  intro k hk i hi
  exact le_trans (le_add_of_nonneg_right (sq_nonneg _)) (frame.causal k hk i hi)

end X6.Schluss
