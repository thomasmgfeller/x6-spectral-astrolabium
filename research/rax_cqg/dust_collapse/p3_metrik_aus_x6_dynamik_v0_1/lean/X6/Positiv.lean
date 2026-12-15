/-
X6, Kapitel 4.2. Die beiden Eingangsquader sind aus #525 übernommen.
Der lokale Index 23 bezeichnet die Zielstelle, also auch die identische
Zeile 24 in N26. Zeitdaten in Einheiten von 10⁻¹², Feldwerte in Zehnteln.
-/
import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

namespace X6.Positiv

noncomputable section

set_option maxHeartbeats 3000000
set_option maxRecDepth 12000

inductive Serie where
  | H
  | G

open Serie

def edges : List (ℕ × ℕ) := [
  (0,1),
  (0,2), (1,2),
  (0,3), (1,3), (2,3),
  (0,4), (1,4), (2,4), (3,4),
  (0,5), (1,5), (2,5), (3,5),
  (0,6), (1,6), (2,6), (3,6),
  (0,15), (1,15), (2,15),
  (0,16), (1,16), (2,16), (15,16),
  (0,17),
  (0,19), (1,19), (2,19), (15,19), (16,19),
  (0,20),
  (0,21), (1,21), (2,21), (15,21), (16,21), (17,21), (19,21), (20,21), (22,21),
  (0,22), (1,22), (17,22), (20,22),
  (0,23), (1,23), (2,23), (3,23), (4,23), (5,23), (6,23), (15,23), (16,23), (17,23), (19,23), (20,23), (21,23), (22,23)]

def window : Serie → ℕ → ℤ × ℤ
  | H, 0 => (0, 0)
  | H, 1 => (1000000000000, 1000000000000)
  | H, 2 => (1999984741210, 2000015258790)
  | H, 3 => (3165000000000, 3169000000000)
  | H, 4 => (3866850342528, 3870854368204)
  | H, 5 => (3866850342528, 3870854368204)
  | H, 6 => (3866850342528, 3870854368204)
  | H, 15 => (2999984741210, 3000015258790)
  | H, 16 => (3999740631309, 4000259430149)
  | H, 17 => (4874999999999, 4875000000001)
  | H, 19 => (4999283103166, 5000717429556)
  | H, 20 => (4874999999999, 4875000000001)
  | H, 21 => (5226203714830, 5227252541291)
  | H, 22 => (5133541488209, 5134326299316)
  | H, 23 => (6438489724471, 6464044145372)
  | G, 0 => (0, 0)
  | G, 1 => (1000000000000, 1000000000000)
  | G, 2 => (1999997138977, 2000002861023)
  | G, 3 => (3165000000000, 3169000000000)
  | G, 4 => (3867410316167, 3870292065347)
  | G, 5 => (3867410316167, 3870292065347)
  | G, 6 => (3867410316167, 3870292065347)
  | G, 15 => (2999997138976, 3000002861024)
  | G, 16 => (3999951363683, 4000048638468)
  | G, 17 => (4846353650092, 4846353650094)
  | G, 19 => (4999865541250, 5000134477484)
  | G, 20 => (4846353650092, 4846353650094)
  | G, 21 => (5203000137632, 5203222289081)
  | G, 22 => (5109100147412, 5109242008495)
  | G, 23 => (6386666458987, 6396938481397)
  | _, _ => (0,0)

def yint : ℕ → ℤ
  | 3 | 15 | 19 => 10
  | 4 | 5 | 6 => 5
  | 17 | 20 => 15
  | 21 => 12
  | 22 => 13
  | _ => 0

def y (i : ℕ) : ℝ := (yint i : ℝ) / 10

abbrev Supported (i : ℕ) : Prop := i ≤ 6 ∨ (15 ≤ i ∧ i ≤ 23 ∧ i ≠ 18)

def InBox (g : Serie) (t : ℕ → ℝ) : Prop :=
  ∀ i, Supported i → ((window g i).1 : ℝ) ≤ 1000000000000 * t i ∧
       1000000000000 * t i ≤ ((window g i).2 : ℝ)

def eval (v : ℕ → ℝ) : ℝ :=
  (-8 * v 3 + v 4 + v 5 + v 6 - 8 * v 15 + 16 * v 16 +
   16 * v 17 - 9 * v 19 + 16 * v 20 + v 21 - 9 * v 22) / 19

def m (t : ℕ → ℝ) := eval (fun i => (t 23 - t i) * y i)
def b : ℝ := eval (fun i => y i ^ 2)
def h (t : ℕ → ℝ) := b + m t ^ 2
def x (t : ℕ → ℝ) (i : ℕ) := (y i + m t * (t 23 - t i)) / Real.sqrt (h t)

/-- Die hier festgehaltenen Daten bezeichnen 59 verschiedene geordnete Paare. -/
theorem edge_count : edges.length = 59 ∧ edges.Nodup := by decide

theorem b_eq : b = 3398 / 1900 := by norm_num [b, eval, y, yint]

