-- SPDX-License-Identifier: Apache-2.0
import Mathlib.Analysis.Calculus.MeanValue
import Mathlib.Topology.MetricSpace.Contracting
import Mathlib.LinearAlgebra.FiniteDimensional.Basic
import Mathlib.Tactic.Linarith

/-!
# Lokaler Einschluss der Nullstelle im reellen Banachraum

Für die Iteration x ↦ x − M(F x) bleibt M fest. Die Eindeutigkeit bezieht
sich ausschliesslich auf die angegebene abgeschlossene Kugel. In endlicher
Dimension folgt die Injektivität von M schon aus dem Defekt am Mittelpunkt.
-/
namespace X6Dynamik.Einschluss
open Metric Function Filter
open scoped NNReal Topology
noncomputable section

variable {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
variable {M : E →L[ℝ] E} {F : E → E} {c : E} {r : ℝ} {q : ℝ≥0}

def update (M : E →L[ℝ] E) (F : E → E) (x : E) : E := x - M (F x)

theorem distance (M : E →L[ℝ] E) (F : E → E) (x : E) :
    dist x (update M F x) = ‖M (F x)‖ := by
  rw [dist_eq_norm, update, sub_sub_cancel]

theorem fixed_iff (hm : Injective M) (x : E) : IsFixedPt (update M F) x ↔ F x = 0 := by
  change x - M (F x) = x ↔ _
  rw [sub_eq_self, ← M.map_zero, hm.eq_iff, M.map_zero]

/-- Die Iteration bleibt auch bei Gleichheit in der Radiusbedingung im Gebiet. -/
theorem invariant (hr : 0 ≤ r) (hl : LipschitzOnWith q (update M F) (closedBall c r))
    (he : ‖M (F c)‖ + q*r ≤ r) :
    Set.MapsTo (update M F) (closedBall c r) (closedBall c r) := by
  intro x hx
  have hc : c ∈ closedBall c r := mem_closedBall_self hr
  rw [mem_closedBall, dist_comm]
  calc
    _ ≤ dist c (update M F c) + dist (update M F c) (update M F x) := dist_triangle _ _ _
    _ ≤ ‖M (F c)‖ + (q:ℝ)*r := by
      rw [distance]
      exact add_le_add le_rfl ((hl.dist_le_mul c hc x hx).trans
        (mul_le_mul_of_nonneg_left (by rw [dist_comm]; exact mem_closedBall.mp hx) q.coe_nonneg))
    _ ≤ r := he

/-- A-posteriori-Abstand eines beliebigen Punkts der Kugel zur Nullstelle. -/
theorem error_bound (hq : q < 1) (hl : LipschitzOnWith q (update M F) (closedBall c r))
    {x y : E} (hx : x ∈ closedBall c r) (hy : y ∈ closedBall c r) (fy : F y = 0) :
    dist x y ≤ ‖M (F x)‖ / (1 - (q : ℝ)) := by
  have t := dist_triangle x (update M F x) y
  have h := hl.dist_le_mul x hx y hy
  rw [show update M F y = y by simp [update,fy]] at h
  rw [distance] at t
  rw [le_div_iff₀ (sub_pos.mpr (NNReal.coe_lt_one.mpr hq))]
  linarith only [t,h]

/-- Der Banachsche Fixpunktsatz liefert zugleich die Konvergenz vom Zentrum aus. -/
theorem convergence [CompleteSpace E] (hm : Injective M) (hr : 0 ≤ r) (hq : q < 1)
    (hl : LipschitzOnWith q (update M F) (closedBall c r)) (he : ‖M (F c)‖ + q*r ≤ r) :
    ∃ x ∈ closedBall c r, F x = 0 ∧
      Tendsto (fun n : ℕ => (update M F)^[n] c) atTop (𝓝 x) := by
  have hs := invariant hr hl he
  have ht : ContractingWith q (hs.restrict (update M F) (closedBall c r) (closedBall c r)) :=
    ⟨hq, LipschitzWith.of_dist_le_mul fun x y => hl.dist_le_mul x x.property y y.property⟩
  obtain ⟨x,hx,fx,lim,_⟩ := ContractingWith.exists_fixedPoint'
    isClosed_closedBall.isComplete hs ht (mem_closedBall_self hr : c ∈ closedBall c r)
    (edist_ne_top _ _)
  exact ⟨x,hx,(fixed_iff hm x).mp fx,lim⟩

theorem unique_zero [CompleteSpace E] (hm : Injective M) (hr : 0 ≤ r) (hq : q < 1)
    (hl : LipschitzOnWith q (update M F) (closedBall c r)) (he : ‖M (F c)‖ + q*r ≤ r) :
    ∃! x, x ∈ closedBall c r ∧ F x = 0 := by
  obtain ⟨x,hx,fx,_⟩ := convergence hm hr hq hl he
  refine ⟨x,⟨hx,fx⟩,?_⟩
  rintro y ⟨hy,fy⟩
  have b := error_bound hq hl hy hx fx
  rw [fy,map_zero,norm_zero,zero_div] at b
  exact dist_le_zero.mp b

variable {J : E → E →L[ℝ] E} {L : ℝ}

theorem differential {x : E} (h : HasFDerivAt F (J x) x) :
    HasFDerivAt (update M F) (ContinuousLinearMap.id ℝ E - M.comp (J x)) x :=
  (hasFDerivAt_id x).fun_sub (M.hasFDerivAt.comp x h)

/-- Auf der konvexen Kugel genügt eine gleichmässige Operatornormschranke. -/
theorem lipschitz (hd : ∀ x ∈ closedBall c r, HasFDerivAt F (J x) x)
    (hb : ∀ x ∈ closedBall c r, ‖ContinuousLinearMap.id ℝ E - M.comp (J x)‖ ≤ (q : ℝ)) :
    LipschitzOnWith q (update M F) (closedBall c r) := by
  apply LipschitzOnWith.of_dist_le_mul
  intro x hx y hy
  rw [dist_eq_norm,dist_eq_norm]
  exact (convex_closedBall c r).norm_image_sub_le_of_norm_hasFDerivWithin_le
    (f' := fun w => ContinuousLinearMap.id ℝ E - M.comp (J w))
    (fun w hw => (differential (hd w hw)).hasFDerivWithinAt) hb hy hx

/-- Die Jacobi-Matrix muss nur relativ zum Mittelpunkt kontrolliert werden. -/
theorem uniform_defect (hL : 0 ≤ L)
    (hj : ∀ x ∈ closedBall c r, ‖J x - J c‖ ≤ L * dist x c)
    (hd : ‖ContinuousLinearMap.id ℝ E - M.comp (J c)‖ + ‖M‖*L*r ≤ (q : ℝ)) :
    ∀ x ∈ closedBall c r, ‖ContinuousLinearMap.id ℝ E - M.comp (J x)‖ ≤ (q : ℝ) := by
  intro x hx
  have hw : ‖J x - J c‖ ≤ L*r :=
    (hj x hx).trans (mul_le_mul_of_nonneg_left (mem_closedBall.mp hx) hL)
  have hs : (ContinuousLinearMap.id ℝ E - M.comp (J c)) - M.comp (J x - J c) =
      ContinuousLinearMap.id ℝ E - M.comp (J x) := by
    rw [ContinuousLinearMap.comp_sub,sub_sub_sub_cancel_right]
  rw [← hs]
  apply (norm_sub_le _ _).trans
  apply le_trans _ hd
  rw [mul_assoc]
  exact add_le_add le_rfl ((M.opNorm_comp_le _).trans
    (mul_le_mul_of_nonneg_left hw (norm_nonneg _)))

/-- In endlicher Dimension erzwingt ein kleiner Defekt auch die Injektivität
des Vorkonditionierers. Über den Rang von M wird keine Zusatzannahme benötigt. -/
theorem injective_of_defect [FiniteDimensional ℝ E] {A : E →L[ℝ] E}
    (hd : ‖ContinuousLinearMap.id ℝ E - M.comp A‖ < 1) : Injective M := by
  have h : Injective (M.comp A) := by
    intro x y hxy
    by_contra ne
    have e := (ContinuousLinearMap.id ℝ E - M.comp A).le_opNorm (x-y)
    have z : (M.comp A) (x-y) = 0 := by rw [map_sub,hxy,sub_self]
    rw [ContinuousLinearMap.sub_apply,ContinuousLinearMap.id_apply,z,sub_zero] at e
    exact (not_lt_of_ge e) (by
      simpa using mul_lt_mul_of_pos_right hd (norm_pos_iff.mpr (sub_ne_zero.mpr ne)))
  have ha : Injective A.toLinearMap :=
    fun x y hxy => h (congrArg M hxy)
  have surj : Surjective A := LinearMap.surjective_of_injective ha
  intro u v huv
  obtain ⟨x,rfl⟩ := surj u
  obtain ⟨y,rfl⟩ := surj v
  exact congrArg A (h huv)

/-- Einschlusskriterium für das quadratische, endlichdimensionale Gleichungssystem. -/
theorem certificate [CompleteSpace E] [FiniteDimensional ℝ E]
    (hr : 0 ≤ r) (hq : q < 1) (hL : 0 ≤ L)
    (hf : ∀ x ∈ closedBall c r, HasFDerivAt F (J x) x)
    (hj : ∀ x ∈ closedBall c r, ‖J x - J c‖ ≤ L * dist x c)
    (hd : ‖ContinuousLinearMap.id ℝ E - M.comp (J c)‖ + ‖M‖*L*r ≤ (q : ℝ))
    (he : ‖M (F c)‖ + q*r ≤ r) : ∃! x, x ∈ closedBall c r ∧ F x = 0 := by
  have hu := uniform_defect hL hj hd
  have hm := injective_of_defect ((hu c (mem_closedBall_self hr)).trans_lt
    (NNReal.coe_lt_one.mpr hq))
  exact unique_zero hm hr hq (lipschitz hf hu) he

end
end X6Dynamik.Einschluss
