import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

/-!
# Gemeinsame Schichtgewichte bei 4, 11, 13, 16, 18 und 19

Die sechs Zeilen R_j enthalten Summen quadrierter Zeitdifferenzen je Schicht.
Die Rechnung verwendet reelle Zahlen. Sie setzt die Vorzeichen der Minoren
voraus, die im separaten Intervallzertifikat aus den Zeitboxen folgen.
-/
namespace X6.Schicht

structure Four where
  a : ℝ
  b : ℝ
  c : ℝ
  d : ℝ

structure Seven where
  lo : Four
  e : ℝ
  f : ℝ
  g : ℝ

def dot (u v : Four) : ℝ := u.a*v.a + u.b*v.b + u.c*v.c + u.d*v.d

def Q (u w : Seven) : ℝ := dot u.lo w.lo + u.e*w.e + u.f*w.f + u.g*w.g

def pair (d₀ h₀ d₁ h₁ : ℝ) : ℝ := d₀*h₁ - d₁*h₀

def tri (d₀ d₁ d₂ h₀ h₁ h₂ r₀ r₁ r₂ : ℝ) : ℝ :=
  d₀*(h₁*r₂ - h₂*r₁) + d₁*(h₂*r₀ - h₀*r₂) + d₂*(h₀*r₁ - h₁*r₀)

def leftDet (D H r : Four) : ℝ :=
  tri D.a D.b D.c H.a H.b H.c r.a r.b r.c

def rightDet (D H r : Four) : ℝ :=
  tri D.b D.c D.d H.b H.c H.d r.b r.c r.d

/-- Nur benachbarte Paare und aufeinanderfolgende Tripel werden vorausgesetzt. -/
structure Minors (D H r : Four) : Prop where
  p₀ : 0 < D.a
  p₁ : 0 < D.b
  p₂ : 0 < D.c
  p₃ : 0 < D.d
  m₀₁ : 0 < pair D.a H.a D.b H.b
  m₁₂ : 0 < pair D.b H.b D.c H.c
  m₂₃ : 0 < pair D.c H.c D.d H.d
  m₀₁₂ : 0 < leftDet D H r
  m₁₂₃ : 0 < rightDet D H r

def OneNegative (w : Four) : Prop :=
  (w.a < 0 ∧ 0 < w.b ∧ 0 < w.c ∧ 0 < w.d) ∨
  (0 < w.a ∧ w.b < 0 ∧ 0 < w.c ∧ 0 < w.d) ∨
  (0 < w.a ∧ 0 < w.b ∧ w.c < 0 ∧ 0 < w.d) ∨
  (0 < w.a ∧ 0 < w.b ∧ 0 < w.c ∧ w.d < 0)

theorem positive_factor {a b : ℝ} (ha : 0 < a) (hab : 0 < a*b) : 0 < b := by
  exact lt_of_not_ge fun hb => (not_lt_of_ge (mul_nonpos_of_nonneg_of_nonpos ha.le hb)) hab

theorem chain {d₀ d₁ d₂ h₀ h₁ h₂ : ℝ}
    (p₀ : 0 < d₀) (p₁ : 0 < d₁) (p₂ : 0 < d₂)
    (m : 0 < pair d₀ h₀ d₁ h₁) (n : 0 < pair d₁ h₁ d₂ h₂) :
    0 < pair d₀ h₀ d₂ h₂ := by
  apply positive_factor p₁
  calc
    0 < d₂ * pair d₀ h₀ d₁ h₁ + d₀ * pair d₁ h₁ d₂ h₂ :=
      add_pos (mul_pos p₂ m) (mul_pos p₀ n)
    _ = d₁ * pair d₀ h₀ d₂ h₂ := by unfold pair; ring

