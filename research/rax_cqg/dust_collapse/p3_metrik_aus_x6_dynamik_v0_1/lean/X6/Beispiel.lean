/-
Abschlussprüfung gegen leere Voraussetzungen in Kapitel 4.2.
Lokale Existenz für die letzte F-Zeile, ohne die übrigen F- und J-Zeilen.
-/
import X6.Positiv

namespace X6.Beispiel
open X6.Positiv

noncomputable section
set_option maxHeartbeats 3000000

def lo (g : Serie) (i : ℕ) : ℝ := ((window g i).1 : ℝ) / 1000000000000
def hi (g : Serie) (i : ℕ) : ℝ := ((window g i).2 : ℝ) / 1000000000000

def trial (g : Serie) (z : ℝ) (i : ℕ) : ℝ :=
  if i = 23 then z else (lo g i + hi g i) / 2

def moment (g : Serie) (z : ℝ) : ℝ :=
  eval (fun i => d (trial g z) i ^ 2)

theorem windows_ordered (g : Serie) (i : ℕ) (hs : Supported i) :
    lo g i ≤ hi g i := by
  have ha : (List.range 24).all (fun j => decide ((window g j).1 ≤ (window g j).2)) =
      true := by cases g <;> decide
  have hi' : i < 24 := by unfold Supported at hs; omega
  have hp := of_decide_eq_true (List.all_eq_true.mp ha i (List.mem_range.mpr hi'))
  exact div_le_div_of_nonneg_right (Int.cast_le.mpr hp) (by norm_num)

theorem trial_in_box (g : Serie) (z : ℝ) (hz : z ∈ Set.Icc (lo g 23) (hi g 23)) :
    InBox g (trial g z) := by
  intro i hsi
  have hp := windows_ordered g i hsi
  have hq : lo g i ≤ trial g z i ∧ trial g z i ≤ hi g i := by
    by_cases he : i = 23
    · subst i
      simpa only [trial, if_true, Set.mem_Icc] using hz
    · rw [trial, if_neg he]
      constructor <;> linarith
  unfold lo hi at hq
  constructor <;> linarith only [hq.1,hq.2]

theorem moment_continuous (g : Serie) : Continuous (moment g) := by
  unfold moment eval d trial
  simp only [if_true]
  norm_num
  fun_prop

theorem brackets (g : Serie) :
    (-1 : ℝ) ∈ Set.Icc (moment g (lo g 23)) (moment g (hi g 23)) := by
  cases g <;> norm_num [Set.mem_Icc, moment, eval, d, trial, lo, hi, window]

theorem local_solution (g : Serie) :
    ∃ t : ℕ → ℝ, InBox g t ∧ eval (fun i => d t i ^ 2) = -1 := by
  obtain ⟨z,hz,he⟩ := intermediate_value_Icc (windows_ordered g 23 (by decide))
    (moment_continuous g).continuousOn (brackets g)
  exact ⟨trial g z, trial_in_box g z hz, he⟩

/-- In jeder Reihe gibt es eine belegte lokale Uhr- und Raumlösung. -/
theorem realized (g : Serie) :
    ∃ t : ℕ → ℝ, InBox g t ∧ eval (fun i => d t i ^ 2) = -1 ∧
      x t 23 = 0 ∧ eval (fun i => d t i * x t i) = 0 ∧
      eval (fun i => x t i ^ 2) = 1 ∧
      ∀ i k, (i,k) ∈ edges → |x t i - x t k| < t k - t i := by
  obtain ⟨t,ht,hf⟩ := local_solution g
  exact ⟨t,ht,hf,witness g t ht hf⟩

end
end X6.Beispiel
