-- SPDX-License-Identifier: Apache-2.0
import X6Dynamik.Kette

/-!
# Rekonstruktion der fünf Randparameter

Die Eingabe enthält die drei Zeitabstände, die drei bereits rekonstruierten
Gewichte, den Massstab s, die alten Gradienten und die Seitendaten eT, JT.
Für die Bestimmung von κ stehen eine einzelne Zeile oder alle drei Zeilen
zur Wahl. Die beiden Wege benutzen anschliessend dieselbe Inversion.
-/

namespace X6Prognose.Parameter
open X6Dynamik.Kette X6Dynamik.Glied
noncomputable section

structure Row where
  e : ℝ
  r : ℝ
  f : ℝ
  g : ℝ

structure Input where
  u : Row
  v : Row
  w : Row
  eT : ℝ
  JT : ℝ

structure Result where
  κ : ℝ
  m : ℝ
  a : ℝ
  b : ℝ
  c : ℝ

def observe (s t7 t8 t9 t10 w8 w9 w10 : ℝ) (o : Old) (eT JT : ℝ) : Input :=
  ⟨⟨t8-t7-1, w8/s-1, -(o.J8+o.J9+o.J10), -s*o.A8⟩,
   ⟨t9-t8-1, w9/s-1, -(o.J9+o.J10), -s*o.A9⟩,
   ⟨t10-t9-1, w10/s-1, -o.J10, -s*o.A10⟩,
   eT, JT⟩

def gap (p : Row) : ℝ := p.r-p.e

def load (p : Row) : ℝ := p.f-p.g

def single (d : Input) : ℝ := load d.v / gap d.v

def magnitude (d : Input) : ℝ := gap d.u ^ 2 + gap d.v ^ 2 + gap d.w ^ 2

def pooled (d : Input) : ℝ :=
  (gap d.u * load d.u + gap d.v * load d.v + gap d.w * load d.w) / magnitude d

def loss (d : Input) (z : ℝ) : ℝ :=
  (load d.u - z*gap d.u)^2 + (load d.v - z*gap d.v)^2 + (load d.w - z*gap d.w)^2

def field (p : Row) (k : ℝ) : ℝ := p.e + p.f/k

def inertia (p : Row) (q8 q9 q10 : ℝ) : ℝ :=
  (2*q9 - p.e - p.r) / (2*q9-q8-q10)

def decode (d : Input) (k : ℝ) : Result :=
  let q8 := field d.u k
  let q9 := field d.v k
  let q10 := field d.w k
  let qT := d.eT - 8*d.JT/k
  let m := inertia d.v q8 q9 q10
  ⟨k, m, 2*q8-q9-(d.u.f+d.u.g)/(k*m),
    q10-q9-(d.w.f+d.w.g)/(k*m), qT-(2*qT-d.eT)/m⟩

def recover (d : Input) : Result := decode d (single d)

def recover_all (d : Input) : Result := decode d (pooled d)

structure Aligned (p : Row) (k q : ℝ) : Prop where
  f : p.f = force k q p.e
  g : p.g = force k q p.r

/-- Die beiden Gleichungen der Seite T mit der normierten Länge eT. -/
structure Side (k m c qT eT JT : ℝ) : Prop where
  time : JT + k*(qT-eT)/8 = 0
  scalar : k*m*(qT-c) = k*(2*qT-eT)

variable {k m s a b c qT eT JT q : ℝ} {x : Point} {o : Old} {p : Row} {d : Input}

theorem sign (h : Aligned p k q) : load p = k * gap p := by
  unfold load gap
  rw [h.f, h.g]
  unfold force
  ring

theorem field_exact (hk : k ≠ 0) (h : Aligned p k q) : field p k = q := by
  unfold field
  rw [h.f, force, mul_div_cancel_left₀ _ hk]
  ring

