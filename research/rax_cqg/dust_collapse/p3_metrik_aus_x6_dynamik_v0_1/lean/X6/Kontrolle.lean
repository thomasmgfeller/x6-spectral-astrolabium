-- SPDX-License-Identifier: Apache-2.0
import X6.Beispiel
import X6.Schluss

/-! Positiv- und Negativkontrolle am selben lokalen Zustand in H und G. -/
namespace X6.Kontrolle
open Ansatz Ordnung Schluss Positiv
set_option maxHeartbeats 5000000
set_option maxRecDepth 8192

def ix (k : ℕ) := if k = 24 then 23 else k
def lift (t : Ansatz.Field) (k : ℕ) := t (ix k)

theorem index {n j : ℕ} (hj : (n,j) ∈ late) : ix j = 23 := by
  rcases (Spaet.inputs hj).2.1 with rfl | rfl <;> rfl

theorem compare {n j k i : ℕ} (hj : (n,j) ∈ late) (hk : k ∈ j :: past n j)
    (hi : i ∈ past n k) : (ix i,ix k) ∈ edges := by
  have h : late.all (fun p => (p.2 :: past p.1 p.2).all fun b =>
      (past p.1 b).all fun a => decide ((ix a, ix b) ∈ edges)) = true := by decide +kernel
  exact of_decide_eq_true (List.all_eq_true.mp
    (List.all_eq_true.mp (List.all_eq_true.mp h (n,j) hj) k hk) i hi)

theorem agreement {n j : ℕ} (hj : (n,j) ∈ late) (g : Serie) (t : Ansatz.Field)
    (ht : InBox g t) : box g (lift t) n j := by
  have h : late.all (fun p => (p.2 :: past p.1 p.2).all fun i =>
      decide (Supported (ix i) ∧ window g (ix i) =
        (((Basis.bounds g i).1 : ℤ), ((Basis.bounds g i).2 : ℤ)))) = true := by
    cases g <;> decide +kernel
  intro i hi
  obtain ⟨mem,e⟩ := of_decide_eq_true
    (List.all_eq_true.mp (List.all_eq_true.mp h (n,j) hj) i hi)
  have a := ht _ mem
  rw [e] at a
  simpa only [lift,Int.cast_natCast] using a

theorem exchange {n j : ℕ} (hj : (n,j) ∈ late) (u v : Ansatz.Field) :
    B n j (lift u) (lift v) = eval (fun i => u i * v i) := by
  rw [Spaet.row hj]
  change Traegheit.C u v / 19 = _
  unfold Traegheit.C eval
  ring

theorem local_control {n j : ℕ} (hj : (n,j) ∈ late) (g : Serie) :
    ∃ t z : Ansatz.Field, box g t n j ∧ Increasing n j t ∧ OnShell n j t ∧
      Axis n j t z ∧
      (∀ k, k ∈ j :: past n j → ∀ i, i ∈ past n k → |z i - z k| < t k - t i) ∧
      ¬ ∃ u v w : Ansatz.Field, Frame n j t u v w := by
  obtain ⟨t,ht,eq,origin,mix,unit,strict⟩ := Beispiel.realized g
  have hbox := agreement hj g t ht
  have ord : Increasing n j (lift t) := by
    intro k hk i hi
    exact sub_pos.mp (lt_of_le_of_lt (abs_nonneg _) (strict _ _ (compare hj hk hi)))
  have hd : diff (lift t) j = lift (d t) := by
    funext i
    simp only [diff, lift, index hj, d]
  have on : OnShell n j (lift t) := by
    apply (Variation.clock_iff _ _ _).mpr
    change B n j (diff (lift t) j) (diff (lift t) j) = -1
    rw [hd,exchange hj]
    simpa only [sq] using eq
  refine ⟨lift t,lift (x t),hbox,ord,on,⟨?_,?_,?_⟩,?_,?_⟩
  · rw [lift,index hj]
    exact origin
  · rw [hd,exchange hj]
    exact mix
  · rw [exchange hj]
    simpa only [sq] using unit
  · intro k hk i hi
    exact strict _ _ (compare hj hk hi)
  · exact no_three (List.mem_append.mpr (Or.inr hj)) hbox ord on

end X6.Kontrolle