/-- Alle Zahlen in den folgenden drei Funktionen haben Nenner 10⁸. -/
def low : Serie → ℤ | H => -8233000 | G => -6135321
def high : Serie → ℤ | H => -6025800 | G => -5164100
def kappa : Serie → ℤ | H => 108330800 | G => 106153650
def speed : Serie → ℝ | H => 809239/1000000 | G => 793189/1000000

theorem m_bounds (g : Serie) (t : ℕ → ℝ) (ht : InBox g t) :
    (low g : ℝ) / 100000000 ≤ m t ∧ m t ≤ (high g : ℝ) / 100000000 := by
  obtain ⟨a3, z3⟩ := ht 3 (by decide)
  obtain ⟨a4, z4⟩ := ht 4 (by decide)
  obtain ⟨a5, z5⟩ := ht 5 (by decide)
  obtain ⟨a6, z6⟩ := ht 6 (by decide)
  obtain ⟨a15, z15⟩ := ht 15 (by decide)
  obtain ⟨a17, z17⟩ := ht 17 (by decide)
  obtain ⟨a19, z19⟩ := ht 19 (by decide)
  obtain ⟨a20, z20⟩ := ht 20 (by decide)
  obtain ⟨a21, z21⟩ := ht 21 (by decide)
  obtain ⟨a22, z22⟩ := ht 22 (by decide)
  obtain ⟨a23, z23⟩ := ht 23 (by decide)
  clear ht
  cases g <;> norm_num [window, m, eval, y, yint, low, high] at * <;>
    constructor <;> linarith

/-- Ein reiner Ganzzahltest für die Grunddifferenz und die beiden
Grenzen des unnormierten räumlichen Anstiegs. -/
def pairCheck (g : Serie) (e : ℕ × ℕ) : Bool :=
  let gap := (window g e.2).1 - (window g e.1).2
  let q := (yint e.1 - yint e.2) * 10000000000000000000
  decide (Supported e.1 ∧ Supported e.2 ∧ 0 < gap ∧ -(kappa g + low g) * gap ≤ q ∧ q ≤ (kappa g - high g) * gap)

theorem edge_certificate (g : Serie) : edges.all (pairCheck g) = true := by
  cases g <;> decide

theorem h_bounds (g : Serie) (t : ℕ → ℝ) (ht : InBox g t) :
    179 / 100 < h t ∧ ((kappa g : ℝ) / 100000000)^2 ≤ (speed g)^2 * h t := by
  obtain ⟨_, hm⟩ := m_bounds g t ht
  have hneg : (high g : ℝ) / 100000000 < 0 := by cases g <;> norm_num [high]
  have hsq : ((high g : ℝ) / 100000000)^2 ≤ m t ^ 2 := by
    nlinarith only [hm, hneg]
  unfold h
  rw [b_eq]
  cases g <;> norm_num [high, speed, kappa] at hsq ⊢ <;> constructor <;> linarith

theorem normalizer (g : Serie) (t : ℕ → ℝ) (ht : InBox g t) :
    (kappa g : ℝ) / 100000000 ≤ speed g * Real.sqrt (h t) := by
  obtain ⟨hl,hq⟩ := h_bounds g t ht
  have hh : 0 < h t := by linarith
  have hk : 0 ≤ (kappa g : ℝ) / 100000000 := by cases g <;> norm_num [kappa]
  have hr : 0 ≤ speed g := by cases g <;> norm_num [speed]
  apply (sq_le_sq₀ hk (mul_nonneg hr (Real.sqrt_nonneg _))).mp
  rw [mul_pow, Real.sq_sqrt hh.le]
  exact hq

theorem raw_bound (g : Serie) (t : ℕ → ℝ) (ht : InBox g t)
    (i k : ℕ) (he : (i,k) ∈ edges) :
    0 < t k - t i ∧
    |y i - y k + m t * (t k - t i)| ≤ ((kappa g : ℝ) / 100000000) * (t k - t i) := by
  have hc := (List.all_eq_true.mp (edge_certificate g)) (i,k) he
  unfold pairCheck at hc
  dsimp only at hc
  obtain ⟨hi, hk, hg, ha, hb⟩ := of_decide_eq_true hc
  have li := (ht i hi).2
  have lk := (ht k hk).1
  have gapR := (Int.cast_lt (R := ℝ)).mpr hg
  have left := (Int.cast_le (R := ℝ)).mpr ha
  have right := (Int.cast_le (R := ℝ)).mpr hb
  push_cast at gapR left right
  have hd : 0 < t k - t i := by linarith only [li,lk,gapR]
  have dg : ((window g k).1 : ℝ) - ((window g i).2 : ℝ) ≤
      1000000000000 * (t k - t i) := by linarith only [li,lk]
  have aa : 0 ≤ (kappa g : ℝ) + (low g : ℝ) := by cases g <;> norm_num [kappa,low]
  have bb : 0 ≤ (kappa g : ℝ) - (high g : ℝ) := by cases g <;> norm_num [kappa,high]
  obtain ⟨mu,mv⟩ := m_bounds g t ht
  refine ⟨hd, abs_le.mpr ⟨?_,?_⟩⟩
  · unfold y
    linarith only [left, mul_le_mul_of_nonneg_left dg aa, mul_le_mul_of_nonneg_right mu hd.le]
  · unfold y
    linarith only [right, mul_le_mul_of_nonneg_left dg bb, mul_le_mul_of_nonneg_right mv hd.le]