theorem single_exact (h : Aligned d.v k q) (hd : gap d.v ≠ 0) : single d = k := by
  unfold single
  rw [sign h, mul_div_cancel_right₀ _ hd]

theorem pooled_exact {q8 q9 q10 : ℝ}
    (h8 : Aligned d.u k q8) (h9 : Aligned d.v k q9) (h10 : Aligned d.w k q10)
    (hd : magnitude d ≠ 0) : pooled d = k := by
  rw [pooled, div_eq_iff hd, sign h8, sign h9, sign h10, magnitude]
  ring

/-- Quadratische Ergänzung gilt auch für gestörte Eingabedaten. -/
theorem square_loss (hd : magnitude d ≠ 0) (z : ℝ) :
    loss d z = loss d (pooled d) + magnitude d * (z - pooled d)^2 := by
  have normal : pooled d * magnitude d =
      gap d.u * load d.u + gap d.v * load d.v + gap d.w * load d.w := by
    rw [pooled, div_mul_cancel₀ _ hd]
  have h := congrArg (fun t : ℝ => 2*(z-pooled d)*t) normal
  simp only [magnitude] at h
  unfold loss magnitude
  linarith only [h]

theorem unique_minimum (hd : magnitude d ≠ 0) {z : ℝ} (hz : z ≠ pooled d) :
    loss d (pooled d) < loss d z := by
  have hp : 0 < magnitude d := lt_of_le_of_ne
    (add_nonneg (add_nonneg (sq_nonneg _) (sq_nonneg _)) (sq_nonneg _)) hd.symm
  rw [square_loss hd z]
  exact lt_add_of_pos_right _ (mul_pos hp (sq_pos_of_ne_zero (sub_ne_zero.mpr hz)))

/-- Die Residuen entstammen den alten Gradienten, die Flüsse den neuen Gliedern. -/
theorem alignment (hs : 0 < s) (h : Equations s o (flux k m s a b x)) (eT JT : ℝ) :
    let z := observe s x.t7 x.t8 x.t9 x.t10 x.w8 x.w9 x.w10 o eT JT
    Aligned z.u k x.q8 ∧ Aligned z.v k x.q9 ∧ Aligned z.w k x.q10 := by
  obtain ⟨f8,f9,f10,_,_⟩ := telescope h
  obtain ⟨g8,g9,g10⟩ := weights hs h
  exact ⟨⟨f8.symm,g8.symm⟩,⟨f9.symm,g9.symm⟩,⟨f10.symm,g10.symm⟩⟩

theorem middle (hk : k ≠ 0) (h : Equations s o (flux k m s a b x))
    (hn : 2*x.q9-x.q8-x.q10 ≠ 0) (he : p.e = x.t9-x.t8-1) (hr : p.r = x.w9/s-1) :
    inertia p x.q8 x.q9 x.q10 = m := by
  have u := h.q9
  simp only [flux, momentum, force] at u
  rw [inertia, div_eq_iff hn, he, hr]
  apply mul_left_cancel₀ hk
  linarith only [u]

