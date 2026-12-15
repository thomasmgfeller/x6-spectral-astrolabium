-- SPDX-License-Identifier: Apache-2.0
import X6Rand.Variation

/-!
# Aktive lokale Kontrolle aus vier Wirkungswerten

Die beiden Uhren werden bei festen übrigen Feldern einzeln und zusammen
verstellt. Der Leser erhält nur die Wirkungswerte. Die Gewichte erscheinen
erst in der Herleitung seiner Vorhersage. Die Probe ist partiell und statisch.
Die Auslese liefert weder eine retardierte Antwort noch eine Masseneichung.
-/
namespace X6Mess.Puls
open X6Rand.Variation
noncomputable section
variable {ι : Type*} [DecidableEq ι] (V : Finset ι) (c : ι → ι → ℝ)
variable (t w : ι → ℝ) {i j : ι}

def kick (t : ι → ℝ) (i : ι) (h : ℝ) : ι → ℝ :=
  shift (fun k => k = i) t h

theorem commute (a b : ℝ) (i j : ι) :
    kick (kick t j b) i a = kick (kick t i a) j b := by
  funext k
  unfold kick shift
  ring

/-- Die gemischte Antwort ist symmetrisch, selbst bei gerichtetem c. -/
theorem increment (hj : j ∈ V) (ne : i ≠ j) (h : ℝ) :
    J V c (kick t j h) w i - J V c t w i = h * (c i j * w j + c j i * w i) := by
  unfold J
  rw [sub_sub_sub_comm, ← Finset.sum_sub_distrib, ← Finset.sum_sub_distrib]
  rw [Finset.sum_eq_single_of_mem j hj (fun k _ hk => by simp [flow,kick,shift,mark,ne,hk])]
  rw [Finset.sum_eq_single_of_mem j hj (fun k _ hk => by simp [flow,kick,shift,mark,ne,hk])]
  simp [flow,kick,shift,mark,ne]
  ring

