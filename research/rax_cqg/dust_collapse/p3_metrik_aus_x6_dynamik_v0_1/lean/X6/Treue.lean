-- SPDX-License-Identifier: Apache-2.0
import X6.Positiv

/-!
# Eine Raumachse kann die Ordnung der späten Zeile nicht exakt darstellen
Das Zentrum 23 steht lokal für den Empfänger. Wir verwenden dieselben
59 Vergleiche und dieselben Zeitquader wie in der Positivkontrolle.
-/
namespace X6.Treue
open X6.Positiv
open X6.Positiv.Serie
noncomputable section

set_option maxHeartbeats 4000000
set_option maxRecDepth 6000
abbrev Field := ℕ → ℝ

def Edge (t z : Field) (i k : ℕ) : Prop :=
  |z i - z k| ≤ t k - t i

def Apart (t z : Field) (i k : ℕ) : Prop :=
  |t i - t k| < |z i - z k|

def RightOf (t z : Field) (i k : ℕ) : Prop :=
  |t i - t k| < z i - z k

def Faithful (t z : Field) : Prop :=
  (∀ i k, (i,k) ∈ edges → Edge t z i k) ∧
  (∀ i k, Supported i → Supported k → i ≠ k →
    (i,k) ∉ edges → (k,i) ∉ edges → Apart t z i k)

theorem flip {t z : Field} (f : Faithful t z) : Faithful t (fun i => -z i) := by
  constructor
  · intro i k h
    simpa only [Edge, neg_sub_neg, abs_sub_comm (z k)] using f.1 i k h
  · intro i k hi hk d u v
    simpa only [Apart, neg_sub_neg, abs_sub_comm (z k)] using f.2 i k hi hk d u v

theorem side {t z : Field} {i k : ℕ} (h : Apart t z i k) :
    RightOf t z i k ∨ RightOf t z k i := by
  unfold Apart at h
  unfold RightOf
  rw [abs_sub_comm (t k) (t i)]
  rcases lt_abs.mp h with h | h
  · exact Or.inl h
  · exact Or.inr (by linarith)