theorem initial (hk : k ≠ 0) (hm : m ≠ 0) (h : Equations s o (flux k m s a b x))
    (hf : p.f = (flux k m s a b x).f8) (hg : p.g = (flux k m s a b x).g8) :
    2*x.q8-x.q9-(p.f+p.g)/(k*m) = a := by
  have u := h.q8
  rw [hf,hg,sub_eq_iff_eq_add',← sub_eq_iff_eq_add,eq_div_iff (mul_ne_zero hk hm)]
  simp only [flux, momentum] at u ⊢
  linarith only [u]

theorem terminal (hk : k ≠ 0) (hm : m ≠ 0) (h : Equations s o (flux k m s a b x))
    (hf : p.f = (flux k m s a b x).f10) (hg : p.g = (flux k m s a b x).g10) :
    x.q10-x.q9-(p.f+p.g)/(k*m) = b := by
  have u := h.q10
  rw [hf,hg,sub_eq_iff_eq_add',← sub_eq_iff_eq_add,eq_div_iff (mul_ne_zero hk hm)]
  simp only [flux, momentum] at u ⊢
  linarith only [u]

theorem side_exact (hk : k ≠ 0) (hm : m ≠ 0) (h : Side k m c qT eT JT) :
    eT-8*JT/k = qT ∧ qT-(2*qT-eT)/m = c := by
  constructor
  · rw [sub_eq_iff_eq_add',← sub_eq_iff_eq_add,eq_div_iff hk]
    linarith only [h.time]
  · rw [sub_eq_iff_eq_add',← sub_eq_iff_eq_add,eq_div_iff hm]
    apply mul_left_cancel₀ hk
    linarith only [h.scalar]

theorem decode_exact (hs : 0 < s) (hk : k ≠ 0) (hm : m ≠ 0)
    (h : Equations s o (flux k m s a b x)) (l : Side k m c qT eT JT)
    (hn : 2*x.q9-x.q8-x.q10 ≠ 0) :
    decode (observe s x.t7 x.t8 x.t9 x.t10 x.w8 x.w9 x.w10 o eT JT) k =
      ⟨k,m,a,b,c⟩ := by
  let z := observe s x.t7 x.t8 x.t9 x.t10 x.w8 x.w9 x.w10 o eT JT
  obtain ⟨u,v,w⟩ := alignment hs h eT JT
  change Aligned z.u k x.q8 at u
  change Aligned z.v k x.q9 at v
  change Aligned z.w k x.q10 at w
  have h9 := middle (p := z.v) hk h hn rfl rfl
  have h8 := initial (p := z.u) hk hm h u.f u.g
  have h10 := terminal (p := z.w) hk hm h w.f w.g
  obtain ⟨ht,hc⟩ := side_exact hk hm l
  change z.eT-8*z.JT/k = qT at ht
  change qT-(2*qT-z.eT)/m = c at hc
  change decode z k = _
  simp only [decode, field_exact hk u, field_exact hk v, field_exact hk w, ht, h9, h8, h10, hc]

/-- Die Ausgabefunktion erhält kein Skalarfeld und keinen der fünf Parameter. -/
theorem reconstruct (hs : 0 < s) (hk : k ≠ 0) (hm : m ≠ 0)
    (h : Equations s o (flux k m s a b x)) (l : Side k m c qT eT JT)
    (hn : 2*x.q9-x.q8-x.q10 ≠ 0) (hd : x.w9/s-1 ≠ x.t9-x.t8-1) :
    recover (observe s x.t7 x.t8 x.t9 x.t10 x.w8 x.w9 x.w10 o eT JT) =
      ⟨k,m,a,b,c⟩ := by
  obtain ⟨_,v,_⟩ := alignment hs h eT JT
  rw [recover, single_exact v (sub_ne_zero.mpr hd)]
  exact decode_exact hs hk hm h l hn

/-- Die Auswertung aller drei Zeilen erlaubt auch einen verschwindenden Abstand bei 9. -/
theorem reconstruct_all (hs : 0 < s) (hk : k ≠ 0) (hm : m ≠ 0)
    (h : Equations s o (flux k m s a b x)) (l : Side k m c qT eT JT)
    (hn : 2*x.q9-x.q8-x.q10 ≠ 0)
    (hd : magnitude (observe s x.t7 x.t8 x.t9 x.t10 x.w8 x.w9 x.w10 o eT JT) ≠ 0) :
    recover_all (observe s x.t7 x.t8 x.t9 x.t10 x.w8 x.w9 x.w10 o eT JT) =
      ⟨k,m,a,b,c⟩ := by
  obtain ⟨u,v,w⟩ := alignment hs h eT JT
  rw [recover_all, pooled_exact u v w hd]
  exact decode_exact hs hk hm h l hn

end
end X6Prognose.Parameter
