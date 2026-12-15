-- SPDX-License-Identifier: Apache-2.0
import X6Rand.Variation

/-!
# Wirkung einer rein zukünftigen Fortsetzung

A sind die alten Ereignisse, V ist die erweiterte Menge. Ein zukünftiger
Zusatz lässt die alten Spalten der Kopplungsmatrix unverändert und
trägt nichts von einem neuen Ereignis in eine alte Spalte ein. Auf der
neuen Seite sind sowohl Kopplungen mit alten Zeiten als auch interne
Kopplungen zulässig. Der zweite Teil behandelt allgemeine äussere
Wirkungen bei festgehaltenen Gewichten.
-/
namespace X6Rand.Fortsetzung
open X6Rand.Variation
noncomputable section

variable {ι : Type*}
variable {A V : Finset ι} {c d : ι → ι → ℝ}

structure Future (A V : Finset ι) (c d : ι → ι → ℝ) : Prop where
  sub : A ⊆ V
  same : ∀ i ∈ A, ∀ j ∈ A, d i j = c i j
  zero : ∀ i ∈ V, i ∉ A → ∀ j ∈ A, d i j = 0

theorem old_equation (h : Future A V c d) (t : ι → ℝ) {j : ι} (hj : j ∈ A) :
    F V d t j = F A c t j := by
  unfold F
  rw [← Finset.sum_subset h.sub (f := fun i => d i j * (t j - t i)^2)
    (fun i hi hn => by simp only [h.zero i hi hn j hj,zero_mul])]
  congr 1
  exact Finset.sum_congr rfl fun i hi => by rw [h.same i hi j hj]

/-- Exakte Zerlegung ohne stationäre Voraussetzungen. -/
theorem action_split [DecidableEq ι] (h : Future A V c d) (t w : ι → ℝ) :
    I V d t w - I A c t w = -(∑ j ∈ V \ A, w j * F V d t j / 2) := by
  have old : (∑ j ∈ A, w j * F V d t j / 2) = ∑ j ∈ A, w j * F A c t j / 2 :=
    Finset.sum_congr rfl fun j hj => by rw [old_equation h t hj]
  unfold I S
  rw [← Finset.sum_sdiff h.sub (f := fun j => w j * F V d t j / 2),old]
  ring

