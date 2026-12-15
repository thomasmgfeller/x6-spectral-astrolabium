-- SPDX-License-Identifier: Apache-2.0
import X6Rand.Fortsetzung

/-! Die Ausgangszeilen enthalten keine der sechs Sonderkopplungen.
Die Masken und die nach aussen erweiterten Zeitintervalle für beide
Reihen und beide Zweige bei 18 sind aus dem Vorarchiv abgeleitet.
Die Herleitung aus der Vorstudie wird im Python-Volltest geprüft. -/
namespace X6Rand.Ausgang
open X6Rand.Variation X6Rand.Fortsetzung
noncomputable section
set_option maxRecDepth 8000
set_option maxHeartbeats 4000000
def masks25 : List ℕ := [0, 1, 3, 7, 15, 15, 15, 6289535, 6289663, 6289919, 6290431, 63, 2175, 127, 14463, 7, 32775, 1, 1277959, 98311, 1, 5996551, 1179651, 8093823, 16482431]
def masks26 : List ℕ := [0, 1, 3, 7, 15, 15, 15, 6289535, 6289663, 6289919, 6290431, 63, 2175, 127, 14463, 7, 32775, 1, 1277959, 98311, 1, 5996551, 1179651, 8093823, 8093823, 33259647]

def before (n i j : ℕ) : Bool :=
  (((if n = 25 then masks25 else masks26)[j]?).getD 0).testBit i

def weight (n i j : ℕ) : ℤ :=
  if before n i j then
    let k := ((List.range n).filter fun v => before n i v && before n v j).length
    ([1,-9,16,-8] : List ℤ)[k]?.getD 0
  else 0

def OnColumns (n : ℕ) (c : ℕ → ℕ → ℝ) : Prop :=
  ∀ j ∈ [8,9,10], ∀ i < n, c i j = (weight n i j : ℝ)

structure Window (t : ℕ → ℝ) : Prop where
  l7 : 6.99 ≤ t 7
  l8 : t 7 ≤ t 8
  l9 : t 8 ≤ t 9
  l10 : t 9 ≤ t 10
  h11 : 4722/1000 ≤ t 11 ∧ t 11 ≤ 4749/1000
  h12 : 4916/1000 ≤ t 12 ∧ t 12 ≤ 4938/1000
  h13 : 4807/1000 ≤ t 13 ∧ t 13 ≤ 4819/1000
  h14 : 6268/1000 ≤ t 14 ∧ t 14 ≤ 6422/1000
  h16 : 3999/1000 ≤ t 16 ∧ t 16 ≤ 4001/1000
  h17 : 4846/1000 ≤ t 17 ∧ t 17 ≤ 4876/1000
  h18 : 5020/1000 ≤ t 18 ∧ t 18 ≤ 5730/1000
  h19 : 4999/1000 ≤ t 19 ∧ t 19 ≤ 5001/1000
  h20 : 4846/1000 ≤ t 20 ∧ t 20 ≤ 4876/1000
  h22 : 5109/1000 ≤ t 22 ∧ t 22 ≤ 5135/1000

theorem expand {n j : ℕ} {c : ℕ → ℕ → ℝ} (h : OnColumns n c) (hj : j ∈ [8,9,10])
    (t : ℕ → ℝ) :
    F (Finset.range n) c t j = 19 +
      (((List.range n).map (fun i => (i,weight n i j))).map
        (fun z => (z.2 : ℝ) * (t j - t z.1)^2)).sum := by
  unfold F
  congr 1
  rw [List.map_map, ← List.sum_toFinset _ List.nodup_range, List.toFinset_range]
  apply Finset.sum_congr rfl
  intro i hi
  simp only [Function.comp_apply, h j hj i (Finset.mem_range.mp hi)]

theorem high {a b z : ℝ} (h : a ≤ b) (e : b ≤ z) : (z-b)^2 ≤ (z-a)^2 :=
  pow_le_pow_left₀ (sub_nonneg.mpr e) (sub_le_sub_left h z) 2

variable {n : ℕ} {c : ℕ → ℕ → ℝ} {t : ℕ → ℝ}

