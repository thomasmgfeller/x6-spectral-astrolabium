import PPP.Square
/-! Reduction on the null square, including the Jacobian. -/
noncomputable section
open MeasureTheory Set Real X6
namespace PPP.Square
attribute [local instance] unif

theorem square_integrable {h : Pt → ℝ} (hc : Continuous h) : Integrable h law := by
  have hi := hc.continuousOn.integrableOn_compact
    ((isCompact_Icc (a:=(0:ℝ)) (b:=1)).prod (isCompact_Icc (a:=(0:ℝ)) (b:=1)))
    (μ:=volume.prod volume)
  rw [law,U,Measure.prod_restrict]
  exact hi.mono_set (Set.prod_mono Ioo_subset_Icc_self Ioo_subset_Icc_self)

theorem lower {h : Pt → ℝ} (hc : Continuous h)
    (hs : ∀ z, h z.swap = h z) (hd : ∀ x, h (x,x) = 0) :
    (∫ z, h z ∂law) = 2 * ∫ q, ∫ y in I q, h (q,y) ∂volume ∂U := by
  let a : Set Pt := {z | z.2 < z.1}
  have ha : MeasurableSet a := measurableSet_lt measurable_snd measurable_fst
  let b := a.indicator h
  have hi : Integrable b law := (square_integrable hc).indicator ha
  have hi' : Integrable (fun z => b z.swap) law :=
    Measure.measurePreserving_swap.integrable_comp_of_integrable hi
  have eq : h = fun z => b z + b z.swap := by
    funext z
    rcases z with ⟨x,y⟩
    have hh : h (y,x) = h (x,y) := hs (x,y)
    rcases lt_trichotomy x y with l|l|l
    · simp [b,a,l,not_lt.mpr l.le,hh]
    · simp [b,a,l,hd]
    · simp [b,a,l,not_lt.mpr l.le]
  calc
    _ = (∫ z, b z + b z.swap ∂law) := by exact congrArg (fun f => ∫ z, f z ∂law) eq
    _ = _ := by
      rw [integral_add hi hi',integral_prod_swap,← two_mul,integral_prod _ hi]
      congr 1
      apply integral_congr_ae
      filter_upwards [ae_restrict_mem (μ:=volume) measurableSet_Ioo] with q hq
      have hh : (fun y => b (q,y)) = (Iio q).indicator (fun y => h (q,y)) := by
        funext y; simp [b,a,indicator]
      rw [hh,integral_indicator measurableSet_Iio,U,Measure.restrict_restrict measurableSet_Iio]
      have he : Iio q ∩ I 1 = I q := by
        ext y
        exact ⟨fun h => ⟨h.2.1,h.1⟩, fun h => ⟨h.2,h.1,h.2.trans hq.2⟩⟩
      rw [he]

def kernelField (s : Bool) (L : ℝ) (z : Pt) :=
  K₂ (L * area s z.1 z.2) * ((z.1-z.2)/2)^2

def shape (s : Bool) (t : ℝ) := if s then f t else t
def reduced (s : Bool) (L : ℝ) (z : Pt) :=
  (1-z.2)^2 * (z.1^3 * K₂ (L*shape s z.2*z.1^2))

theorem diagonal (s : Bool) (L : ℝ) :
    (∫ z, kernelField s L z ∂law) =
      (1/2) * ∫ t, (1-t)^2 * ∫ q, q^3 * K₂ (L * shape s t * q^2) ∂U ∂U := by
  have hc : Continuous (kernelField s L) := by
    unfold kernelField area K₂
    cases s <;> simp <;> fun_prop
  have hr : Continuous (reduced s L) := by
    unfold reduced shape K₂ f
    cases s <;> simp <;> fun_prop
  have hs (z : Pt) : kernelField s L z.swap = kernelField s L z := by
    simp only [kernelField,area,Prod.fst_swap,Prod.snd_swap]
    rw [min_comm,mul_comm z.2 z.1]
    ring
  have hd (x : ℝ) : kernelField s L (x,x) = 0 := by simp [kernelField]
  have eq (q : ℝ) (hq : q ∈ I 1) :
      (∫ y in I q, kernelField s L (q,y)) = (1/4) * ∫ t, reduced s L (q,t) ∂U := by
    have h := intervalIntegral.integral_comp_mul_left (a:=(0:ℝ)) (b:=1)
      (fun y => kernelField s L (q,y)) hq.1.ne'
    rw [mul_zero,mul_one,smul_eq_mul,intervalIntegral.integral_of_le zero_le_one,
      intervalIntegral.integral_of_le hq.1.le,integral_Ioc_eq_integral_Ioo,integral_Ioc_eq_integral_Ioo] at h
    rw [← mul_inv_cancel_left₀ hq.1.ne' (∫ y in I q, kernelField s L (q,y)),
      ← h,← integral_const_mul,← integral_const_mul]
    apply setIntegral_congr_fun measurableSet_Ioo
    intro t ht
    have htq : q*t ≤ q := mul_le_of_le_one_right hq.1.le ht.2.le
    have ht' : L * area s q (q*t) = L * shape s t * q^2 := by
      cases s <;> simp [area,shape,min_eq_right htq,f] <;> ring
    simp only [kernelField,reduced,ht']
    ring
  rw [lower hc hs hd]
  have h1 : (∫ q, ∫ y in I q, kernelField s L (q,y) ∂volume ∂U) =
      (1/4) * ∫ z, reduced s L z ∂law := by
    rw [integral_prod _ (square_integrable hr),← integral_const_mul]
    exact integral_congr_ae ((ae_restrict_mem (μ:=volume) measurableSet_Ioo).mono eq)
  rw [h1,integral_prod_symm _ (square_integrable hr)]
  simp only [reduced,integral_const_mul]
  ring
end PPP.Square
