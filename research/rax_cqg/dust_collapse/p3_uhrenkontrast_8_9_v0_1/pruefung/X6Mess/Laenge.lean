-- SPDX-License-Identifier: Apache-2.0
import Mathlib.Topology.MetricSpace.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-!
# Widerstandsgeometrie des isolierten Wegs 7–8–9

Die gemessenen positiven Mischantworten der beiden Links werden als
Leitwerte g und k verwendet. E ist die positiv gewichtete quadratische
Form nur dieses Wegs. Die Knoten 0, 1, 2 von Fin 3 bezeichnen 7, 8, 9.
Eine gemeinsame positive Verstärkung ändert die Einheit der Längen.
Eine Deutung als räumliche Eigenlänge wird hier nicht vorausgesetzt.
-/
namespace X6Mess.Laenge
noncomputable section

def E (g k x y : ℝ) := g*x^2 + k*y^2
def series (g k : ℝ) := g*k/(g+k)

variable {g k : ℝ}

theorem square (hg : 0 < g) (hk : 0 < k) {x y V : ℝ} (fix : x+y=V) :
    E g k x y = series g k * V^2 + (g*x-k*y)^2/(g+k) := by
  subst V
  unfold E series
  have hs := add_pos hg hk
  field_simp
  ring

theorem lower (hg : 0 < g) (hk : 0 < k) {x y V : ℝ} (fix : x+y=V) :
    series g k * V^2 ≤ E g k x y := by
  rw [square hg hk fix]
  exact le_add_of_nonneg_right (div_nonneg (sq_nonneg _) (add_pos hg hk).le)