theorem row8 (hn : n = 25 ∨ n = 26) (hc : OnColumns n c) (t : ℕ → ℝ) :
    F (Finset.range n) c t 8 = 19 + (1) * (t 8 - t 7)^2 + (-8) * (t 8 - t 11)^2 + (16) * (t 8 - t 12)^2 + (16) * (t 8 - t 13)^2 + (-9) * (t 8 - t 14)^2 + (-8) * (t 8 - t 16)^2 + (-8) * (t 8 - t 17)^2 + (-9) * (t 8 - t 18)^2 + (-9) * (t 8 - t 19)^2 + (-8) * (t 8 - t 20)^2 + (-9) * (t 8 - t 22)^2 := by
  rw [expand hc (by decide)]
  let pairs : List (ℕ × ℤ) := [(0,0), (1,0), (2,0), (3,0), (4,0), (5,0), (6,0), (7,1), (8,0), (9,0), (10,0), (11,-8), (12,16), (13,16), (14,-9), (15,0), (16,-8), (17,-8), (18,-9), (19,-9), (20,-8), (21,0), (22,-9), (23,0), (24,0)]
  have data : (List.range n).map (fun i => (i,weight n i 8)) =
      (if n = 25 then pairs else pairs ++ [(25,0)]) := by
    rcases hn with rfl | rfl <;> decide +kernel
  rw [data]
  split <;> norm_num [pairs, List.sum_cons] <;> ring

theorem bound8 (hn : n = 25 ∨ n = 26) (hc : OnColumns n c) (p : Window t) :
    F (Finset.range n) c t 8 < -102 := by
  rw [row8 hn hc]
  have l := p.l7
  have h := p.l8
  have k := p.l9
  have m := p.l10
  have a : 0 ≤ t 8-6.99 := by linarith only [l,h,k,m]
  have e7 := high (a := 6.99) (b := t 7) (z := t 8) (by linarith only [l,h,k,m]) (by linarith only [l,h,k,m])
  have e11 := high (z := t 8) p.h11.2 (by linarith only [a])
  have e12 := high (z := t 8) p.h12.1 (by linarith only [a,p.h12.2])
  have e13 := high (z := t 8) p.h13.1 (by linarith only [a,p.h13.2])
  have e14 := high (z := t 8) p.h14.2 (by linarith only [a])
  have e16 := high (z := t 8) p.h16.2 (by linarith only [a])
  have e17 := high (z := t 8) p.h17.2 (by linarith only [a])
  have e18 := high (z := t 8) p.h18.2 (by linarith only [a])
  have e19 := high (z := t 8) p.h19.2 (by linarith only [a])
  have e20 := high (z := t 8) p.h20.2 (by linarith only [a])
  have e22 := high (z := t 8) p.h22.2 (by linarith only [a])
  linarith only [a, sq_nonneg (t 8 - 6.99), e7, e11, e12, e13, e14, e16, e17, e18, e19, e20, e22]

theorem row9 (hn : n = 25 ∨ n = 26) (hc : OnColumns n c) (t : ℕ → ℝ) :
    F (Finset.range n) c t 9 = 19 + (-9) * (t 9 - t 7)^2 + (1) * (t 9 - t 8)^2 + (-8) * (t 9 - t 12)^2 + (-8) * (t 9 - t 13)^2 + (16) * (t 9 - t 14)^2 + (16) * (t 9 - t 18)^2 + (16) * (t 9 - t 19)^2 + (16) * (t 9 - t 22)^2 := by
  rw [expand hc (by decide)]
  let pairs : List (ℕ × ℤ) := [(0,0), (1,0), (2,0), (3,0), (4,0), (5,0), (6,0), (7,-9), (8,1), (9,0), (10,0), (11,0), (12,-8), (13,-8), (14,16), (15,0), (16,0), (17,0), (18,16), (19,16), (20,0), (21,0), (22,16), (23,0), (24,0)]
  have data : (List.range n).map (fun i => (i,weight n i 9)) =
      (if n = 25 then pairs else pairs ++ [(25,0)]) := by
    rcases hn with rfl | rfl <;> decide +kernel
  rw [data]
  split <;> norm_num [pairs, List.sum_cons] <;> ring

theorem bound9 (hn : n = 25 ∨ n = 26) (hc : OnColumns n c) (p : Window t) :
    95 < F (Finset.range n) c t 9 := by
  rw [row9 hn hc]
  have l := p.l7
  have h := p.l8
  have k := p.l9
  have m := p.l10
  have a : 0 ≤ t 9-6.99 := by linarith only [l,h,k,m]
  have e7 := high (a := 6.99) (b := t 7) (z := t 9) (by linarith only [l,h,k,m]) (by linarith only [l,h,k,m])
  have e8 := sq_nonneg (t 9 - t 8)
  have e12 := high (z := t 9) p.h12.1 (by linarith only [a,p.h12.2])
  have e13 := high (z := t 9) p.h13.1 (by linarith only [a,p.h13.2])
  have e14 := high (z := t 9) p.h14.2 (by linarith only [a])
  have e18 := high (z := t 9) p.h18.2 (by linarith only [a])
  have e19 := high (z := t 9) p.h19.2 (by linarith only [a])
  have e22 := high (z := t 9) p.h22.2 (by linarith only [a])
  linarith only [a, sq_nonneg (t 9 - 6.99), e7, e8, e12, e13, e14, e18, e19, e22]