theorem abscissa {d₀ d₁ h₀ h₁ : ℝ} (p₀ : 0 < d₀) (p₁ : 0 < d₁)
    (m : 0 < pair d₀ h₀ d₁ h₁) : h₀ / d₀ < h₁ / d₁ := by
  rw [div_lt_div_iff₀ p₀ p₁, mul_comm h₀, mul_comm h₁]
  exact sub_pos.mp m

/-- Sekanten für die Punkte (hᵢ/dᵢ, rᵢ/dᵢ) in gekürzter Form. -/
theorem secants {d₀ d₁ d₂ h₀ h₁ h₂ r₀ r₁ r₂ : ℝ}
    (p₁ : 0 < d₁) (m : 0 < pair d₀ h₀ d₁ h₁) (n : 0 < pair d₁ h₁ d₂ h₂)
    (u : 0 < tri d₀ d₁ d₂ h₀ h₁ h₂ r₀ r₁ r₂) :
    pair d₀ r₀ d₁ r₁ / pair d₀ h₀ d₁ h₁ <
    pair d₁ r₁ d₂ r₂ / pair d₁ h₁ d₂ h₂ := by
  rw [div_lt_div_iff₀ m n]
  apply sub_pos.mp
  calc
    0 < d₁ * tri d₀ d₁ d₂ h₀ h₁ h₂ r₀ r₁ r₂ := mul_pos p₁ u
    _ = _ := by unfold pair tri; ring

/-- Falls nur ein Gewicht negativ ist, kann es nicht am Rand liegen. -/
theorem endpoints {D H r w : Four} (M : Minors D H r)
    (dw : dot D w = 0) (hw : dot H w = 0) (signs : OneNegative w) :
    0 < w.a ∧ 0 < w.d := by
  have m₀₂ := chain M.p₀ M.p₁ M.p₂ M.m₀₁ M.m₁₂
  have m₁₃ := chain M.p₁ M.p₂ M.p₃ M.m₁₂ M.m₂₃
  have m₀₃ := chain M.p₀ M.p₂ M.p₃ m₀₂ M.m₂₃
  rcases signs with h | h | h | h
  · have impossible : (0 : ℝ) < 0 := by
      calc
        0 < pair D.a H.a D.b H.b * w.b + pair D.a H.a D.c H.c * w.c +
            pair D.a H.a D.d H.d * w.d :=
          add_pos (add_pos (mul_pos M.m₀₁ h.2.1) (mul_pos m₀₂ h.2.2.1))
            (mul_pos m₀₃ h.2.2.2)
        _ = D.a * dot H w - H.a * dot D w := by unfold pair dot; ring
        _ = 0 := by rw [dw, hw]; ring
    exact (lt_irrefl _ impossible).elim
  · exact ⟨h.1, h.2.2.2⟩
  · exact ⟨h.1, h.2.2.2⟩
  · have impossible : (0 : ℝ) < 0 := by
      calc
        0 < pair D.a H.a D.d H.d * w.a + pair D.b H.b D.d H.d * w.b +
            pair D.c H.c D.d H.d * w.c :=
          add_pos (add_pos (mul_pos m₀₃ h.1) (mul_pos m₁₃ h.2.1))
            (mul_pos M.m₂₃ h.2.2.1)
        _ = H.d * dot D w - D.d * dot H w := by unfold pair dot; ring
        _ = 0 := by rw [dw, hw]; ring
    exact (lt_irrefl _ impossible).elim

/-- Exakte Identität für die Höhe über der Sekante zwischen 1 und 2. -/
theorem determinant_identity {D H r w : Four}
    (dw : dot D w = 0) (hw : dot H w = 0) :
    pair D.b H.b D.c H.c * dot r w = leftDet D H r * w.a + rightDet D H r * w.d := by
  calc
    _ = leftDet D H r * w.a + rightDet D H r * w.d +
        (r.b*H.c-r.c*H.b)*dot D w + (D.b*r.c-D.c*r.b)*dot H w := by
      unfold pair dot leftDet rightDet tri
      ring
    _ = _ := by rw [dw, hw]; ring

