import PPP.Operator
/-! The actual open null square. The diagonal has zero area. We assign the
diagonal to the closure of either side when testing an intermediate event. -/
noncomputable section
open MeasureTheory Set Real X6
namespace PPP.Square
abbrev Pt := ℝ × ℝ
abbrev I (t : ℝ) := Ioo (0:ℝ) t
abbrev cube := I 1 ×ˢ I 1
abbrev law := U.prod U
local instance unif : IsProbabilityMeasure U where
  measure_univ := by simp [U,Real.volume_Ioo]

theorem ilen {t : ℝ} (ht : t ∈ I 1) : U.real (I t) = t := by
  have h : I t ⊆ I 1 := Ioo_subset_Ioo le_rfl ht.2.le
  rw [U,measureReal_restrict_apply measurableSet_Ioo,inter_eq_self_of_subset_left h,
    Real.volume_real_Ioo,sub_zero,max_eq_left ht.1.le]

theorem sub_U {t : ℝ} (ht : t ≤ 1) (f : ℝ → ℝ) :
    (∫ y in I t, f y ∂U) = ∫ y in I t, f y := by
  have h : I t ⊆ I 1 := Ioo_subset_Ioo le_rfl ht
  rw [U,Measure.restrict_restrict measurableSet_Ioo,inter_eq_self_of_subset_left h]

def triangle (t : ℝ) : Set Pt := {z | z.2 ∈ I t ∧ z.1 ∈ I z.2}
theorem tri_meas (t : ℝ) : MeasurableSet (triangle t) :=
  (measurableSet_Ioo.preimage measurable_snd).inter
    ((measurableSet_lt measurable_const measurable_fst).inter
      (measurableSet_lt measurable_fst measurable_snd))

theorem triangle_area {t : ℝ} (ht : t ∈ I 1) : law.real (triangle t) = t^2/2 := by
  have h (y : ℝ) : (∫ x, (triangle t).indicator (fun _ => (1:ℝ)) (x,y) ∂U) =
      (I t).indicator (fun y => y) y := by
    by_cases hy : y ∈ I t
    · have hh : y ∈ I 1 := ⟨hy.1, hy.2.trans ht.2⟩
      have e : (fun x => (triangle t).indicator (fun _ => (1:ℝ)) (x,y)) =
          (I y).indicator (fun _ => (1:ℝ)) := by
        funext x
        simp only [indicator,triangle,mem_setOf_eq,hy,true_and]
      rw [e,integral_indicator_const _ measurableSet_Ioo,ilen hh,
        indicator_of_mem hy,smul_eq_mul,mul_one]
    · simp only [indicator,triangle,mem_setOf_eq,hy,false_and,if_false,integral_zero]
  have hi : Integrable ((triangle t).indicator (fun _ => (1:ℝ))) law :=
    (integrable_const _).indicator (tri_meas _)
  have a := integral_indicator_const (μ:=law) (1:ℝ) (tri_meas t)
  rw [smul_eq_mul,mul_one,integral_prod_symm _ hi] at a
  rw [← a]
  simp_rw [h]
  rw [integral_indicator measurableSet_Ioo, sub_U ht.2.le,← integral_Ioc_eq_integral_Ioo,
    ← intervalIntegral.integral_of_le ht.1.le,integral_id]
  norm_num

def rect (p : Pt) := I p.1 ×ˢ I p.2
def front (p : Pt) := rect p \ triangle p.2
def cut (s : Bool) : Set (Pt × Pt) := if s then
    ({a | a.1.2 ≤ a.1.1} ∩ {a | a.2 ∈ front a.1}) ∪
    ({a | a.1.1 < a.1.2} ∩ {a | a.2.swap ∈ front a.1.swap})
  else {a | a.2 ∈ rect a.1}

theorem rect_meas : MeasurableSet {a : Pt × Pt | a.2 ∈ rect a.1} := by
  exact ((measurableSet_lt measurable_const (by fun_prop)).inter
    (measurableSet_lt (by fun_prop) (by fun_prop))).inter
      ((measurableSet_lt measurable_const (by fun_prop)).inter
        (measurableSet_lt (by fun_prop) (by fun_prop)))

theorem front_meas : MeasurableSet {a : Pt × Pt | a.2 ∈ front a.1} := by
  have h : MeasurableSet {a : Pt × Pt | a.2 ∈ triangle a.1.2} := by
    exact ((measurableSet_lt measurable_const (by fun_prop)).inter
      (measurableSet_lt (by fun_prop) (by fun_prop))).inter
        ((measurableSet_lt measurable_const (by fun_prop)).inter
          (measurableSet_lt (by fun_prop) (by fun_prop)))
  exact rect_meas.diff h

theorem cut_meas (s : Bool) : MeasurableSet (cut s) := by
  cases s
  · exact rect_meas
  have ha : MeasurableSet {a : Pt × Pt | a.1.2 ≤ a.1.1} := measurableSet_le (by fun_prop) (by fun_prop)
  have hb : MeasurableSet {a : Pt × Pt | a.1.1 < a.1.2} := measurableSet_lt (by fun_prop) (by fun_prop)
  have hc := front_meas.preimage (show Measurable (fun a : Pt × Pt => (a.1.swap,a.2.swap)) by fun_prop)
  exact (ha.inter front_meas).union (hb.inter hc)

theorem front_area {x y : ℝ} (hx : x ∈ I 1) (hy : y ∈ I 1) (h : y ≤ x) :
    law.real (front (x,y)) = x*y-y^2/2 := by
  have hs : triangle y ⊆ rect (x,y) :=
    fun _ hz => ⟨⟨hz.2.1,hz.2.2.trans_le (hz.1.2.le.trans h)⟩,hz.1⟩
  unfold front
  rw [measureReal_diff hs (tri_meas y),triangle_area hy]
  unfold rect
  rw [measureReal_prod_prod,ilen hx,ilen hy]

def area (s : Bool) (x y : ℝ) := x*y - if s then min x y ^ 2 / 2 else 0

theorem area_eq (s : Bool) {x y : ℝ} (hx : x ∈ I 1) (hy : y ∈ I 1) :
    law.real (sectionAt (cut s) (x,y)) = area s x y := by
  cases s
  · change law.real (I x ×ˢ I y) = _
    simp [area,measureReal_prod_prod,ilen hx,ilen hy]
  rcases le_or_gt y x with h|h
  · have e : sectionAt (cut true) (x,y) = front (x,y) := by
      ext z; simp [sectionAt,cut,h,not_lt.mpr h]
    rw [e,front_area hx hy h]
    simp [area,min_eq_right h]
  · have e : sectionAt (cut true) (x,y) = Prod.swap ⁻¹' front (y,x) := by
      ext z; simp [sectionAt,cut,h,not_le.mpr h,Prod.swap]
    have hs : MeasurableSet (front (y,x)) := front_meas.preimage measurable_prodMk_left
    rw [e,measureReal_def,← Measure.map_apply measurable_swap hs,
      Measure.prod_swap,← measureReal_def,front_area hy hx h.le]
    simp [area,min_eq_left h.le,mul_comm]
end PPP.Square
