-- SPDX-License-Identifier: Apache-2.0
import Mathlib.Data.Real.Basic
import Mathlib.Data.Fin.VecNotation
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

/-!
# Inversion des Nebenasts ohne Eingabe der Ereigniszahl

Alle Zeitpunkte sind relativ zu t₇. Eine Zeile erhält den Alterswert dᵢ
und beide möglichen Koeffizienten der letzten Spalte. Das rechte Glied
enthält nur die Restreaktion nach Abzug der Hauptkette sowie bekannte
Koeffizienten. Die Datenprüfung muss die tatsächlichen Spalten und die
angenommene Bilanz der sieben Zeilen mit den beiden Ordnungen abgleichen.
-/
namespace X6Prognose.Zweig
noncomputable section

structure Ages where
  d3 : ℝ
  d4 : ℝ
  d15 : ℝ
  d16 : ℝ
  d17 : ℝ
  d19 : ℝ
  d22 : ℝ

structure Row where
  d : ℝ
  c21 : ℝ
  c23 : ℝ
  β25 : ℝ
  β26 : ℝ

/-- Reihenfolge 3, 4, 15, 16, 17, 19, 22. An 22 ist 20225/256 die
ursprüngliche Eins zuzüglich der übernommenen Korrektur 19969/256. -/
def rows (d : Ages) : Fin 7 → Row :=
  ![⟨d.d3,0,-8,0,0⟩, ⟨d.d4,0,1,-9,16⟩, ⟨d.d15,16,-8,0,0⟩,
    ⟨d.d16,-9,16,-8,0⟩, ⟨d.d17,-9,16,-8,0⟩,
    ⟨d.d19,1,-9,16,-8⟩, ⟨d.d22,20225/256,-9,16,-8⟩]

/-- W23 und X23 sind Summen über die Eltern von T. -/
structure Code where
  X21 : ℝ
  w21 : ℝ
  X23 : ℝ
  W23 : ℝ
  z25 : ℝ
  z26 : ℝ
  h : ℝ

def linear (r : Row) (v : Code) : ℝ :=
  r.c21*(v.X21+r.d*v.w21) + r.c23*(v.X23+r.d*v.W23) +
    r.β25*v.z25 + r.β26*v.z26 + (r.β25-r.β26)*r.d*v.h

def matrix (d : Ages) (v : Code) (i : Fin 7) := linear (rows d i) v

def rhs (d : Ages) (H : ℝ) (u : Fin 7 → ℝ) (i : Fin 7) :=
  u i - (rows d i).β26 * H * (rows d i).d

def combine (a b : ℝ) (v w : Code) : Code :=
  ⟨a*v.X21+b*w.X21, a*v.w21+b*w.w21, a*v.X23+b*w.X23, a*v.W23+b*w.W23,
   a*v.z25+b*w.z25, a*v.z26+b*w.z26, a*v.h+b*w.h⟩

theorem linearity (d : Ages) (a b : ℝ) (v w : Code) (i : Fin 7) :
    matrix d (combine a b v w) i = a*matrix d v i + b*matrix d w i := by
  unfold matrix linear combine
  dsimp only
  ring

/-- `single` ist ausschliesslich im Vorwärtsmodell bekannt. -/
structure State where
  single : Bool
  X21 : ℝ
  w21 : ℝ
  X23 : ℝ
  W23 : ℝ
  tT : ℝ

def encode (H : ℝ) (x : State) : Code :=
  let h := if x.single then H else 0
  ⟨x.X21,x.w21,x.X23,x.W23,h*x.tT,(H-h)*x.tT,h⟩

def signal (r : Row) (H : ℝ) (x : State) : ℝ :=
  r.c21*(x.X21+r.d*x.w21) + r.c23*(x.X23+r.d*x.W23) +
    (if x.single then r.β25 else r.β26) * H * (x.tT+r.d)

theorem encoding (r : Row) (H : ℝ) (x : State) :
    linear r (encode H x) = signal r H x - r.β26*H*r.d := by
  unfold linear encode signal
  dsimp only
  split <;> ring

variable {d : Ages} {H : ℝ} {u : Fin 7 → ℝ} {x : State} {v : Code}

def Matches (d : Ages) (H : ℝ) (u : Fin 7 → ℝ) (x : State) : Prop :=
  ∀ i, u i = signal (rows d i) H x