theorem convexity_obstruction {D H r w : Four} (M : Minors D H r)
    (dw : dot D w = 0) (hw : dot H w = 0) (signs : OneNegative w) :
    0 < dot r w := by
  obtain ⟨a, d⟩ := endpoints M dw hw signs
  apply positive_factor M.m₁₂
  rw [determinant_identity dw hw]
  exact add_pos (mul_pos M.m₀₁₂ a) (mul_pos M.m₁₂₃ d)

/-! ## Elimination der Schichten 6, 5 und 4 -/

def cut (u v : Seven) (k : ℝ) : Seven :=
  ⟨⟨u.lo.a-k*v.lo.a, u.lo.b-k*v.lo.b, u.lo.c-k*v.lo.c, u.lo.d-k*v.lo.d⟩,
   u.e-k*v.e, u.f-k*v.f, u.g-k*v.g⟩

theorem cut_dot (u v w : Seven) (k : ℝ) :
    Q (cut u v k) w = Q u w - k*Q v w := by
  simp only [Q, cut, dot]
  ring

theorem cancel_cut {u v w : Seven} (k : ℝ) (hu : Q u w = 0) (hv : Q v w = 0) :
    Q (cut u v k) w = 0 := by
  rw [cut_dot, hu, hv, mul_zero, sub_zero]

def low (v : Seven) : Prop := v.e = 0 ∧ v.f = 0 ∧ v.g = 0

theorem low_dot {v : Seven} (h : low v) (w : Seven) : Q v w = dot v.lo w.lo := by
  rw [Q, h.1, h.2.1, h.2.2]
  ring

structure Rows where
  r4 : Seven
  r11 : Seven
  r13 : Seven
  r16 : Seven
  r18 : Seven
  r19 : Seven

def D (s : Rows) := cut s.r16 s.r4 1
def E (s : Rows) := cut s.r19 s.r16 1
def F (s : Rows) := cut s.r11 s.r16 1
def G (s : Rows) := cut s.r13 s.r16 1
def U (s : Rows) := cut s.r18 s.r16 1
noncomputable def H₅ (s : Rows) := cut (U s) (G s) ((U s).g / (G s).g)
noncomputable def H₄ (s : Rows) := cut (H₅ s) (F s) ((H₅ s).f / (F s).f)
noncomputable def H (s : Rows) := cut (H₄ s) (E s) ((H₄ s).e / (E s).e)

structure Triangle (s : Rows) : Prop where
  r4 : low s.r4
  r16 : low s.r16
  r11 : s.r11.g = 0
  r19 : s.r19.f = 0 ∧ s.r19.g = 0
  pe : s.r19.e ≠ 0
  pf : s.r11.f ≠ 0
  pg : s.r13.g ≠ 0

theorem triangular {s : Rows} (t : Triangle s) : low (D s) ∧ low (H s) := by
  have eg : (E s).g = 0 := by simp only [E, cut, t.r19.2, t.r16.2.2, mul_zero, sub_zero]
  have ef : (E s).f = 0 := by simp only [E, cut, t.r19.1, t.r16.2.1, mul_zero, sub_zero]
  have fg : (F s).g = 0 := by simp only [F, cut, t.r11, t.r16.2.2, mul_zero, sub_zero]
  have pe : (E s).e ≠ 0 := by simpa only [E, cut, t.r16.1, mul_zero, sub_zero] using t.pe
  have pf : (F s).f ≠ 0 := by simpa only [F, cut, t.r16.2.1, mul_zero, sub_zero] using t.pf
  have pg : (G s).g ≠ 0 := by simpa only [G, cut, t.r16.2.2, mul_zero, sub_zero] using t.pg
  have g₅ : (H₅ s).g = 0 := sub_eq_zero.mpr (div_mul_cancel₀ (U s).g pg).symm
  have f₄ : (H₄ s).f = 0 := sub_eq_zero.mpr (div_mul_cancel₀ (H₅ s).f pf).symm
  have g₄ : (H₄ s).g = 0 := by
    change (H₅ s).g - (H₅ s).f / (F s).f * (F s).g = 0
    rw [fg, g₅, mul_zero, sub_zero]
  have e : (H s).e = 0 := sub_eq_zero.mpr (div_mul_cancel₀ (H₄ s).e pe).symm
  have f : (H s).f = 0 := by
    change (H₄ s).f - (H₄ s).e / (E s).e * (E s).f = 0
    rw [ef, f₄, mul_zero, sub_zero]
  have g : (H s).g = 0 := by
    change (H₄ s).g - (H₄ s).e / (E s).e * (E s).g = 0
    rw [eg, g₄, mul_zero, sub_zero]
  refine ⟨?_, e, f, g⟩
  simp only [low, D, cut, t.r16.1, t.r16.2.1, t.r16.2.2, t.r4.1, t.r4.2.1, t.r4.2.2,
    mul_zero, sub_zero, and_self]

