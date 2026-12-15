-- SPDX-License-Identifier: Apache-2.0
import X6Mess.Volumen
import X6Mess.Puls
import X6Mess.Laenge

/-!
Übergang von den Zeitreaktionen der ursprünglichen Wirkung zum Messausdruck.
Die Menge der Zielspalten ist so gewählt, dass alle übrigen Summanden
verschwinden. Der Messausdruck braucht die unbekannten Gewichte nicht.
-/
namespace X6Mess.Modell
open X6Rand.Variation Matrix
noncomputable section

variable {ι : Type*} [Fintype ι] [DecidableEq ι]
variable (V : Finset ℕ) (c : ℕ → ℕ → ℝ) (t w : ℕ → ℝ)

def coeff (i j : ℕ) : ℝ :=
  c i j * (t j - t i) - if i = j then ∑ l ∈ V, c l i * (t i - t l) else 0

theorem row {i : ℕ} (hi : i ∈ V) :
    J V c t w i = ∑ j ∈ V, coeff V c t i j * w j := by
  unfold J coeff flow
  simp only [sub_mul, ite_mul, zero_mul, Finset.sum_sub_distrib]
  rw [Finset.sum_ite_eq_of_mem V i _ hi, Finset.sum_mul]
  congr 1
  · apply Finset.sum_congr rfl
    intro j _
    ring
  · apply Finset.sum_congr rfl
    intro j _
    ring

variable (rows cols : ι → ℕ)
def block : Matrix ι ι ℝ := Matrix.of (fun i j => coeff V c t (rows i) (cols j))

structure Closed : Prop where
  row_mem : ∀ i, rows i ∈ V
  col_mem : ∀ i, cols i ∈ V
  inj : Function.Injective cols
  support : ∀ i j, j ∈ V → j ∉ Finset.univ.image cols → coeff V c t (rows i) j * w j = 0

omit [DecidableEq ι] in
theorem block_times_weights (hc : Closed V c t w rows cols) :
    block V c t rows cols *ᵥ (w ∘ cols) = (J V c t w ∘ rows) := by
  funext i
  change (∑ j : ι, coeff V c t (rows i) (cols j) * w (cols j)) = J V c t w (rows i)
  rw [row V c t w (hc.row_mem i)]
  have hsub : Finset.univ.image cols ⊆ V := by
    intro y hy
    obtain ⟨j,_,rfl⟩ := Finset.mem_image.mp hy
    exact hc.col_mem j
  rw [← Finset.sum_subset hsub (hc.support i), Finset.sum_image hc.inj.injOn]

theorem affine_coeff (a d : ℝ) (i j : ℕ) :
    coeff V c (fun u => a*t u + d) i j = a * coeff V c t i j := by
  have h (k l : ℕ) : c k l * (a*t l + d - (a*t k + d)) =
      a*(c k l * (t l - t k)) := by ring
  simp only [coeff,h,← Finset.mul_sum]
  split <;> ring

omit [Fintype ι] [DecidableEq ι] in
theorem affine_block (a d : ℝ) :
    block V c (fun u => a*t u+d) rows cols = a • block V c t rows cols := by
  ext i j
  exact affine_coeff V c t a d (rows i) (cols j)

def source (z : ℕ → ℝ) (i : ℕ) : ℝ :=
  if i=7 then z 7-z 0-7*(z 1-z 0)
  else if i=17 then (z 17-z 20)/2
  else if i=20 then (z 20-z 17)/2
  else 0

theorem paired {a b k τ r p q : ℝ} (h : p+q=0)
    (ha : p=k*(a-τ-r)) (hb : q=k*(b-τ-r)) :
    p=k*((a-b)/2) ∧ q=k*((b-a)/2) := by
  constructor <;> linarith only [ha,hb,h]

omit [Fintype ι] [DecidableEq ι] in
theorem affine_source (a d : ℝ) :
    source (fun i => a*t i+d) ∘ rows = a • (source t ∘ rows) := by
  funext i
  simp only [Function.comp_apply, Pi.smul_apply, smul_eq_mul, source]
  split_ifs <;> ring

def timeReading (i j : ι) : ℝ :=
  Volumen.contrast (block V c t rows cols) (source t ∘ rows) i j

theorem affine_reading {a : ℝ} (ha : a ≠ 0) (d : ℝ) (i j : ι) :
    timeReading V c (fun u => a*t u+d) rows cols i j =
    timeReading V c t rows cols i j := by
  unfold timeReading
  rw [affine_block, affine_source, Volumen.scaling ha]

theorem reconstruction {i j : ι} {K : ℝ}
    (hc : Closed V c t w rows cols)
    (hs : ∀ l, J V c t w (rows l) = K * source t (rows l))
    (ha : (block V c t rows cols).det ≠ 0) (hk : K ≠ 0)
    (hi : cols i = 8) (hj : cols j = 9) (hp : w 8+w 9 ≠ 0) :
    timeReading V c t rows cols i j = (w 8-w 9)/(w 8+w 9) := by
  have h : block V c t rows cols *ᵥ (w ∘ cols) = K • (source t ∘ rows) := by
    rw [block_times_weights V c t w rows cols hc]
    exact funext hs
  have z : (w ∘ cols) i + (w ∘ cols) j ≠ 0 := by simpa [hi,hj] using hp
  simpa only [timeReading,Function.comp_apply,hi,hj] using (Volumen.readout ha hk h z).2

/-- Ein Leser nur aus Zeitabständen, ein Leser aus acht Wirkungswerten
und das Längenverhältnis des Teilwegs stimmen unter denselben Voraussetzungen überein. -/
theorem agreement {i j : ι} {n : ℕ} {s K h : ℝ}
    (hn : 9 < n) (hc : Closed (Finset.range n) c t w rows cols)
    (hs : ∀ l, J (Finset.range n) c t w (rows l) = K * source t (rows l))
    (ha : (block (Finset.range n) c t rows cols).det ≠ 0) (hk : K ≠ 0)
    (hi : cols i = 8) (hj : cols j = 9) (hp : 0<w 8) (hq : 0<w 9)
    (h78 : c 7 8=1) (h87 : c 8 7=0) (h89 : c 8 9=1) (h98 : c 9 8=0)
    {E : (ℕ → ℝ) → ℝ} (e8 : Puls.Blind E 8) (e9 : Puls.Blind E 9)
    (sc : s ≠ 0) (amp : h ≠ 0) :
    let r := timeReading (Finset.range n) c t rows cols i j
    let d := Laenge.D (w 8) (w 9)
    r = Puls.readout (fun z => s * I (Finset.range n) c z w + E z) t h ∧
    r = (d 1 2 - d 0 1)/(d 1 2 + d 0 1) := by
  have pos := (add_pos hp hq).ne'
  dsimp only
  rw [reconstruction _ c t w rows cols hc hs ha hk hi hj pos,
    Puls.calibrated hn h78 h87 h89 h98 e8 e9 sc amp pos, Laenge.contrast hp hq]
  exact ⟨rfl,rfl⟩

end
end X6Mess.Modell
