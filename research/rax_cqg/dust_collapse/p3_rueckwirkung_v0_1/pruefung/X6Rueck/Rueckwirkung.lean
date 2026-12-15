-- SPDX-License-Identifier: Apache-2.0
import X6Rueck.Feld

/-!
# Rückwirkung des Inneren und Änderung des Gewichtskontrasts

Die erste Rechnung gilt für ein lineares System, beispielsweise die
Linearisierung an einem stationären Zustand. Die zweite Rechnung verwendet
die Kraftgesetze des Felds direkt und gilt auch für endliche Änderungen.
-/
namespace X6Rueck.Rueckwirkung
noncomputable section

variable {U Z I E : Type*} [AddCommGroup U] [Module ℝ U] [AddCommGroup Z] [Module ℝ Z]
  [AddCommGroup I] [Module ℝ I] [AddCommGroup E] [Module ℝ E]
  (A : U ≃ₗ[ℝ] I) (B : Z →ₗ[ℝ] I) (C : U →ₗ[ℝ] E) (D : Z →ₗ[ℝ] E)

def schur : Z →ₗ[ℝ] E := D - C.comp (A.symm.toLinearMap.comp B)

def coupled (r : I) (s : E) (u : U) (z : Z) : Prop :=
  A u + B z = r ∧ C u + D z = s

theorem schur_apply (z : Z) : schur A B C D z = D z - C (A.symm (B z)) := rfl

theorem interior (r : I) (u : U) (z : Z) :
    A u + B z = r ↔ u = A.symm (r - B z) := by
  rw [A.eq_symm_apply,eq_sub_iff_add_eq]

theorem response (r : I) (z : Z) :
    C (A.symm (r - B z)) + D z = C (A.symm r) + schur A B C D z := by
  rw [map_sub,map_sub,schur_apply,sub_add_eq_add_sub,add_sub_assoc]

theorem eliminate (r : I) (s : E) (u : U) (z : Z) :
    coupled A B C D r s u z ↔
      u = A.symm (r - B z) ∧ schur A B C D z = s - C (A.symm r) := by
  rw [coupled,interior,eq_sub_iff_add_eq']
  constructor <;> rintro ⟨rfl,h⟩ <;> refine ⟨rfl,?_⟩
  · rwa [← response]
  · rwa [response]

/-- Bei festgehaltenem Inneren löst z nur die Gleichung mit D.
Der ausgelassene Term entscheidet, ob z nach Rücksubstitution noch stimmt. -/
theorem frozen_iff (r : I) (s : E) (z : Z) (h : C (A.symm r) + D z = s) :
    (∃ u, coupled A B C D r s u z) ↔ C (A.symm (B z)) = 0 := by
  have e : D z = s - C (A.symm r) := eq_sub_iff_add_eq'.mpr h
  simp only [eliminate,schur_apply,← e,exists_eq_left,sub_eq_self]

theorem unique (h : Function.Injective (schur A B C D)) {r : I} {s : E} {u v : U} {z y : Z}
    (hu : coupled A B C D r s u z) (hv : coupled A B C D r s v y) :
    u = v ∧ z = y := by
  obtain ⟨eu,ez⟩ := (eliminate A B C D r s u z).mp hu
  obtain ⟨ev,ey⟩ := (eliminate A B C D r s v y).mp hv
  have e := h (ez.trans ey.symm)
  exact ⟨by rw [eu,ev,e],e⟩

theorem solve (h : Function.Bijective (schur A B C D)) (r : I) (s : E) :
    ∃! x : U × Z, coupled A B C D r s x.1 x.2 := by
  obtain ⟨z,hz⟩ := h.2 (s - C (A.symm r))
  have hx := (eliminate A B C D r s (A.symm (r - B z)) z).mpr ⟨rfl,hz⟩
  refine ⟨(A.symm (r - B z),z),hx,?_⟩
  intro x hy
  obtain ⟨a,b⟩ := unique A B C D h.1 hy hx
  exact Prod.ext a b

theorem difference {r r' : I} {s s' : E} {u u' : U} {z z' : Z}
    (h : coupled A B C D r s u z) (h' : coupled A B C D r' s' u' z') :
    coupled A B C D (r'-r) (s'-s) (u'-u) (z'-z) := by
  unfold coupled
  rw [map_sub,map_sub,map_sub,map_sub,← h'.1,← h.1,← h'.2,← h.2]
  simp only [add_sub_add_comm,and_self]

open X6Rueck.Feld

/-- Die ersten zwei Komponenten der Tripel gehören zu 8 und 9.
Die Konvention lautet wᵢ = s(1+ρᵢ). -/
def contrast (s : ℝ) (ρ : Triple) := s*(1+ρ.y) - s*(1+ρ.x)

/-- Die Eingaben sind die Änderungen der Takte und der beiden Feldkräfte.
Die Bezugsgewichte und die Feldwerte kommen in der Auslese nicht vor. -/
def read (k s : ℝ) (de df dg : Triple) :=
  s*((de.y-de.x) + (df.y-dg.y-df.x+dg.x)/k)

variable {k m : ℝ}

theorem force_difference (k : ℝ) (q e ρ : Triple) :
    sub (force k q e) (force k q ρ) = scale k (sub ρ e) := by
  simp only [force,scale,sub,Triple.mk.injEq]
  refine ⟨?_,?_,?_⟩ <;> ring

theorem contrast_change (hk : k ≠ 0) (s : ℝ) (e ρ q e' ρ' q' : Triple) :
    contrast s ρ' - contrast s ρ = read k s (sub e' e)
      (sub (force k q' e') (force k q e)) (sub (force k q' ρ') (force k q ρ)) := by
  have eq (a b c d : Triple) :
      (sub a b).y-(sub c d).y-(sub a b).x+(sub c d).x =
      (sub a c).y-(sub b d).y-(sub a c).x+(sub b d).x := by
    unfold sub
    ring
  rw [read,eq,force_difference,force_difference]
  simp only [scale,sub,← mul_sub,← mul_add,mul_div_cancel_left₀ _ hk]
  unfold contrast
  ring

/-- Bei gemeinsamer Präparation hängt die Änderung beider Kräfte nur von
den Änderungen der Eingaben e und ρ ab. Die Invertierbarkeit des Feldblocks
wird über die Annahme zur Determinante benutzt. -/
theorem effective_force_change (hd : det m ≠ 0) (k a b : ℝ) (q q' e ρ de dρ : Triple)
    (h : mat m q = rhs m a b e ρ)
    (h' : mat m q' = rhs m a b (add e de) (add ρ dρ)) :
    let dq := scale (-1) (inv m (add de dρ))
    sub (force k q' (add e de)) (force k q e) = force k dq de ∧
    sub (force k q' (add ρ dρ)) (force k q ρ) = force k dq dρ := by
  have eq : q' = sub q (inv m (add de dρ)) := by
    rw [(solve_iff hd _ _ _ _ _).mp h',(solve_iff hd _ _ _ _ _).mp h,superposition]
  rw [eq]
  simp only [force,scale,add,sub,Triple.mk.injEq]
  refine ⟨⟨?_,?_,?_⟩,⟨?_,?_,?_⟩⟩ <;> ring

end
end X6Rueck.Rueckwirkung