structure SameClock (s : Rows) (w : Seven) : Prop where
  j4 : Q s.r4 w = Q s.r16 w
  j11 : Q s.r11 w = Q s.r16 w
  j13 : Q s.r13 w = Q s.r16 w
  j18 : Q s.r18 w = Q s.r16 w
  j19 : Q s.r19 w = Q s.r16 w

theorem constraints {s : Rows} {w : Seven} (h : SameClock s w) :
    Q (D s) w = 0 ∧ Q (H s) w = 0 := by
  have e : Q (E s) w = 0 := by rw [E, cut_dot, h.j19, one_mul, sub_self]
  have f : Q (F s) w = 0 := by rw [F, cut_dot, h.j11, one_mul, sub_self]
  have g : Q (G s) w = 0 := by rw [G, cut_dot, h.j13, one_mul, sub_self]
  have u : Q (U s) w = 0 := by rw [U, cut_dot, h.j18, one_mul, sub_self]
  have h₅ : Q (H₅ s) w = 0 := cancel_cut _ u g
  have h₄ : Q (H₄ s) w = 0 := cancel_cut _ h₅ f
  exact ⟨by rw [D, cut_dot, h.j4, one_mul, sub_self], cancel_cut _ h₄ e⟩

/-- Bei gemeinsamer Norm und genau einem negativen Gewicht der ersten vier
Schichten ist die gemeinsame Norm zwingend positiv. -/
theorem common_clock_positive {s : Rows} {w : Seven} (t : Triangle s)
    (m : Minors (D s).lo (H s).lo s.r16.lo) (h : SameClock s w)
    (signs : OneNegative w.lo) : 0 < Q s.r16 w := by
  obtain ⟨d, u⟩ := constraints h
  obtain ⟨ld, lu⟩ := triangular t
  rw [low_dot ld] at d
  rw [low_dot lu] at u
  rw [low_dot t.r16]
  exact convexity_obstruction m d u signs

theorem no_timelike_clock {s : Rows} {w : Seven} (t : Triangle s)
    (m : Minors (D s).lo (H s).lo s.r16.lo) (h : SameClock s w)
    (signs : OneNegative w.lo) (time : Q s.r16 w < 0) : False :=
  (not_lt_of_ge (common_clock_positive t m h signs).le) time


/-! ## Signatur an Ereignis 16

Die Zeilen der Matrix sind die vier Feldsprünge in der Reihenfolge der
Schichten. Eine Lorentz-Basiswahl steckt in diesen Einträgen. Wir fordern
nur die quadratische Identität für alle Argumente, keine Invertierbarkeit.
-/

structure Array4 where
  u : Four
  v : Four
  z : Four
  t : Four

def eta (x : Four) : ℝ := x.b^2 + x.c^2 + x.d^2 - x.a^2

