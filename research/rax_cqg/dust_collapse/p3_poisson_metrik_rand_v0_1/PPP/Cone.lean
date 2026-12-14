import PPP.Operator
/-! Unit cone. The two deterministic change-of-variables identities are
    hypotheses on continuous test functions, independent of intensity and kernel. -/
noncomputable section
open Real Set Filter MeasureTheory Topology X6
namespace PPP.Cone
variable {X : Type*} [MeasurableSpace X]
def W₀ := π / 3
def v₀ (u q : ℝ) := π / 24 * (q^4 * (1 - (1-u)^2)^2)
def angular (h : ℝ → ℝ → ℝ) (n m j : ℕ) :=
  ∫ u in Ioo (0:ℝ) 1, ∫ q in Ioo (0:ℝ) 1,
    (1-u)^m * q^n * h (F u * v₀ u q) (v₀ u q) * (1-q^j)
abbrev Moments := ℕ → ℕ → ℕ → ℝ
def time (d : Moments) := d 2 0 3 / 3
def normal (d : Moments) := d 4 2 1
def tangent (d : Moments) := d 2 0 3 / 6 - d 4 0 1 / 2
def angleDelta (f : Moments → ℝ) (L : ℝ) :=
  D * L^((3:ℝ)/2) * f (fun n m j => moment n m j L)

structure Data (ν : Measure X) (J : ℝ → ℝ) (f : Moments → ℝ) where
  whole : Set (X × X)
  side : Set (X × X)
  g : X → ℝ
  hm : MeasurableSet whole
  hs : MeasurableSet side
  hg : Measurable g
  bound : ∀ x, ‖g x‖ ≤ 1
  radial : ∀ φ : ℝ → ℝ, Continuous φ →
    W₀ * (∫ x, φ (vol ν whole W₀ x) * g x ∂ν) =
    2*π * ∫ v in (0:ℝ)..1, J v * φ (π / 24 * v^2)
  pair : ∀ h : ℝ → ℝ → ℝ, Continuous (Function.uncurry h) →
    W₀ * (∫ x, h (vol ν side W₀ x) (vol ν whole W₀ x) * g x ∂ν) =
    4*π * f (angular h)