theorem reaction_derivative (hj : j ∈ V) (ne : i ≠ j) (h : ℝ) :
    HasDerivAt (fun z => J V c (kick t j z) w i) (c i j * w j + c j i * w i) h := by
  have e (z : ℝ) := sub_eq_iff_eq_add.mp (increment V c t w hj ne z)
  simp only [e]
  simpa using (((hasDerivAt_id' h).mul_const (c i j * w j + c j i * w i)).add_const
    (J V c t w i))

theorem one_pulse (hi : i ∈ V) (a : ℝ) :
    I V c (kick t i a) w - I V c t w =
      a * J V c t w i - a^2 / 2 * stiffness V c (fun k => k = i) w := by
  have cut : across V c (fun k => k = i) t w = J V c t w i := by
    rw [← cut_balance, Finset.sum_filter]
    simp [hi]
  rw [kick,finite_shift,cut]
  ring

def rectangle (U : (ι → ℝ) → ℝ) (t : ι → ℝ) (i j : ι) (a b : ℝ) : ℝ :=
  U (kick (kick t j b) i a) - U (kick t j b) - (U (kick t i a) - U t)

theorem four_values (hi : i ∈ V) (hj : j ∈ V) (ne : i ≠ j) (a b : ℝ) :
    rectangle (fun z => I V c z w) t i j a b = a*b*(c i j * w j + c j i * w i) := by
  unfold rectangle
  rw [one_pulse V c (kick t j b) w hi, one_pulse V c t w hi]
  rw [sub_eq_iff_eq_add.mp (increment V c t w hj ne b)]
  ring

/-- Jeder Zusatz, der die zweite Uhr nicht sieht, hebt sich auf. -/
def Blind (E : (ι → ℝ) → ℝ) (j : ι) : Prop := ∀ z b, E (kick z j b) = E z

theorem with_control {E : (ι → ℝ) → ℝ} (he : Blind E j)
    (hi : i ∈ V) (hj : j ∈ V) (ne : i ≠ j) (a b s : ℝ) :
    rectangle (fun z => s * I V c z w + E z) t i j a b =
      s * a*b*(c i j * w j + c j i * w i) := by
  have e := four_values V c t w hi hj ne a b
  simp only [rectangle] at e ⊢
  have q : E (kick (kick t j b) i a) = E (kick t i a) := by rw [commute,he]
  rw [q,he t b]
  rw [sub_eq_iff_eq_add.mp (sub_eq_iff_eq_add.mp e)]
  ring

/-- Zentrierte Vierpunktmessung mit Ausschlägen ±h an jeder der zwei Uhren. -/
def pulse (U : (ι → ℝ) → ℝ) (t : ι → ℝ) (i j : ι) (h : ℝ) : ℝ :=
  rectangle U (kick (kick t i (-h)) j (-h)) i j (2*h) (2*h)

theorem centred (U : (ι → ℝ) → ℝ) (i j : ι) (h : ℝ) :
    pulse U t i j h =
    U (kick (kick t i h) j h) - U (kick (kick t i (-h)) j h) -
      (U (kick (kick t i h) j (-h)) - U (kick (kick t i (-h)) j (-h))) := by
  have step (z : ι → ℝ) (k : ι) : kick (kick z k (-h)) k (2*h) = kick z k h := by
    funext a
    unfold kick shift
    ring
  unfold pulse rectangle
  rw [step, commute _ (2*h) h i j, commute _ (2*h) (-h) i j, step]

theorem link_pulse {E : (ι → ℝ) → ℝ} (he : Blind E j)
    (hi : i ∈ V) (hj : j ∈ V) (ne : i ≠ j) (fwd : c i j = 1) (back : c j i = 0)
    (s h : ℝ) :
    pulse (fun z => s * I V c z w + E z) t i j h = (4*s*h^2) * w j := by
  unfold pulse
  rw [with_control V c _ w he hi hj ne,fwd,back]
  ring
def contrast (a b : ℝ) : ℝ := (a-b)/(a+b)

/-- Der Leser hat als Eingabe eine Wirkungsauswertung, Uhrdaten und
eine gemeinsame Amplitude. Die Gewichte sind kein Eingabeargument. -/
def readout (U : (ℕ → ℝ) → ℝ) (t : ℕ → ℝ) (h : ℝ) : ℝ :=
  contrast (pulse U t 7 8 h) (pulse U t 8 9 h)

theorem scale_free {a b k : ℝ} (hk : k ≠ 0) (hab : a+b ≠ 0) :
    contrast (k*a) (k*b) = contrast a b := by
  have h : k*a+k*b ≠ 0 := by rw [← mul_add]; exact mul_ne_zero hk hab
  unfold contrast
  rw [div_eq_div_iff h hab]
  ring

/-- Die Annahmen zu den zwei gerichteten Links sind in N25 und N26
separat anhand der Vorgängermasken zu kontrollieren. -/
theorem calibrated {n : ℕ} {d : ℕ → ℕ → ℝ} {z p : ℕ → ℝ} {s h : ℝ}
    (hn : 9 < n) (c78 : d 7 8 = 1) (c87 : d 8 7 = 0)
    (c89 : d 8 9 = 1) (c98 : d 9 8 = 0)
    {E : (ℕ → ℝ) → ℝ} (e8 : Blind E 8) (e9 : Blind E 9)
    (hs : s ≠ 0) (hh : h ≠ 0) (hp : p 8 + p 9 ≠ 0) :
    readout (fun u => s * I (Finset.range n) d u p + E u) z h =
      (p 8 - p 9)/(p 8 + p 9) := by
  have m7 : 7 ∈ Finset.range n := Finset.mem_range.mpr (by omega)
  have m8 : 8 ∈ Finset.range n := Finset.mem_range.mpr (by omega)
  have m9 := Finset.mem_range.mpr hn
  unfold readout
  rw [link_pulse _ d z p e8 m7 m8 (by decide) c78 c87,
    link_pulse _ d z p e9 m8 m9 (by decide) c89 c98]
  exact scale_free (mul_ne_zero (mul_ne_zero (by norm_num) hs) (pow_ne_zero 2 hh)) hp

/-- Die Steller bei 3, 7 und Z sowie ein konstanter Beitrag können alle
in f zusammengefasst werden. Auch nach Einsetzen des Hilfswerts r hängt
dieser Term nur von den sechs angegebenen Zeiten ab. -/
def controls (f : ℝ → ℝ → ℝ → ℝ → ℝ → ℝ → ℝ) (z : ℕ → ℝ) : ℝ :=
  f (z 3) (z 7) (z 15) (z 17) (z 20) (z 22)

theorem blind_controls (f : ℝ → ℝ → ℝ → ℝ → ℝ → ℝ → ℝ) :
    Blind (controls f) 8 ∧ Blind (controls f) 9 := by
  constructor <;> intro z h <;> norm_num [controls,kick,shift,mark]

theorem exchange (x y δ : ℝ) :
    contrast (x+δ) (y-δ) - contrast x y = (2*δ)/(x+y) := by
  unfold contrast
  rw [show x+δ+(y-δ)=x+y by ring,← sub_div]
  congr 1
  ring

theorem orientation {x y δ : ℝ} (hs : 0 < x+y) :
    contrast x y < contrast (x+δ) (y-δ) ↔ 0 < δ := by
  rw [← sub_pos,exchange,lt_div_iff₀ hs]
  constructor <;> intro h <;> linarith only [h]

/-- Ein additiver Fehler von höchstens ε je Wirkungswert lässt
pro Vierpunktmessung höchstens 4 ε Unsicherheit. -/
theorem pulse_error (U U' : (ι → ℝ) → ℝ) (i j : ι) (h ε : ℝ)
    (herr : ∀ z, |U' z - U z| ≤ ε) :
    |pulse U' t i j h - pulse U t i j h| ≤ 4 * ε := by
  let z := kick (kick t i (-h)) j (-h)
  have a := abs_le.mp (herr (kick (kick z j (2*h)) i (2*h)))
  have b := abs_le.mp (herr (kick z j (2*h)))
  have g := abs_le.mp (herr (kick z i (2*h)))
  have d := abs_le.mp (herr z)
  unfold pulse rectangle
  unfold z at a b g d
  rw [abs_le]
  constructor <;> linarith only [a.1,a.2,b.1,b.2,g.1,g.2,d.1,d.2]

/-- Die Fehlerschranke verwendet die messbare Summe A+B. Die
gemeinsame Verstärkung k muss nicht bekannt sein. Unter positiver
Verstärkung ist die positive Orientierung der Summe prüfbar. -/
theorem noise {A B k x y ε : ℝ} (hx : 0 ≤ x) (hy : 0 ≤ y) (hs : 0 < x+y)
    (ha : 0 < A+B) (e : |A - k*x| ≤ ε) (f : |B - k*y| ≤ ε) :
    |contrast A B - contrast x y| ≤ 2*ε/(A+B) := by
  have h : |(A-B)*(x+y) - (A+B)*(x-y)| ≤ 2*ε*(x+y) := by
    rw [show (A-B)*(x+y) - (A+B)*(x-y) =
        2*((A-k*x)*y - (B-k*y)*x) by ring,abs_mul,abs_of_pos (by norm_num : (0:ℝ)<2)]
    have g := abs_sub ((A-k*x)*y) ((B-k*y)*x)
    rw [abs_mul,abs_mul,abs_of_nonneg hx,abs_of_nonneg hy] at g
    linarith only [g,mul_le_mul_of_nonneg_right e hy,mul_le_mul_of_nonneg_right f hx]
  unfold contrast
  rw [div_sub_div _ _ ha.ne' hs.ne',abs_div,abs_of_pos (mul_pos ha hs),
      div_le_div_iff₀ (mul_pos ha hs) ha]
  exact (mul_le_mul_of_nonneg_right h ha.le).trans (le_of_eq (by ring))

/-- Zwei Messungen unterscheiden bei Gewichtstausch die Richtung,
wenn die Summe beider Fehlergrenzen kleiner als das Kontrastsignal ist. -/
theorem distinguish {x y δ u₀ u₁ e₀ e₁ : ℝ}
    (h₀ : |u₀ - contrast x y| ≤ e₀)
    (h₁ : |u₁ - contrast (x+δ) (y-δ)| ≤ e₁)
    (margin : e₀ + e₁ < 2*δ/(x+y)) :
    u₀ < u₁ := by
  rw [← exchange] at margin
  linarith only [(abs_le.mp h₀).2, (abs_le.mp h₁).1,margin]

end
end X6Mess.Puls