def pull (A : Array4) (w x : Four) : ℝ :=
  w.a*(dot A.u x)^2 + w.b*(dot A.v x)^2 + w.c*(dot A.z x)^2 + w.d*(dot A.t x)^2

def Lorentz (A : Array4) (w : Four) : Prop := ∀ x : Four, pull A w x = eta x

/-- Zwei Zeilen verschwinden gemeinsam auf einer raumartigen Richtung.
Bei verschwindendem Kreuzprodukt wird die Richtung separat konstruiert. -/
theorem spatial_annihilator (p q : Four) :
    ∃ x : Four, 0 < eta x ∧ dot p x = 0 ∧ dot q x = 0 := by
  by_cases minor : p.b*q.c = q.b*p.c
  · by_cases pb : p.b = 0
    · by_cases qb : q.b = 0
      · refine ⟨⟨0,1,0,0⟩, ?_, ?_, ?_⟩
        · norm_num [eta]
        · simp [dot, pb]
        · simp [dot, qb]
      · refine ⟨⟨0,-q.c,q.b,0⟩, ?_, ?_, ?_⟩
        · change 0 < (-q.c)^2 + q.b^2 + 0^2 - 0^2
          nlinarith only [sq_nonneg q.c, sq_pos_of_ne_zero qb]
        · change p.a*0 + p.b*(-q.c) + p.c*q.b + p.d*0 = 0
          linarith only [minor]
        · simp only [dot]; ring
    · refine ⟨⟨0,-p.c,p.b,0⟩, ?_, ?_, ?_⟩
      · change 0 < (-p.c)^2 + p.b^2 + 0^2 - 0^2
        nlinarith only [sq_nonneg p.c, sq_pos_of_ne_zero pb]
      · simp only [dot]; ring
      · change q.a*0 + q.b*(-p.c) + q.c*p.b + q.d*0 = 0
        linarith only [minor]
  · refine ⟨⟨0, p.c*q.d-p.d*q.c, p.d*q.b-p.b*q.d, p.b*q.c-q.b*p.c⟩, ?_, ?_, ?_⟩
    · simp only [eta]
      have k := sq_pos_of_ne_zero (sub_ne_zero.mpr minor)
      exact sub_pos.mpr (by
        rw [zero_pow (by decide : 2 ≠ 0)]
        exact add_pos_of_nonneg_of_pos (add_nonneg (sq_nonneg _) (sq_nonneg _)) k)
    · simp only [dot]; ring
    · simp only [dot]; ring

theorem two_terms {p q : ℝ} (x y : ℝ) (h : 0 < p*x^2 + q*y^2) :
    0 < p ∨ 0 < q := by
  rcases lt_or_ge 0 p with hp | hp
  · exact Or.inl hp
  · right
    exact lt_of_not_ge fun hq => (not_lt_of_ge (add_nonpos
      (mul_nonpos_of_nonpos_of_nonneg hp (sq_nonneg x))
      (mul_nonpos_of_nonpos_of_nonneg hq (sq_nonneg y)))) h