theorem row10 (hn : n = 25 ∨ n = 26) (hc : OnColumns n c) (t : ℕ → ℝ) :
    F (Finset.range n) c t 10 = 19 + (16) * (t 10 - t 7)^2 + (-9) * (t 10 - t 8)^2 + (1) * (t 10 - t 9)^2 + (-8) * (t 10 - t 14)^2 + (-8) * (t 10 - t 18)^2 + (-8) * (t 10 - t 19)^2 + (-8) * (t 10 - t 22)^2 := by
  rw [expand hc (by decide)]
  let pairs : List (ℕ × ℤ) := [(0,0), (1,0), (2,0), (3,0), (4,0), (5,0), (6,0), (7,16), (8,-9), (9,1), (10,0), (11,0), (12,0), (13,0), (14,-8), (15,0), (16,0), (17,0), (18,-8), (19,-8), (20,0), (21,0), (22,-8), (23,0), (24,0)]
  have data : (List.range n).map (fun i => (i,weight n i 10)) =
      (if n = 25 then pairs else pairs ++ [(25,0)]) := by
    rcases hn with rfl | rfl <;> decide +kernel
  rw [data]
  split <;> norm_num [pairs, List.sum_cons] <;> ring

theorem bound10 (hn : n = 25 ∨ n = 26) (hc : OnColumns n c) (p : Window t) :
    F (Finset.range n) c t 10 < -55 := by
  rw [row10 hn hc]
  have l := p.l7
  have h := p.l8
  have k := p.l9
  have m := p.l10
  have a : 0 ≤ t 10-6.99 := by linarith only [l,h,k,m]
  have e7 := high (a := 6.99) (b := t 7) (z := t 10) (by linarith only [l,h,k,m]) (by linarith only [l,h,k,m])
  have e8 := sq_nonneg (t 10 - t 8)
  have e9 := high (a := 6.99) (b := t 9) (z := t 10) (by linarith only [l,h,k,m]) (by linarith only [l,h,k,m])
  have e14 := high (z := t 10) p.h14.2 (by linarith only [a])
  have e18 := high (z := t 10) p.h18.2 (by linarith only [a])
  have e19 := high (z := t 10) p.h19.2 (by linarith only [a])
  have e22 := high (z := t 10) p.h22.2 (by linarith only [a])
  linarith only [a, sq_nonneg (t 10 - 6.99), e7, e8, e9, e14, e18, e19, e22]

/-- Starke Form. Auch die Variation mit konstanter Summe w₈+w₉ bleibt wirksam. -/
theorem transfer (hn : n = 25 ∨ n = 26) (hc : OnColumns n c) (p : Window t)
    {V : Finset ℕ} {d : ℕ → ℕ → ℝ} (hf : Future (Finset.range n) V c d) :
    F V d t 8 < -102 ∧ 95 < F V d t 9 ∧ F V d t 10 < -55 ∧
    197/2 < -F V d t 8 / 2 + F V d t 9 / 2 := by
  have h8 : 8 ∈ Finset.range n := by rcases hn with rfl | rfl <;> decide
  have h9 : 9 ∈ Finset.range n := by rcases hn with rfl | rfl <;> decide
  have h10 : 10 ∈ Finset.range n := by rcases hn with rfl | rfl <;> decide
  rw [old_equation hf t h8,old_equation hf t h9,old_equation hf t h10]
  exact ⟨bound8 hn hc p,bound9 hn hc p,bound10 hn hc p,
    by linarith only [bound8 hn hc p,bound9 hn hc p]⟩
/-- Eine einzige Zusatzvariable mit gleichgerichteten Empfindlichkeiten
kann die zwei erforderlichen Reaktionen nicht gleichzeitig kompensieren. -/
theorem one_readout {p q r s k : ℝ} (hp : 0 < p) (hq : q < 0) (h : 0 ≤ r*s) :
    ¬ (p + k*r = 0 ∧ q + k*s = 0) := by
  rintro ⟨a,b⟩
  have h1 : k*r = -p := by linarith only [a]
  have h2 : k*s = -q := by linarith only [b]
  have ok : 0 ≤ (k*r)*(k*s) := by
    rw [show k*r*(k*s) = k^2*(r*s) by ring]
    exact mul_nonneg (sq_nonneg k) h
  rw [h1,h2,neg_mul_neg] at ok
  exact (not_lt_of_ge ok) (mul_neg_of_pos_of_neg hp hq)
end
end X6Rand.Ausgang