/-- Die vorgegebene Kontrollkoordinate erfüllt alle 59 gerichteten Vergleiche,
einschliesslich des strengeren Grenzwerts der Reihe G. -/
theorem speed_bound (g : Serie) (t : ℕ → ℝ) (ht : InBox g t)
    (i k : ℕ) (he : (i,k) ∈ edges) :
    0 < t k - t i ∧ |x t i - x t k| / (t k - t i) ≤ speed g := by
  obtain ⟨hd,hu⟩ := raw_bound g t ht i k he
  have hh := (h_bounds g t ht).1
  have hp : 0 < Real.sqrt (h t) := Real.sqrt_pos_of_pos (by linarith)
  refine ⟨hd, (div_le_iff₀ hd).mpr ?_⟩
  unfold x
  rw [← sub_div, show y i + m t * (t 23 - t i) - (y k + m t * (t 23 - t k)) =
    y i - y k + m t * (t k - t i) by ring, abs_div, abs_of_pos hp]
  apply (div_le_iff₀ hp).mpr
  refine hu.trans ?_
  rw [mul_right_comm (speed g)]
  exact mul_le_mul_of_nonneg_right (normalizer g t ht) hd.le

theorem strict_cone (g : Serie) (t : ℕ → ℝ) (ht : InBox g t)
    (i k : ℕ) (he : (i,k) ∈ edges) : |x t i - x t k| < t k - t i := by
  obtain ⟨hd,hr⟩ := speed_bound g t ht i k he
  have hs : speed g < 1 := by cases g <;> norm_num [speed]
  simpa only [one_mul] using (div_lt_iff₀ hd).mp (hr.trans_lt hs)

/-- Die Kontrolle kollabiert die unvergleichbaren Ereignisse 4 und 5. -/
theorem coincidence (t : ℕ → ℝ) (heq : t 4 = t 5) :
    (4,5) ∉ edges ∧ (5,4) ∉ edges ∧ x t 4 = x t 5 := by
  refine ⟨by decide, by decide, ?_⟩
  simp only [x, heq, y, yint]

def d (t : ℕ → ℝ) (i : ℕ) := t 23 - t i

theorem eval_add (u v : ℕ → ℝ) :
    eval (fun i => u i + v i) = eval u + eval v := by
  unfold eval
  ring

theorem eval_scale (a : ℝ) (u : ℕ → ℝ) :
    eval (fun i => a * u i) = a * eval u := by
  unfold eval
  ring

theorem at_origin (t : ℕ → ℝ) : x t 23 = 0 := by
  simp [x, y, yint]

theorem mixed_zero (t : ℕ → ℝ)
    (F : eval (fun i => d t i ^ 2) = -1) :
    eval (fun i => d t i * x t i) = 0 := by
  have eq : (fun i => d t i * x t i) =
      (fun i => (Real.sqrt (h t))⁻¹ * (d t i * y i + m t * (d t i ^ 2))) := by
    funext i
    unfold x d
    ring
  rw [eq, eval_scale, eval_add, eval_scale, F]
  change _ * (m t + m t * (-1)) = 0
  ring

theorem unit_space (g : Serie) (t : ℕ → ℝ) (ht : InBox g t)
    (F : eval (fun i => d t i ^ 2) = -1) :
    eval (fun i => x t i ^ 2) = 1 := by
  have hh := (h_bounds g t ht).1
  have hp : 0 < h t := by linarith only [hh]
  have eq : (fun i => x t i ^ 2) =
      (fun i => (h t)⁻¹ * (y i ^ 2 +
           (2 * m t * (d t i * y i) + m t ^ 2 * (d t i ^ 2)))) := by
    funext i
    unfold x d
    rw [div_pow, Real.sq_sqrt hp.le]
    ring
  rw [eq, eval_scale, eval_add, eval_add, eval_scale, eval_scale, F]
  change (h t)⁻¹ * (b + (2 * m t * m t + m t ^ 2 * (-1))) = 1
  rw [show b + (2 * m t * m t + m t ^ 2 * (-1)) = h t by unfold h; ring]
  exact inv_mul_cancel₀ hp.ne'

/-- Zusammenfassung des konkreten einseitigen Zeugen mit normalisierter Zeit. -/
theorem witness (g : Serie) (t : ℕ → ℝ) (ht : InBox g t)
    (F : eval (fun i => d t i ^ 2) = -1) :
    x t 23 = 0 ∧ eval (fun i => d t i * x t i) = 0 ∧
    eval (fun i => x t i ^ 2) = 1 ∧
    ∀ i k, (i,k) ∈ edges → |x t i - x t k| < t k - t i :=
  ⟨at_origin t, mixed_zero t F, unit_space g t ht F, strict_cone g t ht⟩

end
end X6.Positiv