theorem system (h : Matches d H u x) : matrix d (encode H x) = rhs d H u := by
  funext i
  rw [matrix,encoding,rhs,h i]

/-- Die Zuordnung geschieht durch die Schwelle 1/2. -/
def decode (H : ℝ) (v : Code) : State :=
  ⟨decide (1/2 < v.h/H),v.X21,v.w21,v.X23,v.W23,(v.z25+v.z26)/H⟩

theorem terminal_time (hH : 0 < H) (a : State) :
    ((encode H a).z25 + (encode H a).z26)/H = a.tT := by
  rw [div_eq_iff hH.ne']
  simp only [encode]
  ring

theorem classifies (hH : 0 < H) (hd : |v.h-(encode H x).h| < H/2) :
    (decode H v).single = x.single := by
  change decide (1/2 < v.h/H) = x.single
  obtain ⟨h1,h2⟩ := abs_lt.mp hd
  cases hh : x.single
  · simp only [encode,hh,Bool.false_eq_true,if_false] at h2
    rw [decide_eq_false_iff_not, not_lt, div_le_iff₀ hH]
    linarith only [h2]
  · simp only [encode,hh,if_true] at h1
    rw [decide_eq_true_eq, lt_div_iff₀ hH]
    linarith only [h1]

def reader (d : Ages) (H : ℝ) (u : Fin 7 → ℝ)
    (inverse : (Fin 7 → ℝ) → Code) := decode H (inverse (rhs d H u))

/-- Die vier Koeffizienten des verbleibenden Zweiersystems nach Elimination
von X21, X23, z25, z26 und h. -/
def A (d : Ages) := 450*d.d4 + 382*d.d15 - 832*d.d19
def B (d : Ages) := -273*d.d3 - 784*d.d4 - 191*d.d15 + 1248*d.d19
def C (d : Ages) := 7200*d.d4 - 33826*d.d15 + 26626*d.d22
def D (d : Ages) := -24337*d.d3 - 12544*d.d4 + 16913*d.d15 + 19968*d.d22

def Regular (d : Ages) : Prop := d.d16 ≠ d.d17 ∧ A d * D d - B d * C d ≠ 0

def empty : Code := ⟨0,0,0,0,0,0,0⟩

theorem kernel (hr : Regular d) (h : ∀ i, matrix d v i = 0) : v = empty := by
  have a := h 0
  have b := h 1
  have c := h 2
  have f := h 3
  have g := h 4
  have j := h 5
  have l := h 6
  simp [matrix,linear,rows] at a b c f g j l
  have hdiff : (d.d16-d.d17)*(-9*v.w21+16*v.W23-8*v.h) = 0 := by
    linarith only [f,g]
  have hh : v.h = (-9*v.w21+16*v.W23)/8 := by
    linarith only [(mul_eq_zero.mp hdiff).resolve_left (sub_ne_zero.mpr hr.1)]
  have hy : v.X23 = -d.d3*v.W23 := by linarith only [a]
  have hx : v.X21 = -d.d15*v.w21 + (d.d15-d.d3)*v.W23/2 := by
    linarith only [c,hy]
  have hz : v.z25 = (-9*v.X21+16*v.X23)/8 := by
    rw [hh] at f
    linarith only [f]
  have hw : v.z26 = (-v.X23-d.d4*v.W23+9*v.z25+25*d.d4*v.h)/16 := by
    linarith only [b]
  rw [hw,hz,hx,hy,hh] at j l
  have left : A d*v.w21+B d*v.W23 = 0 := by
    unfold A B
    linarith only [j]
  have right : C d*v.w21+D d*v.W23 = 0 := by
    unfold C D
    linarith only [l]
  have w21 : v.w21 = 0 := by
    apply (mul_eq_zero.mp (show (A d*D d-B d*C d)*v.w21 = 0 from ?_)).resolve_left hr.2
    linarith only [congrArg (fun t => D d*t) left,congrArg (fun t => B d*t) right]
  have w23 : v.W23 = 0 := by
    apply (mul_eq_zero.mp (show (A d*D d-B d*C d)*v.W23 = 0 from ?_)).resolve_left hr.2
    linarith only [congrArg (fun t => A d*t) right,congrArg (fun t => C d*t) left]
  have e21 : v.X21 = 0 := by simp [hx,w21,w23]
  have e23 : v.X23 = 0 := by simp [hy,w23]
  have eh : v.h = 0 := by simp [hh,w21,w23]
  have ez : v.z25 = 0 := by simp [hz,e21,e23]
  have ew : v.z26 = 0 := by simp [hw,e23,w23,ez,eh]
  cases v
  simp_all only [empty]

theorem injective (hr : Regular d) : Function.Injective (matrix d) := by
  intro y z hy
  have h : combine 1 (-1) y z = empty := by
    apply kernel hr
    intro i
    rw [linearity,hy]
    ring
  cases y
  cases z
  simpa [combine,empty,← sub_eq_add_neg,sub_eq_zero] using h

theorem decoded (hH : 0 < H) (a : State) : decode H (encode H a) = a := by
  have lab := classifies (v := encode H a) (x := a) hH
    (by rw [sub_self,abs_zero]; exact half_pos hH)
  have time := terminal_time hH a
  change decide (1/2 < (encode H a).h/H) = a.single at lab
  unfold decode
  rw [lab,time]
  rfl

/-- Eine überprüfte Lösung der linearen Gleichungen ergibt die tatsächliche
Ordnung und die relative Endzeit. Der Nachweis braucht keine explizite Inverse. -/
theorem reconstruction (hH : 0 < H) (hr : Regular d)
    (hs : Matches d H u x) (hv : matrix d v = rhs d H u) : decode H v = x := by
  rw [injective hr (hv.trans (system hs).symm), decoded hH]

theorem unique (hH : 0 < H) (hr : Regular d) {y : State}
    (hx : Matches d H u x) (hy : Matches d H u y) : x = y := by
  rw [← decoded hH x, reconstruction hH hr hy (system hx)]

/-- Bei vorliegender Linksinverser kann die Auslese unmittelbar erfolgen. -/
theorem read_exact (hH : 0 < H) (hs : Matches d H u x)
    {inv : (Fin 7 → ℝ) → Code} (hl : Function.LeftInverse inv (matrix d)) :
    reader d H u inv = x := by
  rw [reader,← system hs,hl _,decoded hH]

/-- Für die beiden Eltern am Nebenast gilt dieselbe quadratische Gleichung
in derselben gewählten Zeitkoordinate. -/
def poly (a b c t : ℝ) := a*t^2+b*t+c
def halfSlope (a b t : ℝ) := a*t+b/2

theorem equal_roots {a b c t z : ℝ}
    (f : poly a b c t = 0) (g : poly a b c z = 0)
    (ht : 0 < halfSlope a b t) (hz : 0 < halfSlope a b z) : t = z := by
  have e : (t-z)*(halfSlope a b t + halfSlope a b z) = poly a b c t - poly a b c z := by
    unfold poly halfSlope
    ring
  rw [f,g,sub_zero] at e
  exact sub_eq_zero.mp ((mul_eq_zero.mp e).resolve_right (add_pos ht hz).ne')

theorem positive_slope {a b t T w : ℝ} (hH : 0 < H) (hw : 0 < w)
    (ht : t < T) (eq : w*halfSlope a b t = H*(T-t)) : 0 < halfSlope a b t := by
  apply pos_of_mul_pos_right _ hw.le
  rw [eq]
  exact mul_pos hH (sub_pos.mpr ht)

theorem single_time {t w : ℝ} (hw : 0 < w) : w*t/w = t :=
  mul_div_cancel_left₀ _ hw.ne'

/-- Auch bei zwei Eltern liefert der Quotient denselben Uhrwert.
Eine Aufteilung des Gesamtgewichts folgt aus dem Quotienten allein nicht. -/
theorem parent_time {a b c t z T w v : ℝ} (hH : 0 < H) (hw : 0 < w) (hv : 0 < v)
    (ht : t < T) (hz : z < T) (f : poly a b c t = 0) (g : poly a b c z = 0)
    (i : w*halfSlope a b t = H*(T-t)) (j : v*halfSlope a b z = H*(T-z)) :
    t = z ∧ (w*t+v*z)/(w+v) = t ∧ w = v := by
  have dt := positive_slope hH hw ht i
  have dz := positive_slope hH hv hz j
  have e := equal_roots f g dt dz
  subst z
  refine ⟨rfl,?_,mul_right_cancel₀ dt.ne' (i.trans j.symm)⟩
  rw [div_eq_iff (add_pos hw hv).ne']
  ring

end
end X6Prognose.Zweig
