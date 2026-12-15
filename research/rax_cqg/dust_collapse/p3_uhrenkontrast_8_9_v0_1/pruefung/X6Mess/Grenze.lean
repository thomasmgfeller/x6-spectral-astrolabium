-- SPDX-License-Identifier: Apache-2.0
import X6Mess.Volumen
import Mathlib.Analysis.Calculus.Deriv.Add
import Mathlib.Analysis.Calculus.Deriv.Comp
import Mathlib.Analysis.Calculus.Deriv.Mul

/-!
Eine Messung und ein zur Kompensation ausreichendes Randgesetz sind verschiedene Aussagen.
Ein Zusatz allein in der normierten Differenz ist blind für die gemeinsame Skalierung.
Selbst auf der Tauschgeraden kann die gleiche Funktion nicht zwei verschiedene Steigungen
am gleichen Paar aufheben. Die Anwendung auf die Zahlenintervalle erfolgt im Prüfer.
-/
namespace X6Mess.Grenze
open Volumen Filter Topology
noncomputable section

theorem same_order {α : Type*} (f : α → ℝ) (a : α) (x y δ : ℝ)
    (h : x+y ≠ 0) (pos : 0 < δ)
    (h₀ : f a = ratio x y) (h₁ : f a = ratio (x+δ) (y-δ)) : False := by
  have e := h₀.symm.trans h₁
  unfold ratio at e
  rw [show x+δ+(y-δ)=x+y by ring, div_left_inj' h] at e
  linarith

theorem shared_scale (x y : ℝ) (f : ℝ → ℝ) :
    HasDerivAt (fun s : ℝ => f (ratio ((1+s)*x) ((1+s)*y))) 0 0 := by
  apply (hasDerivAt_const (0:ℝ) (f (ratio x y))).congr_of_eventuallyEq
  have z : ∀ᶠ s : ℝ in nhds 0, 1+s ≠ 0 :=
    (continuous_const.add continuous_id).continuousAt.eventually_ne (by norm_num)
  exact z.mono fun s hs => congrArg f (ratio_scale _ _ hs)

theorem radial_obstruction {x y u v : ℝ} {I : ℝ → ℝ}
    (hi : HasDerivAt I (x*u+y*v) 0) (neg : x*u+y*v < 0) (f : ℝ → ℝ) :
    deriv (fun s : ℝ => I s + f (ratio ((1+s)*x) ((1+s)*y))) 0 < 0 := by
  rw [(hi.fun_add (shared_scale x y f)).deriv, add_zero]
  exact neg

theorem different_work {a b : ℝ} (hab : a < b) {I J : ℝ → ℝ}
    (hi : HasDerivAt I a 0) (hj : HasDerivAt J b 0) (extra : ℝ → ℝ) :
    ¬(HasDerivAt (fun s => I s + extra s) 0 0 ∧
      HasDerivAt (fun s => J s + extra s) 0 0) := by
  rintro ⟨u,v⟩
  have h₁ : HasDerivAt extra (0-a) 0 := by simpa using u.fun_sub hi
  have h₂ : HasDerivAt extra (0-b) 0 := by simpa using v.fun_sub hj
  linarith only [h₁.unique h₂,hab]

theorem equal_pair {a b : ℝ} (ha : a < 485) (hb : 525 < b)
    {I J : ℝ → ℝ} (hi : HasDerivAt I a 0) (hj : HasDerivAt J b 0)
    (F : ℝ → ℝ → ℝ) (x y : ℝ) :
    ¬(HasDerivAt (fun s => I s + F (x+s) (y-s)) 0 0 ∧
      HasDerivAt (fun s => J s + F (x+s) (y-s)) 0 0) :=
  different_work (by linarith only [ha,hb]) hi hj (fun s => F (x+s) (y-s))

end
end X6Mess.Grenze