theorem equality_iff (hg : 0 < g) (hk : 0 < k) {x y V : ℝ} (fix : x+y=V) :
    E g k x y = series g k * V^2 ↔ g*x = k*y := by
  rw [square hg hk fix,add_eq_left,div_eq_zero_iff]
  simp only [(add_pos hg hk).ne',or_false,sq_eq_zero_iff,sub_eq_zero]

theorem optimum (hg : 0 < g) (hk : 0 < k) (V : ℝ) :
    k*V/(g+k) + g*V/(g+k) = V ∧
    E g k (k*V/(g+k)) (g*V/(g+k)) = series g k * V^2 := by
  have hs := add_pos hg hk
  have fix : k*V/(g+k) + g*V/(g+k) = V := by field_simp; ring
  refine ⟨fix,(equality_iff hg hk fix).mpr ?_⟩
  ring

theorem minimum (hg : 0 < g) (hk : 0 < k) (V : ℝ) :
    IsLeast {q : ℝ | ∃ x y : ℝ, x+y=V ∧ E g k x y = q} (series g k * V^2) := by
  constructor
  · exact ⟨_, _, optimum hg hk V⟩
  · rintro _ ⟨x,y,fix,rfl⟩
    exact lower hg hk fix

theorem unique (hg : 0 < g) (hk : 0 < k) {x y V : ℝ} (fix : x+y=V)
    (eq : E g k x y = series g k * V^2) :
    x = k*V/(g+k) ∧ y = g*V/(g+k) := by
  have current := (equality_iff hg hk fix).mp eq
  subst V
  constructor <;> rw [eq_div_iff (add_pos hg hk).ne'] <;> linarith only [current]

theorem resistance (hg : 0 < g) (hk : 0 < k) :
    1 / series g k = 1/g + 1/k := by
  unfold series
  have hs := add_pos hg hk
  field_simp
  ring

def coord (g k : ℝ) : Fin 3 → ℝ
  | 0 => 0
  | 1 => 1/g
  | _ => 1/g + 1/k

theorem increasing (hg : 0 < g) (hk : 0 < k) : StrictMono (coord g k) := by
  intro a b h
  have pairs : (a=0 ∧ b=1) ∨ (a=0 ∧ b=2) ∨ (a=1 ∧ b=2) := by omega
  rcases pairs with ⟨rfl,rfl⟩ | ⟨rfl,rfl⟩ | ⟨rfl,rfl⟩
  · exact one_div_pos.mpr hg
  · exact add_pos (one_div_pos.mpr hg) (one_div_pos.mpr hk)
  · exact lt_add_of_pos_right _ (one_div_pos.mpr hk)

/-- Eigene Metrik auf dem Weg. Die Standardinstanz für Fin 3 bleibt unverändert. -/
def metric (hg : 0 < g) (hk : 0 < k) : MetricSpace (Fin 3) :=
  MetricSpace.induced (coord g k) (increasing hg hk).injective inferInstance

def D (g k : ℝ) (a b : Fin 3) : ℝ := dist (coord g k a) (coord g k b)

theorem induced (hg : 0 < g) (hk : 0 < k) (a b : Fin 3) :
    (metric hg hk).dist a b = D g k a b := rfl

theorem metric_laws (hg : 0 < g) (hk : 0 < k) (a b c : Fin 3) :
    0 ≤ D g k a b ∧ (D g k a b = 0 ↔ a=b) ∧ D g k a b = D g k b a ∧
    D g k a c ≤ D g k a b + D g k b c := by
  unfold D
  exact ⟨dist_nonneg,dist_eq_zero.trans (increasing hg hk).injective.eq_iff,
    dist_comm _ _,dist_triangle _ _ _⟩

theorem links (hg : 0 < g) (hk : 0 < k) :
    D g k 0 1 = 1/g ∧ D g k 1 2 = 1/k ∧ D g k 0 2 = 1/series g k := by
  have a := one_div_pos.mpr hg
  have b := one_div_pos.mpr hk
  unfold D
  rw [resistance hg hk,dist_comm,Real.dist_eq,
    dist_comm (coord g k 1),Real.dist_eq,dist_comm (coord g k 0),Real.dist_eq]
  change |1/g - 0| = 1/g ∧ |1/g + 1/k - 1/g| = 1/k ∧ |1/g + 1/k - 0| = 1/g + 1/k
  rw [sub_zero,sub_zero,add_sub_cancel_left,abs_of_pos a,abs_of_pos b,abs_of_pos (add_pos a b)]
  exact ⟨rfl,rfl,rfl⟩

theorem additive (hg : 0 < g) (hk : 0 < k) :
    D g k 0 2 = D g k 0 1 + D g k 1 2 := by
  obtain ⟨x,y,z⟩ := links hg hk
  rw [x,y,z,resistance hg hk]

theorem contrast (hg : 0 < g) (hk : 0 < k) :
    (D g k 1 2 - D g k 0 1) / (D g k 1 2 + D g k 0 1) = (g-k)/(g+k) := by
  obtain ⟨x,y,_⟩ := links hg hk
  rw [x,y,div_eq_div_iff (add_pos (one_div_pos.mpr hk) (one_div_pos.mpr hg)).ne'
    (add_pos hg hk).ne']
  field_simp

theorem scaled {s : ℝ} (hs : 0 < s) (a b : Fin 3) :
    D (s*g) (s*k) a b = D g k a b / s := by
  have scale (i : Fin 3) : coord (s*g) (s*k) i = coord g k i / s := by
    have cases : i = 0 ∨ i = 1 ∨ i = 2 := by omega
    rcases cases with rfl | rfl | rfl
    · exact (zero_div s).symm
    · change 1/(s*g) = (1/g)/s
      rw [div_div, mul_comm s g]
    · change 1/(s*g) + 1/(s*k) = (1/g+1/k)/s
      rw [add_div,div_div,div_div,mul_comm s g,mul_comm s k]
  unfold D
  rw [Real.dist_eq,Real.dist_eq,scale,scale,← sub_div,abs_div,abs_of_pos hs]

theorem calibrated_position (hg : 0 < g) (hk : 0 < k) {s : ℝ} (hs : 0 < s) :
    D (s*g) (s*k) 0 1 / D (s*g) (s*k) 0 2 = k/(g+k) := by
  obtain ⟨x,_,z⟩ := links (mul_pos hs hg) (mul_pos hs hk)
  rw [x,z,resistance (mul_pos hs hg) (mul_pos hs hk)]
  have total := add_pos hg hk
  rw [div_eq_div_iff
    (add_pos (one_div_pos.mpr (mul_pos hs hg)) (one_div_pos.mpr (mul_pos hs hk))).ne'
    total.ne']
  field_simp
  ring

/-- Erweitert man genau die Dreiergruppe um den direkten 7→9-Term
der Schicht 1, bleibt der Zusatz bei festem Gesamtabfall konstant. -/
def direct (g k x y : ℝ) : ℝ := E g k x y - 9*k*(x+y)^2

theorem direct_minimum (hg : 0 < g) (hk : 0 < k) (V : ℝ) :
    IsLeast {q : ℝ | ∃ x y : ℝ, x+y=V ∧ direct g k x y = q}
      ((series g k - 9*k)*V^2) := by
  constructor
  · obtain ⟨fix,eq⟩ := optimum hg hk V
    refine ⟨_,_,fix,?_⟩
    unfold direct
    rw [eq,fix]
    ring
  · rintro _ ⟨x,y,fix,rfl⟩
    unfold direct
    rw [fix]
    linarith only [lower hg hk fix]

theorem direct_negative (hg : 0 < g) (hk : 0 < k) {V : ℝ} (hv : V ≠ 0) :
    (series g k - 9*k)*V^2 < 0 := by
  have lt : series g k < k := by
    unfold series
    rw [div_lt_iff₀ (add_pos hg hk)]
    linarith only [sq_pos_of_pos hk]
  exact mul_neg_of_neg_of_pos (by linarith only [lt,hk]) (sq_pos_of_ne_zero hv)

theorem direct_indefinite (hg : 0 < g) (hk : 0 < k) :
    direct g k 0 1 < 0 ∧ 0 < direct g k 1 (-1) := by
  norm_num [direct,E]
  constructor <;> linarith only [hg,hk]

end
end X6Mess.Laenge