theorem no_old_weight [DecidableEq ι] (h : Future A V c d) (t w w' : ι → ℝ)
    (hw : ∀ j ∈ V \ A, w' j = w j) :
    I V d t w' - I V d t w = I A c t w' - I A c t w := by
  have e : (∑ j ∈ V \ A, w' j * F V d t j / 2) = ∑ j ∈ V \ A, w j * F V d t j / 2 :=
    Finset.sum_congr rfl fun j hj => by rw [hw j hj]
  linarith only [action_split h t w, action_split h t w', e]

variable {t w : ℝ → ι → ℝ} {u v : ι → ℝ} {s : ℝ}

/-- Auch bei differenzierbarer stationärer Elimination der neuen
Freiheitsgrade bleibt die alte Gewichtsvariation erhalten. Die
Zusatzwirkung hat Zeitableitung −a und Gewichtsableitung b. An alten
Gewichten ist b null. Alte Zeiten werden hier festgehalten. -/
theorem reduced_weight (h : Future A V c d)
    (ht : ∀ i ∈ V, HasDerivAt (fun x => t x i) (u i) s)
    (hw : ∀ i ∈ V, HasDerivAt (fun x => w x i) (v i) s)
    {E : ℝ → ℝ} {a b : ι → ℝ}
    (he : HasDerivAt E ((∑ j ∈ V, b j * v j) - (∑ i ∈ V, a i * u i)) s)
    (fixed : ∀ i ∈ A, u i = 0)
    (indep : ∀ j ∈ A, b j = 0)
    (time : ∀ i ∈ V, i ∉ A → J V d (t s) (w s) i = a i ∨ u i = 0)
    (weight : ∀ j ∈ V, j ∉ A → F V d (t s) j / 2 = b j ∨ v j = 0) :
    HasDerivAt (fun x => I V d (t x) (w x) + E x)
      (-(∑ j ∈ A, F A c (t s) j * v j / 2)) s := by
  have jt : (∑ i ∈ V, J V d (t s) (w s) i * u i) = ∑ i ∈ V, a i * u i := by
    apply Finset.sum_congr rfl
    intro i hi
    by_cases old : i ∈ A
    · simp [fixed i old]
    · rcases time i hi old with e|e <;> simp only [e,mul_zero]
  have fw : (∑ j ∈ V, F V d (t s) j * v j / 2) - (∑ j ∈ V, b j * v j) =
      ∑ j ∈ A, F A c (t s) j * v j / 2 := by
    rw [← Finset.sum_sub_distrib]
    have z : ∀ j ∈ V, j ∉ A → F V d (t s) j * v j / 2 - b j * v j = 0 := by
      intro j hj hn
      rcases weight j hj hn with e|e
      · rw [← e]
        ring
      · simp [e]
    rw [← Finset.sum_subset h.sub z]
    exact Finset.sum_congr rfl fun j hj => by
      rw [old_equation h (t s) hj,indep j hj,zero_mul,sub_zero]
  convert (native_first_variation V d ht hw).fun_add he using 1
  linarith only [jt,fw]

/-- Ein einziger zulässiger Weg mit unabhängiger Variation des alten
Gewichts k reicht aus, um bei Stationarität Fₖ = 0 zu erzwingen. -/
theorem necessary_F (h : Future A V c d)
    (ht : ∀ i ∈ V, HasDerivAt (fun x => t x i) (u i) s)
    (hw : ∀ i ∈ V, HasDerivAt (fun x => w x i) (v i) s)
    {E : ℝ → ℝ} {a b : ι → ℝ}
    (he : HasDerivAt E ((∑ j ∈ V, b j * v j) - (∑ i ∈ V, a i * u i)) s)
    (fixed : ∀ i ∈ A, u i = 0)
    (indep : ∀ j ∈ A, b j = 0)
    (time : ∀ i ∈ V, i ∉ A → J V d (t s) (w s) i = a i ∨ u i = 0)
    (weight : ∀ j ∈ V, j ∉ A → F V d (t s) j / 2 = b j ∨ v j = 0)
    {k : ι} (hk : k ∈ A) (one : v k = 1) (others : ∀ j ∈ A, j ≠ k → v j = 0)
    (stationary : HasDerivAt (fun x => I V d (t x) (w x) + E x) 0 s) :
    F A c (t s) k = 0 := by
  have eq := (reduced_weight h ht hw he fixed indep time weight).unique stationary
  rw [Finset.sum_eq_single_of_mem k hk (fun j hj ne => by simp [others j hj ne]),one] at eq
  linarith only [eq]

/-- Die drei alten Gewichte 8, 9, 10 als freie innere Variablen
vertragen sich mit keiner einzigen verletzten alten F-Gleichung. -/
theorem three_outputs {A V : Finset ℕ} {c d : ℕ → ℕ → ℝ}
    (h : Future A V c d) (z : ℕ → ℝ) (mem : ∀ k ∈ ({8,9,10} : Finset ℕ), k ∈ A)
    (bad : ∃ k ∈ ({8,9,10} : Finset ℕ), F A c z k ≠ 0) :
    ¬ ∀ k ∈ ({8,9,10} : Finset ℕ), F V d z k = 0 := by
  rintro ok
  obtain ⟨k,hk,ne⟩ := bad
  exact ne ((old_equation h z (mem k hk)).symm.trans (ok k hk))

open Filter Topology
variable [DecidableEq ι] {B U : Finset ι} {z r : ι → ℝ} {E : (ι → ℝ) → ℝ}

/-- E sieht an den alten Ereignissen nur B. U enthält die neuen Ereignisse. -/
def Coupled (B U : Finset ι) (E : (ι → ℝ) → ℝ) : Prop :=
  ∀ x y, (∀ i ∈ B ∪ U, x i = y i) → E x = E y

/-- Es genügt die gemeinsame Zeitverschiebung für kleine Parameter. -/
def Invariant (E : (ι → ℝ) → ℝ) (z : ι → ℝ) : Prop :=
  ∀ᶠ a in 𝓝 (0 : ℝ), E (fun i => z i + a) = E z

theorem outer_shift (he : Coupled B U E) (inv : Invariant E z) :
    HasDerivAt (fun a => E (shift (fun i => i ∈ B ∪ U) z a)) 0 0 := by
  apply (hasDerivAt_const (0:ℝ) (E z)).congr_of_eventuallyEq
  apply Filter.Eventually.mono inv
  intro a ha
  refine (he _ (fun i => z i + a) ?_).trans ha
  intro i hi
  simp [shift,mark,hi]

/-- Inkompatibilität schon bei gemeinsamer Verschiebung von B und U.
An allen alten Ereignissen ausserhalb von B bleibt die Zeit fest. -/
theorem joint_derivative (he : Coupled B U E) (inv : Invariant E z)
    (sub : B ⊆ A) (dis : Disjoint A U) (c : ι → ι → ℝ) (p : ι → ℝ) :
    HasDerivAt (fun a =>
      I A c (shift (fun i => i ∈ B ∪ U) z a) p +
      E (shift (fun i => i ∈ B ∪ U) z a)) (∑ i ∈ B, J A c z p i) 0 := by
  have q := (cut_variation A c (fun i => i ∈ B ∪ U) z p).fun_add (outer_shift he inv)
  rw [add_zero,← cut_balance, Finset.filter_mem_eq_inter,
    Finset.inter_union_distrib_left,Finset.inter_eq_right.mpr sub,
    Finset.disjoint_iff_inter_eq_empty.mp dis,Finset.union_empty] at q
  exact q

/-- Allgemeine äussere Reaktionen brauchen in der Summe eine Gegenreaktion. -/
theorem outer_balance (he : Coupled B U E) (inv : Invariant E z)
    (sub : B ∪ U ⊆ V) (dis : Disjoint B U)
    (gradient : ∀ v : ι → ℝ,
      HasDerivAt (fun a => E (fun i => z i + a * v i)) (∑ i ∈ V, r i * v i) 0) :
    (∑ i ∈ B, r i) + (∑ i ∈ U, r i) = 0 := by
  have eq := (gradient (mark (fun i => i ∈ B ∪ U))).unique (outer_shift he inv)
  have restrict : (∑ i ∈ V, r i * mark (fun k => k ∈ B ∪ U) i) =
      ∑ i ∈ B ∪ U, r i := by
    rw [← Finset.sum_subset sub (f := fun i => r i * mark (fun k => k ∈ B ∪ U) i)
      (fun i _ hi => by simp [mark,hi])]
    exact Finset.sum_congr rfl fun i hi => by simp [mark,hi]
  rwa [restrict, Finset.sum_union dis] at eq

theorem no_closed_balance (he : Coupled B U E) (inv : Invariant E z)
    (sub : B ∪ U ⊆ V) (dis : Disjoint B U)
    (gradient : ∀ v : ι → ℝ,
      HasDerivAt (fun a => E (fun i => z i + a * v i)) (∑ i ∈ V, r i * v i) 0)
    (free : ∀ i ∈ U, r i = 0)
    {j : ι → ℝ} (net : (∑ i ∈ B, j i) ≠ 0) :
    ¬ ∀ i ∈ B, j i + r i = 0 := by
  intro cancel
  have eq := outer_balance he inv sub dis gradient
  rw [Finset.sum_eq_zero free, add_zero] at eq
  have h := Finset.sum_eq_zero cancel
  rw [Finset.sum_add_distrib,eq,add_zero] at h
  exact net h

end
end X6Rand.Fortsetzung