theorem lorentz_signs {A : Array4} {w : Four} (L : Lorentz A w) : OneNegative w := by
  have pos : ∀ x, 0 < eta x → 0 < pull A w x := fun x hx => (L x).symm ▸ hx
  have hab : 0 < w.a ∨ 0 < w.b := by
    obtain ⟨r, hr, hz, ht⟩ := spatial_annihilator A.z A.t
    apply two_terms (dot A.u r) (dot A.v r)
    simpa only [pull, hz, ht, zero_pow (by decide : 2 ≠ 0), mul_zero, add_zero, zero_add] using pos r hr
  have hac : 0 < w.a ∨ 0 < w.c := by
    obtain ⟨r, hr, hz, ht⟩ := spatial_annihilator A.v A.t
    apply two_terms (dot A.u r) (dot A.z r)
    simpa only [pull, hz, ht, zero_pow (by decide : 2 ≠ 0), mul_zero, add_zero, zero_add] using pos r hr
  have had : 0 < w.a ∨ 0 < w.d := by
    obtain ⟨r, hr, hz, ht⟩ := spatial_annihilator A.v A.z
    apply two_terms (dot A.u r) (dot A.t r)
    simpa only [pull, hz, ht, zero_pow (by decide : 2 ≠ 0), mul_zero, add_zero, zero_add] using pos r hr
  have hbc : 0 < w.b ∨ 0 < w.c := by
    obtain ⟨r, hr, hz, ht⟩ := spatial_annihilator A.u A.t
    apply two_terms (dot A.v r) (dot A.z r)
    simpa only [pull, hz, ht, zero_pow (by decide : 2 ≠ 0), mul_zero, add_zero, zero_add] using pos r hr
  have hbd : 0 < w.b ∨ 0 < w.d := by
    obtain ⟨r, hr, hz, ht⟩ := spatial_annihilator A.u A.z
    apply two_terms (dot A.v r) (dot A.t r)
    simpa only [pull, hz, ht, zero_pow (by decide : 2 ≠ 0), mul_zero, add_zero, zero_add] using pos r hr
  have hcd : 0 < w.c ∨ 0 < w.d := by
    obtain ⟨r, hr, hz, ht⟩ := spatial_annihilator A.u A.v
    apply two_terms (dot A.z r) (dot A.t r)
    simpa only [pull, hz, ht, zero_pow (by decide : 2 ≠ 0), mul_zero, add_zero, zero_add] using pos r hr
  rcases lt_or_ge w.a 0 with a | a
  · have n := not_lt_of_ge a.le
    exact Or.inl ⟨a, hab.resolve_left n, hac.resolve_left n, had.resolve_left n⟩
  rcases lt_or_ge w.b 0 with b | b
  · have n := not_lt_of_ge b.le
    exact Or.inr <| Or.inl ⟨hab.resolve_right n, b, hbc.resolve_left n, hbd.resolve_left n⟩
  rcases lt_or_ge w.c 0 with c | c
  · have n := not_lt_of_ge c.le
    exact Or.inr <| Or.inr <| Or.inl
      ⟨hac.resolve_right n, hbc.resolve_right n, c, hcd.resolve_left n⟩
  rcases lt_or_ge w.d 0 with d | d
  · have n := not_lt_of_ge d.le
    exact Or.inr <| Or.inr <| Or.inr
      ⟨had.resolve_right n, hbd.resolve_right n, hcd.resolve_right n, d⟩
  have imp : 0 ≤ pull A w ⟨1, 0, 0, 0⟩ :=
    add_nonneg (add_nonneg (add_nonneg (mul_nonneg a (sq_nonneg _))
      (mul_nonneg b (sq_nonneg _))) (mul_nonneg c (sq_nonneg _))) (mul_nonneg d (sq_nonneg _))
  rw [L] at imp
  norm_num [eta] at imp

/-- Hauptsatz. Jede reelle 4×4-Matrix mit Lorentz-Kongruenz bei 16 erzwingt
bei übereinstimmenden sechs Uhrenmomenten ein positives Uhrenmoment. -/
theorem lorentz_common_clock_positive {s : Rows} {w : Seven} {A : Array4}
    (t : Triangle s) (m : Minors (D s).lo (H s).lo s.r16.lo)
    (h : SameClock s w) (L : Lorentz A w.lo) : 0 < Q s.r16 w :=
  common_clock_positive t m h (lorentz_signs L)

theorem no_lorentz_timelike {s : Rows} {w : Seven} {A : Array4}
    (t : Triangle s) (m : Minors (D s).lo (H s).lo s.r16.lo)
    (h : SameClock s w) (L : Lorentz A w.lo) (time : Q s.r16 w < 0) : False :=
  no_timelike_clock t m h (lorentz_signs L) time

end X6.Schicht