def scale (L : ℝ) := 24 / π * L
theorem scaled_kernel (L : ℝ) :
    angular (fun a b => K (scale L * a) - K (scale L * b)) =
    (fun n m j => moment n m j L) := by
  funext n m j
  have h (u q : ℝ) : scale L * v₀ u q = L*q^4*(1-(1-u)^2)^2 := by
    unfold scale v₀
    field_simp
  have h' (u q : ℝ) : scale L * (F u * v₀ u q) = F u * (L*q^4*(1-(1-u)^2)^2) := by
    rw [← h]
    ring
  simp only [angular,moment,integrand,h',h]

variable {ν : Measure X} [IsProbabilityMeasure ν] {J : ℝ → ℝ} {f : Moments → ℝ}
def answer (d : Data ν J f) (ρ p : ℝ) (A : Set (X × X)) :=
  ∫ c, (2 * √(ρ*p) / √6) * weighted A d.g p b₄ c ∂process ν (ρ*W₀)
theorem means (d : Data ν J f) {L ρ p : ℝ} (hr : 0 < ρ) (hp : p ∈ Ioc (0:ℝ) 1)
    (hk : ρ*p = scale L) :
    answer d ρ p d.whole = uncut J L ∧
    answer d ρ p d.side - answer d ρ p d.whole = angleDelta f L := by
  have hw : 0 < W₀ := by unfold W₀; positivity
  have hp' : p ∈ Icc (0:ℝ) 1 := ⟨hp.1.le,hp.2⟩
  have hi {A : Set (X × X)} (ha : MeasurableSet A) :
      Integrable (fun x => K (ρ*p * vol ν A W₀ x) * d.g x) ν := by
    have i := integrable_finset_sum (Finset.range 4) (fun j _ =>
      (density_int ν (mul_pos hr hw).le ha d.hg d.bound hp' j).const_mul (b₄ j))
    refine i.congr (.of_forall fun x => ?_)
    simp only
    rw [← (kd _).1, kernel, Finset.sum_mul]
    apply Finset.sum_congr rfl
    intro j _
    rw [mul_assoc (b₄ j),show ρ*W₀ * frac ν A p x = ρ*p * vol ν A W₀ x by unfold frac vol; ring]
  have sc : (ρ*p)^((3:ℝ)/2) = (24/π)^((3:ℝ)/2) * L^((3:ℝ)/2) := by
    have hl : 0 < L := pos_of_mul_pos_right (show 0 < (24:ℝ)/π*L from (mul_pos hr hp.1).trans_eq hk) (by positivity)
    rw [hk,scale,Real.mul_rpow (by positivity) hl.le]
  unfold answer
  rw [bd4_mean ν hr hw d.hm d.hg d.bound hp' hp.1,
    bd4_mean ν hr hw d.hs d.hg d.bound hp' hp.1,sc]
  constructor
  · rw [d.radial (fun v => K (ρ*p*v)) (by unfold K; fun_prop)]
    have hv (v : ℝ) : ρ*p * (π/24*v^2) = L*v^2 := by rw [hk,scale]; field_simp
    simp_rw [hv]
    unfold uncut D
    ring
  · rw [← mul_sub,← mul_sub,← integral_sub (hi d.hs) (hi d.hm)]
    simp_rw [← sub_mul]
    rw [d.pair (fun a b => K (ρ*p*a) - K (ρ*p*b))
      (by unfold Function.uncurry K; fun_prop),hk,scaled_kernel]
    unfold angleDelta D
    ring

def expectedCone (d : Data ν J f) (ρ p : ℝ → ℝ) (side : Bool) (L : ℝ) :=
  answer d (ρ L) (p L) (if side then d.side else d.whole)
def diff (d : Data ν J f) (ρ p : ℝ → ℝ) (L : ℝ) :=
  expectedCone d ρ p true L - expectedCone d ρ p false L
variable (ρ p : ℝ → ℝ)
def regime := ∀ᶠ L in atTop, 0 < ρ L ∧ p L ∈ Ioc (0:ℝ) 1 ∧ ρ L * p L = scale L
theorem reduce (h : regime ρ p) (d : Data ν J f) :
    expectedCone d ρ p false =ᶠ[atTop] uncut J ∧
    diff d ρ p =ᶠ[atTop] angleDelta f ∧
    expectedCone d ρ p true =ᶠ[atTop] (fun L => uncut J L + angleDelta f L) := by
  have pair : ∀ᶠ L in atTop, expectedCone d ρ p false L = uncut J L ∧
      diff d ρ p L = angleDelta f L := by
    filter_upwards [h] with L hL
    exact means d hL.1 hL.2.1 hL.2.2
  exact ⟨pair.mono fun _ he => he.1, pair.mono fun _ he => he.2,
    pair.mono fun _ he => by dsimp only; rw [← he.1,← he.2,diff]; ring⟩

theorem coneTT (h : regime ρ p) (d : Data ν (fullWeight 1 (-1) 8) time) :
    Tendsto (expectedCone d ρ p false) atTop (𝓝 (-1)) ∧
    Tendsto (fun L : ℝ => diff d ρ p L / L^((3:ℝ)/4)) atTop (𝓝 cT) ∧
    Tendsto (expectedCone d ρ p true) atTop atBot := by
  obtain ⟨hf,hd,hs⟩ := reduce ρ p h d
  refine ⟨uncut_control.1.congr' hf.symm, limitTT.congr' ?_, split_divergence.1.congr' hs.symm⟩
  filter_upwards [hd] with L hL
  rw [hL]
  rfl

theorem coneZZ (h : regime ρ p) (d : Data ν (fullWeight 5 3 24) normal) :
    Tendsto (expectedCone d ρ p false) atTop (𝓝 1) ∧
    Tendsto (fun L : ℝ => diff d ρ p L / L^((1:ℝ)/4)) atTop (𝓝 cZ) ∧
    Tendsto (expectedCone d ρ p true) atTop atTop := by
  obtain ⟨hf,hd,hs⟩ := reduce ρ p h d
  refine ⟨uncut_control.2.congr' hf.symm, limitZZ.congr' ?_, split_divergence.2.1.congr' hs.symm⟩
  filter_upwards [hd] with L hL
  rw [hL]
  rfl

theorem coneXX (h : regime ρ p) (d : Data ν (fullWeight 5 3 24) tangent) :
    Tendsto (expectedCone d ρ p false) atTop (𝓝 1) ∧
    Tendsto (fun L : ℝ => diff d ρ p L / L^((3:ℝ)/4)) atTop (𝓝 (cT / 2)) ∧
    Tendsto (expectedCone d ρ p true) atTop atBot := by
  obtain ⟨hf,hd,hs⟩ := reduce ρ p h d
  refine ⟨uncut_control.2.congr' hf.symm, limitXX.congr' ?_, split_divergence.2.2.congr' hs.symm⟩
  filter_upwards [hd] with L hL
  rw [hL]
  rfl
end PPP.Cone