theorem adjacent {t z : Field} {i k : ℕ} (h : Edge t z i k) :
    ¬ RightOf t z i k ∧ ¬ RightOf t z k i := by
  unfold Edge at h
  unfold RightOf
  constructor
  · exact not_lt.mpr ((le_abs_self _).trans (h.trans (neg_le_abs (t i - t k) |>.trans' (by linarith))))
  · rw [abs_sub_comm (z i) (z k)] at h
    exact not_lt.mpr ((le_abs_self _).trans (h.trans (le_abs_self _)))

theorem rt {t z : Field} {i k l : ℕ} (hi : RightOf t z i k) (hk : RightOf t z k l) :
    RightOf t z i l := by
  unfold RightOf at *
  linarith only [hi,hk, abs_sub_le (t i) (t k) (t l)]

theorem orient {t z : Field} (f : Faithful t z) (r : RightOf t z 17 1)
    (sep : t 22 + t 1 < t 17 + t 20) :
    RightOf t z 17 19 ∧ RightOf t z 20 19 ∧ RightOf t z 22 15 ∧
    RightOf t z 15 4 ∧ RightOf t z 15 5 ∧ RightOf t z 15 6 := by
  have r20 : RightOf t z 20 1 := by
    rcases side (f.2 20 1 (by decide) (by decide) (by decide) (by decide) (by decide)) with h|h
    · exact h
    have a := abs_le.mp (f.1 17 22 (by decide))
    have b := abs_le.mp (f.1 20 22 (by decide))
    unfold RightOf at r h
    linarith only [sep,r,h,a.2,b.1,le_abs_self (t 17-t 1), neg_le_abs (t 1-t 20)]
  have r2 := (side (f.2 17 2 (by decide) (by decide) (by decide) (by decide) (by decide))).resolve_right
    (fun q => (adjacent (f.1 1 2 (by decide))).2 (rt q r))
  have r22 := (side (f.2 22 2 (by decide) (by decide) (by decide) (by decide) (by decide))).resolve_right
    (fun q => (adjacent (f.1 17 22 (by decide))).1 (rt r2 q))
  have left (i : ℕ) (a : (1,i) ∈ edges)
      (p : Apart t z 17 i) (q : Apart t z 21 i) (v : Apart t z 15 i) : RightOf t z 15 i := by
    have m := (side p).resolve_right (fun x => (adjacent (f.1 1 i a)).2 (rt x r))
    have n := (side q).resolve_right (fun x => (adjacent (f.1 17 21 (by decide))).1 (rt m x))
    exact (side v).resolve_right (fun x => (adjacent (f.1 15 21 (by decide))).2 (rt n x))
  refine ⟨?_,?_,?_,?_,?_,?_⟩
  · exact (side (f.2 17 19 (by decide) (by decide) (by decide) (by decide) (by decide))).resolve_right
      (fun q => (adjacent (f.1 1 19 (by decide))).2 (rt q r))
  · exact (side (f.2 20 19 (by decide) (by decide) (by decide) (by decide) (by decide))).resolve_right
      (fun q => (adjacent (f.1 1 19 (by decide))).2 (rt q r20))
  · exact (side (f.2 22 15 (by decide) (by decide) (by decide) (by decide) (by decide))).resolve_right
      (fun q => (adjacent (f.1 2 15 (by decide))).2 (rt q r22))
  all_goals
    apply left <;> first | decide | (apply f.2 <;> decide)

def U (z : Field) := (z 4 + z 5 + z 6) / 3
def mixed (t z : Field) := 19 * X6.Positiv.eval (fun i => (t 23 - t i) * z i)

/-- Nur Zeitunterschiede, die für die neun Eliminationsschritte gebraucht werden. -/
structure Cuts (t z : Field) : Prop where
  g3  : t 3 - t 4 ≤ U z - z 3
  g17 : t 19 - t 17 ≤ z 17 - z 19
  g20 : t 19 - t 20 ≤ z 20 - z 19
  g16 : t 16 - t 21 ≤ z 16 - z 21
  g19 : t 19 - t 21 ≤ z 19 - z 21
  g21 : t 22 - t 21 ≤ z 21 - z 22
  g22 : t 22 - t 15 ≤ z 22 - z 15
  g15 : t 4 - t 15 ≤ z 15 - U z
  g4  : t 4 - t 23 ≤ U z

theorem toCuts {t z : Field} (f : Faithful t z) (r : RightOf t z 17 1)
    (sep : t 22 + t 1 < t 17 + t 20)
    (e5 : t 5 = t 4) (e6 : t 6 = t 4) (origin : z 23 = 0) : Cuts t z := by
  obtain ⟨a,b,c,e,g,h⟩ := orient f r sep
  unfold RightOf at a b c e g h
  constructor
  · unfold U
    linarith only [e5,e6,(abs_le.mp (f.1 3 4 (by decide))).2,
      (abs_le.mp (f.1 3 5 (by decide))).2,(abs_le.mp (f.1 3 6 (by decide))).2]
  · linarith only [neg_le_abs (t 17 - t 19), a]
  · linarith only [neg_le_abs (t 20 - t 19), b]
  · linarith only [(abs_le.mp (f.1 16 21 (by decide))).1]
  · linarith only [(abs_le.mp (f.1 19 21 (by decide))).1]
  · linarith only [(abs_le.mp (f.1 22 21 (by decide))).2]
  · exact (le_abs_self _).trans c.le
  · unfold U
    linarith only [e5,e6,e,g,h,neg_le_abs (t 15 - t 4),neg_le_abs (t 15 - t 5),
      neg_le_abs (t 15 - t 6)]
  · unfold U
    linarith only [e5,e6,origin,(abs_le.mp (f.1 4 23 (by decide))).1,
      (abs_le.mp (f.1 5 23 (by decide))).1,(abs_le.mp (f.1 6 23 (by decide))).1]

def w3 (t : Field) := 8 * (t 23 - t 3)
def w17 (t : Field) := 16 * (t 23 - t 17)
def w20 (t : Field) := 16 * (t 23 - t 20)
def w16 (t : Field) := 16 * (t 23 - t 16)
def w19 (t : Field) := w17 t + w20 t - 9 * (t 23 - t 19)
def w21 (t : Field) := w16 t + w19 t + (t 23 - t 21)
def w22 (t : Field) := w21 t - 9 * (t 23 - t 22)
def w15 (t : Field) := w22 t - 8 * (t 23 - t 15)
def w4 (t : Field) := w15 t - w3 t + 3 * (t 23 - t 4)

theorem telescope (t z : Field) (e5 : t 5 = t 4) (e6 : t 6 = t 4) :
    mixed t z =
     w3 t * (U z - z 3) + w17 t * (z 17 - z 19) + w20 t * (z 20 - z 19)
     + w16 t * (z 16 - z 21) + w19 t * (z 19 - z 21) + w21 t * (z 21 - z 22)
     + w22 t * (z 22 - z 15) + w15 t * (z 15 - U z) + w4 t * U z := by
  unfold mixed X6.Positiv.eval w4 w15 w22 w21 w19 w16 w17 w20 w3 U
  simp only [e5, e6]
  ring

theorem lower_pos {w x l a : ℝ} (hw : l ≤ w) (hx : a ≤ x)
    (hl : 0 ≤ l) (ha : 0 ≤ a) : l * a ≤ w * x :=
  mul_le_mul hw hx ha (hl.trans hw)

theorem lower_neg {w x u a : ℝ} (hw : w ≤ u) (hx : a ≤ x)
    (hl : 0 ≤ w) (ha : a ≤ 0) : u * a ≤ w * x :=
  (mul_le_mul_of_nonpos_right hw ha).trans (mul_le_mul_of_nonneg_left hx hl)

theorem lowerH {t z : Field} (ht : InBox H t) (hc : Cuts t z)
    (e5 : t 5 = t 4) (e6 : t 6 = t 4) : 40 < mixed t z := by
  rw [telescope t z e5 e6]
  obtain ⟨l3, u3⟩ := ht 3 (by decide)
  obtain ⟨l4, u4⟩ := ht 4 (by decide)
  obtain ⟨l15, u15⟩ := ht 15 (by decide)
  obtain ⟨l16, u16⟩ := ht 16 (by decide)
  obtain ⟨l17, u17⟩ := ht 17 (by decide)
  obtain ⟨l19, u19⟩ := ht 19 (by decide)
  obtain ⟨l20, u20⟩ := ht 20 (by decide)
  obtain ⟨l21, u21⟩ := ht 21 (by decide)
  obtain ⟨l22, u22⟩ := ht 22 (by decide)
  obtain ⟨l23, u23⟩ := ht 23 (by decide)
  clear ht
  norm_num [window] at l3 u3 l4 u4 l15 u15 l16 u16 l17 u17 l19 u19 l20 u20 l21 u21 l22 u22 l23 u23
  have a3 : (-705854368204/1000000000000 : ℝ) ≤ t 3 - t 4 := by linarith only [l3, u4]
  have b3 : (26155917795768/1000000000000 : ℝ) ≤ w3 t := by
    simp only [w3]
    linarith only [l23, u23, l3, u3]
  have c3 : w3 t ≤ (26392353162976/1000000000000 : ℝ) := by
    simp only [w3]
    linarith only [l23, u23, l3, u3]
  have h3 := lower_neg c3 (a3.trans hc.g3) (by linarith only [b3]) (by norm_num)
  have a17 : (124283103165/1000000000000 : ℝ) ≤ t 19 - t 17 := by linarith only [l19, u17]
  have b17 : (25015835591520/1000000000000 : ℝ) ≤ w17 t := by
    simp only [w17]
    linarith only [l23, u23, l17, u17]
  have h17 := lower_pos b17 (a17.trans hc.g17) (by norm_num) (by norm_num)
  have a20 : (124283103165/1000000000000 : ℝ) ≤ t 19 - t 20 := by linarith only [l19, u20]
  have b20 : (25015835591520/1000000000000 : ℝ) ≤ w20 t := by
    simp only [w20]
    linarith only [l23, u23, l20, u20]
  have h20 := lower_pos b20 (a20.trans hc.g20) (by norm_num) (by norm_num)
  have a16 : (-1227511909982/1000000000000 : ℝ) ≤ t 16 - t 21 := by linarith only [l16, u21]
  have b16 : (39011684709152/1000000000000 : ℝ) ≤ w16 t := by
    simp only [w16]
    linarith only [l23, u23, l16, u16]
  have c16 : w16 t ≤ (39428856225008/1000000000000 : ℝ) := by
    simp only [w16]
    linarith only [l23, u23, l16, u16]
  have h16 := lower_neg c16 (a16.trans hc.g16) (by linarith only [b16]) (by norm_num)
  have a19 : (-227969438125/1000000000000 : ℝ) ≤ t 19 - t 21 := by linarith only [l19, u21]
  have b19 : (37078811591295/1000000000000 : ℝ) ≤ w19 t := by
    simp only [w19, w20, w17]
    linarith only [l23, u23, l19, u19, l17, u17, l20, u20]
  have c19 : w19 t ≤ (37679472209592/1000000000000 : ℝ) := by
    simp only [w19, w20, w17]
    linarith only [l23, u23, l19, u19, l17, u17, l20, u20]
  have h19 := lower_neg c19 (a19.trans hc.g19) (by linarith only [b19]) (by norm_num)
  have a21 : (-93711053082/1000000000000 : ℝ) ≤ t 22 - t 21 := by linarith only [l22, u21]
  have b21 : (77301733483627/1000000000000 : ℝ) ≤ w21 t := by
    simp only [w21, w19, w16, w20, w17]
    linarith only [l23, u23, l21, u21, l16, u16, l19, u19, l17, u17, l20, u20]
  have c21 : w21 t ≤ (78346168865142/1000000000000 : ℝ) := by
    simp only [w21, w19, w16, w20, w17]
    linarith only [l23, u23, l21, u21, l16, u16, l19, u19, l17, u17, l20, u20]
  have h21 := lower_neg c21 (a21.trans hc.g21) (by linarith only [b21]) (by norm_num)
  have a22 : (2133526229419/1000000000000 : ℝ) ≤ t 22 - t 15 := by linarith only [l22, u15]
  have b22 : (65557199357269/1000000000000 : ℝ) ≤ w22 t := by
    simp only [w22, w21, w19, w16, w20, w17]
    linarith only [l23, u23, l22, u22, l21, u21, l16, u16, l19, u19, l17, u17, l20, u20]
  have h22 := lower_pos b22 (a22.trans hc.g22) (by norm_num) (by norm_num)
  have a15 : (866835083738/1000000000000 : ℝ) ≤ t 4 - t 15 := by linarith only [l4, u15]
  have b15 : (38049159491181/1000000000000 : ℝ) ≤ w15 t := by
    simp only [w15, w22, w21, w19, w16, w20, w17]
    linarith only [l23, u23, l15, u15, l22, u22, l21, u21, l16, u16, l19, u19, l17, u17, l20, u20]
  have h15 := lower_pos b15 (a15.trans hc.g15) (by norm_num) (by norm_num)
  have a4 : (-2597193802844/1000000000000 : ℝ) ≤ t 4 - t 23 := by linarith only [l4, u23]
  have b4 : (19564147764214/1000000000000 : ℝ) ≤ w4 t := by
    simp only [w4, w15, w22, w21, w19, w20, w17, w16, w3]
    linarith only [l23, u23, l4, u4, l15, u15, l22, u22, l21, u21, l16, u16, l19, u19, l17, u17, l20, u20, l3, u3]
  have c4 : w4 t ≤ (20097705403538/1000000000000 : ℝ) := by
    simp only [w4, w15, w22, w21, w19, w20, w17, w16, w3]
    linarith only [l23, u23, l4, u4, l15, u15, l22, u22, l21, u21, l16, u16, l19, u19, l17, u17, l20, u20, l3, u3]
  have h4 := lower_neg c4 (a4.trans hc.g4) (by linarith only [b4]) (by norm_num)
  linarith only [h3, h17, h20, h16, h19, h21, h22, h15, h4]

theorem lowerG {t z : Field} (ht : InBox G t) (hc : Cuts t z)
    (e5 : t 5 = t 4) (e6 : t 6 = t 4) : 46 < mixed t z := by
  rw [telescope t z e5 e6]
  obtain ⟨l3, u3⟩ := ht 3 (by decide)
  obtain ⟨l4, u4⟩ := ht 4 (by decide)
  obtain ⟨l15, u15⟩ := ht 15 (by decide)
  obtain ⟨l16, u16⟩ := ht 16 (by decide)
  obtain ⟨l17, u17⟩ := ht 17 (by decide)
  obtain ⟨l19, u19⟩ := ht 19 (by decide)
  obtain ⟨l20, u20⟩ := ht 20 (by decide)
  obtain ⟨l21, u21⟩ := ht 21 (by decide)
  obtain ⟨l22, u22⟩ := ht 22 (by decide)
  obtain ⟨l23, u23⟩ := ht 23 (by decide)
  clear ht
  norm_num [window] at l3 u3 l4 u4 l15 u15 l16 u16 l17 u17 l19 u19 l20 u20 l21 u21 l22 u22 l23 u23
  have a3 : (-705292065347/1000000000000 : ℝ) ≤ t 3 - t 4 := by linarith only [l3, u4]
  have b3 : (25741331671896/1000000000000 : ℝ) ≤ w3 t := by
    simp only [w3]
    linarith only [l23, u23, l3, u3]
  have c3 : w3 t ≤ (25855507851176/1000000000000 : ℝ) := by
    simp only [w3]
    linarith only [l23, u23, l3, u3]
  have h3 := lower_neg c3 (a3.trans hc.g3) (by linarith only [b3]) (by norm_num)
  have a17 : (153511891156/1000000000000 : ℝ) ≤ t 19 - t 17 := by linarith only [l19, u17]
  have b17 : (24645004942288/1000000000000 : ℝ) ≤ w17 t := by
    simp only [w17]
    linarith only [l23, u23, l17, u17]
  have h17 := lower_pos b17 (a17.trans hc.g17) (by norm_num) (by norm_num)
  have a20 : (153511891156/1000000000000 : ℝ) ≤ t 19 - t 20 := by linarith only [l19, u20]
  have b20 : (24645004942288/1000000000000 : ℝ) ≤ w20 t := by
    simp only [w20]
    linarith only [l23, u23, l20, u20]
  have h20 := lower_pos b20 (a20.trans hc.g20) (by norm_num) (by norm_num)
  have a16 : (-1203270925398/1000000000000 : ℝ) ≤ t 16 - t 21 := by linarith only [l16, u21]
  have b16 : (38185885128304/1000000000000 : ℝ) ≤ w16 t := by
    simp only [w16]
    linarith only [l23, u23, l16, u16]
  have c16 : w16 t ≤ (38351793883424/1000000000000 : ℝ) := by
    simp only [w16]
    linarith only [l23, u23, l16, u16]
  have h16 := lower_neg c16 (a16.trans hc.g16) (by linarith only [b16]) (by norm_num)
  have a19 : (-203356747831/1000000000000 : ℝ) ≤ t 19 - t 21 := by linarith only [l19, u21]
  have b19 : (36808801624943/1000000000000 : ℝ) ≤ w19 t := by
    simp only [w19, w20, w17]
    linarith only [l23, u23, l19, u19, l17, u17, l20, u20]
  have c19 : w19 t ≤ (37047478566543/1000000000000 : ℝ) := by
    simp only [w19, w20, w17]
    linarith only [l23, u23, l19, u19, l17, u17, l20, u20]
  have h19 := lower_neg c19 (a19.trans hc.g19) (by linarith only [b19]) (by norm_num)
  have a21 : (-94122141669/1000000000000 : ℝ) ≤ t 22 - t 21 := by linarith only [l22, u21]
  have b21 : (76178130923153/1000000000000 : ℝ) ≤ w21 t := by
    simp only [w21, w19, w16, w20, w17]
    linarith only [l23, u23, l21, u21, l16, u16, l19, u19, l17, u17, l20, u20]
  have c21 : w21 t ≤ (76593210793732/1000000000000 : ℝ) := by
    simp only [w21, w19, w16, w20, w17]
    linarith only [l23, u23, l21, u21, l16, u16, l19, u19, l17, u17, l20, u20]
  have h21 := lower_neg c21 (a21.trans hc.g21) (by linarith only [b21]) (by norm_num)
  have a22 : (2109097286388/1000000000000 : ℝ) ≤ t 22 - t 15 := by linarith only [l22, u15]
  have b22 : (64680034118978/1000000000000 : ℝ) ≤ w22 t := by
    simp only [w22, w21, w19, w16, w20, w17]
    linarith only [l23, u23, l22, u22, l21, u21, l16, u16, l19, u19, l17, u17, l20, u20]
  have h22 := lower_pos b22 (a22.trans hc.g22) (by norm_num) (by norm_num)
  have a15 : (867407455143/1000000000000 : ℝ) ≤ t 4 - t 15 := by linarith only [l4, u15]
  have b15 : (37586679558890/1000000000000 : ℝ) ≤ w15 t := by
    simp only [w15, w22, w21, w19, w16, w20, w17]
    linarith only [l23, u23, l15, u15, l22, u22, l21, u21, l16, u16, l19, u19, l17, u17, l20, u20]
  have h15 := lower_pos b15 (a15.trans hc.g15) (by norm_num) (by norm_num)
  have a4 : (-2529528165230/1000000000000 : ℝ) ≤ t 4 - t 23 := by linarith only [l4, u23]
  have b4 : (19362471067914/1000000000000 : ℝ) ≤ w4 t := by
    simp only [w4, w15, w22, w21, w19, w20, w17, w16, w3]
    linarith only [l23, u23, l4, u4, l15, u15, l22, u22, l21, u21, l16, u16, l19, u19, l17, u17, l20, u20, l3, u3]
  have c4 : w4 t ≤ (19593534219144/1000000000000 : ℝ) := by
    simp only [w4, w15, w22, w21, w19, w20, w17, w16, w3]
    linarith only [l23, u23, l4, u4, l15, u15, l22, u22, l21, u21, l16, u16, l19, u19, l17, u17, l20, u20, l3, u3]
  have h4 := lower_neg c4 (a4.trans hc.g4) (by linarith only [b4]) (by norm_num)
  linarith only [h3, h17, h20, h16, h19, h21, h22, h15, h4]

theorem room {g : Serie} {t : Field} (ht : InBox g t) :
    t 22 + t 1 < t 17 + t 20 := by
  have a := (ht 22 (by decide)).2
  have b := (ht 1 (by decide)).2
  have c := (ht 17 (by decide)).1
  have d := (ht 20 (by decide)).1
  cases g <;> norm_num [window] at a b c d <;> linarith only [a,b,c,d]

/-- F-Gleichung an den Stellen 4,5,6. -/
def F4 (t : Field) (i : ℕ) :=
  19 - 8 * (t i - t 0)^2 + 16 * (t i - t 1)^2 -
  9 * (t i - t 2)^2 + (t i - t 3)^2

theorem equal_clocks {g : Serie} {t : Field} (ht : InBox g t)
    (i : ℕ) (hi : F4 t i = 0) (h4 : F4 t 4 = 0) : t i = t 4 := by
  have a := (ht 0 (by decide)).2
  have b := (ht 1 (by decide)).1
  have c := (ht 2 (by decide)).2
  have d := (ht 3 (by decide)).1
  have hl : 0 < -8 * t 0 + 16 * t 1 - 9 * t 2 + t 3 := by
    cases g <;> norm_num [window] at a b c d <;> linarith only [a,b,c,d]
  have he : (t i - t 4)*(-8 * t 0 + 16 * t 1 - 9 * t 2 + t 3) = 0 := by
    unfold F4 at *
    linarith only [hi,h4]
  exact sub_eq_zero.mp ((mul_eq_zero.mp he).resolve_right hl.ne')

theorem oriented_bound {g : Serie} {t z : Field} (ht : InBox g t)
    (f : Faithful t z) (r : RightOf t z 17 1)
    (e5 : t 5 = t 4) (e6 : t 6 = t 4) (origin : z 23 = 0) :
    40 < mixed t z := by
  have hc := toCuts f r (room ht) e5 e6 origin
  cases g with
  | H => exact lowerH ht hc e5 e6
  | G => exact lt_trans (by norm_num : (40 : ℝ) < 46) (lowerG ht hc e5 e6)

/-- Keine räumliche Achse mit verschwindendem Mischterm bewahrt beide
Richtungen der kausalen Ordnungsäquivalenz. -/
theorem no_faithful_axis {g : Serie} {t z : Field} (ht : InBox g t)
    (h4 : F4 t 4 = 0) (h5 : F4 t 5 = 0) (h6 : F4 t 6 = 0)
    (origin : z 23 = 0) (mix : mixed t z = 0) : ¬ Faithful t z := by
  intro f
  have e5 := equal_clocks ht 5 h5 h4
  have e6 := equal_clocks ht 6 h6 h4
  rcases side (f.2 17 1 (by decide) (by decide) (by decide) (by decide) (by decide)) with r | r
  · linarith only [oriented_bound ht f r e5 e6 origin,mix]
  · have r' : RightOf t (fun i => -z i) 17 1 := by
      unfold RightOf at *
      simpa only [abs_sub_comm (t 17) (t 1),neg_sub_neg] using r
    have neg : mixed t (fun i => -z i) = -mixed t z := by
      unfold mixed X6.Positiv.eval
      ring
    linarith only [oriented_bound ht (flip f) r' e5 e6 (by simp [origin]),neg,mix]

end
end X6.Treue
