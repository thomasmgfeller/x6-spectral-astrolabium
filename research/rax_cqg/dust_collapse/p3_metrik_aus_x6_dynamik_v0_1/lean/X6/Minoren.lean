-- SPDX-License-Identifier: Apache-2.0
import X6.Schicht
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Linarith

/-!
# Direkte Prüfung der Minoren auf den Zeitquadern H und G

Die Zahlen in input sind nach aussen gerundete Zeitgrenzen aus #525 mit
dem frühen Zweig bei 18 aus #527. Eingaben sind beide Quader und die
angegebenen X6-Gleichungen. Die stationären Lösungen selbst werden nicht
aus den Anfangsdaten konstruiert.

Bei einer Affinform ist c der Mittelpunkt. Die sechs Koeffizienten von
a bis h multiplizieren die gemeinsamen normierten Abweichungen an
3, 4, 11, 13, 16 und 18. Das Feld e begrenzt den absoluten Restfehler.
Bei der Multiplikation gehen die quadratischen Abweichungen in diesen Rest.

Die Elimination erfolgt durch Kreuzmultiplikation. Deshalb hat die erste
Dreierdeterminante Grad 12 in den Zeiten. Zu ihr addiert die Prüfung
10^120 mal (6800 F₁₁ + 4400 F₁₃ − 140000 F₄) in den skalierten Einheiten.
Dieser Term ist auf stationären Zuständen null. Er verkleinert die
verbleibende lineare Abhängigkeit von den schwankenden Eingangszeiten.
Die Zahlen sind Hilfen für den Beweis und keine dynamischen Kopplungen.

Die Rechnung in check wird sowohl mit ganzen Affinformen als auch mit
reellen Zahlen instanziiert. Der Kernel entscheidet die ganzzahligen
Ungleichungen. Der Satz transfer rechtfertigt die Übertragung auf die
reellen Zahlen.
-/
namespace X6.Minoren
set_option maxHeartbeats 4000000
set_option maxRecDepth 16000
structure A where
  c : ℤ
  a : ℤ
  b : ℤ
  d : ℤ
  f : ℤ
  g : ℤ
  h : ℤ
  e : ℤ
def A.rad (x : A) : ℤ := |x.a| + |x.b| + |x.d| + |x.f| + |x.g| + |x.h| + x.e
def A.add (x y : A) : A := ⟨x.c+y.c, x.a+y.a, x.b+y.b, x.d+y.d, x.f+y.f, x.g+y.g, x.h+y.h, x.e+y.e⟩
def A.sub (x y : A) : A := ⟨x.c-y.c, x.a-y.a, x.b-y.b, x.d-y.d, x.f-y.f, x.g-y.g, x.h-y.h, x.e+y.e⟩
def A.mul (x y : A) : A := ⟨x.c*y.c,
  x.c*y.a+x.a*y.c,
  x.c*y.b+x.b*y.c,
  x.c*y.d+x.d*y.c,
  x.c*y.f+x.f*y.c,
  x.c*y.g+x.g*y.c,
  x.c*y.h+x.h*y.c,
  |x.c| * y.e+x.e * |y.c|+x.rad*y.rad⟩
def A.const (z : ℤ) : A := ⟨z,0,0,0,0,0,0,0⟩
instance : Add A := ⟨A.add⟩
instance : Sub A := ⟨A.sub⟩
instance : Mul A := ⟨A.mul⟩

inductive Series where
  | H
  | G

def input : Series → ℕ → A
  | .H, 0 => ⟨0,0,0,0,0,0,0,0⟩
  | .H, 1 => ⟨1000000000000,0,0,0,0,0,0,0⟩
  | .H, 2 => ⟨2000000000000,0,0,0,0,0,0,15258790⟩
  | .H, 3 => ⟨3167000000000,2000000000,0,0,0,0,0,0⟩
  | .H, 4 => ⟨3868852355366,0,2002012838,0,0,0,0,0⟩
  | .H, 11 => ⟨4735239245378,0,0,13136318473,0,0,0,0⟩
  | .H, 13 => ⟨4812986029073,0,0,0,5016742016,0,0,0⟩
  | .H, 15 => ⟨3000000000000,0,0,0,0,0,0,15258790⟩
  | .H, 16 => ⟨4000000030729,0,0,0,0,259399420,0,0⟩
  | .H, 17 => ⟨4875000000000,0,0,0,0,0,0,1⟩
  | .H, 18 => ⟨5028711647828,0,0,0,0,0,8288352172,0⟩
  | .H, 19 => ⟨5000000266361,0,0,0,0,0,0,717163195⟩
  | .H, 20 => ⟨4875000000000,0,0,0,0,0,0,1⟩
  | .G, 0 => ⟨0,0,0,0,0,0,0,0⟩
  | .G, 1 => ⟨1000000000000,0,0,0,0,0,0,0⟩
  | .G, 2 => ⟨2000000000000,0,0,0,0,0,0,2861023⟩
  | .G, 3 => ⟨3167000000000,2000000000,0,0,0,0,0,0⟩
  | .G, 4 => ⟨3868851190757,0,1440874590,0,0,0,0,0⟩
  | .G, 11 => ⟨4735278437551,0,0,11046909494,0,0,0,0⟩
  | .G, 13 => ⟨4812988200370,0,0,0,3602671607,0,0,0⟩
  | .G, 15 => ⟨3000000000000,0,0,0,0,0,0,2861024⟩
  | .G, 16 => ⟨4000000001075,0,0,0,0,48637393,0,0⟩
  | .G, 17 => ⟨4846353650093,0,0,0,0,0,0,1⟩
  | .G, 18 => ⟨5036362167721,0,0,0,0,0,637832279,0⟩
  | .G, 19 => ⟨5000000009367,0,0,0,0,0,0,134468117⟩
  | .G, 20 => ⟨4846353650093,0,0,0,0,0,0,1⟩
  | _, _ => A.const 0
def weight (k : ℤ) := k * 1000000000000^10
def check {X : Type} [Add X] [Mul X] [Sub X] (T : ℕ → X) (C : ℤ → X) : List X :=
  let r4_0 := (T 4 - T 3) * (T 4 - T 3)
  let r4_1 := (T 4 - T 2) * (T 4 - T 2)
  let r4_2 := (T 4 - T 1) * (T 4 - T 1)
  let r4_3 := (T 4 - T 0) * (T 4 - T 0)
  let r11_0 := (T 11 - T 4) * (T 11 - T 4) + (T 11 - T 4) * (T 11 - T 4)
  let r11_1 := C 0
  let r11_2 := (T 11 - T 3) * (T 11 - T 3)
  let r11_3 := (T 11 - T 2) * (T 11 - T 2)
  let r11_4 := (T 11 - T 1) * (T 11 - T 1)
  let r11_5 := (T 11 - T 0) * (T 11 - T 0)
  let r13_0 := (T 13 - T 4) * (T 13 - T 4) + (T 13 - T 4) * (T 13 - T 4) + (T 13 - T 4) * (T 13 - T 4)
  let r13_1 := C 0
  let r13_2 := C 0
  let r13_3 := (T 13 - T 3) * (T 13 - T 3)
  let r13_4 := (T 13 - T 2) * (T 13 - T 2)
  let r13_5 := (T 13 - T 1) * (T 13 - T 1)
  let r13_6 := (T 13 - T 0) * (T 13 - T 0)
  let r16_0 := (T 16 - T 15) * (T 16 - T 15)
  let r16_1 := (T 16 - T 2) * (T 16 - T 2)
  let r16_2 := (T 16 - T 1) * (T 16 - T 1)
  let r16_3 := (T 16 - T 0) * (T 16 - T 0)
  let r18_0 := (T 18 - T 16) * (T 18 - T 16) + (T 18 - T 17) * (T 18 - T 17) + (T 18 - T 20) * (T 18 - T 20)
  let r18_1 := (T 18 - T 15) * (T 18 - T 15)
  let r18_2 := (T 18 - T 2) * (T 18 - T 2)
  let r18_3 := (T 18 - T 1) * (T 18 - T 1)
  let r18_4 := C 0
  let r18_5 := C 0
  let r18_6 := (T 18 - T 0) * (T 18 - T 0)
  let r19_0 := (T 19 - T 16) * (T 19 - T 16)
  let r19_1 := (T 19 - T 15) * (T 19 - T 15)
  let r19_2 := (T 19 - T 2) * (T 19 - T 2)
  let r19_3 := (T 19 - T 1) * (T 19 - T 1)
  let r19_4 := (T 19 - T 0) * (T 19 - T 0)
  let d0 := r16_0 - r4_0
  let d1 := r16_1 - r4_1
  let d2 := r16_2 - r4_2
  let d3 := r16_3 - r4_3
  let b19_0 := r19_0 - r16_0
  let b19_1 := r19_1 - r16_1
  let b19_2 := r19_2 - r16_2
  let b19_3 := r19_3 - r16_3
  let b19_4 := r19_4 - C 0
  let b11_0 := r11_0 - r16_0
  let b11_1 := r11_1 - r16_1
  let b11_2 := r11_2 - r16_2
  let b11_3 := r11_3 - r16_3
  let b11_4 := r11_4 - C 0
  let b11_5 := r11_5 - C 0
  let b13_0 := r13_0 - r16_0
  let b13_1 := r13_1 - r16_1
  let b13_2 := r13_2 - r16_2
  let b13_3 := r13_3 - r16_3
  let b13_4 := r13_4 - C 0
  let b13_5 := r13_5 - C 0
  let b13_6 := r13_6 - C 0
  let b18_0 := r18_0 - r16_0
  let b18_1 := r18_1 - r16_1
  let b18_2 := r18_2 - r16_2
  let b18_3 := r18_3 - r16_3
  let b18_4 := r18_4 - C 0
  let b18_5 := r18_5 - C 0
  let b18_6 := r18_6 - C 0
  let l0 := b18_0 * b13_6 - b18_6 * b13_0
  let l1 := b18_1 * b13_6 - b18_6 * b13_1
  let l2 := b18_2 * b13_6 - b18_6 * b13_2
  let l3 := b18_3 * b13_6 - b18_6 * b13_3
  let l4 := b18_4 * b13_6 - b18_6 * b13_4
  let l5 := b18_5 * b13_6 - b18_6 * b13_5
  let m0 := l0 * b11_5 - l5 * b11_0
  let m1 := l1 * b11_5 - l5 * b11_1
  let m2 := l2 * b11_5 - l5 * b11_2
  let m3 := l3 * b11_5 - l5 * b11_3
  let m4 := l4 * b11_5 - l5 * b11_4
  let h0 := m0 * b19_4 - m4 * b19_0
  let h1 := m1 * b19_4 - m4 * b19_1
  let h2 := m2 * b19_4 - m4 * b19_2
  let h3 := m3 * b19_4 - m4 * b19_3
  let p0 := d0 * h1 - d1 * h0
  let p1 := d1 * h2 - d2 * h1
  let p2 := d2 * h3 - d3 * h2
  let q0 := d0 * (h1 * r16_2 - h2 * r16_1) + d1 * (h2 * r16_0 - h0 * r16_2) + d2 * (h0 * r16_1 - h1 * r16_0)
  let q1 := d1 * (h2 * r16_3 - h3 * r16_2) + d2 * (h3 * r16_1 - h1 * r16_3) + d3 * (h1 * r16_2 - h2 * r16_1)
  let f4 := C 19000000000000000000000000 + r4_0 - C 9 * r4_1 + C 16 * r4_2 - C 8 * r4_3
  let f11 := C 19000000000000000000000000 + r11_0 - C 9 * r11_1 + C 16 * r11_2 - C 8 * r11_3
  let f13 := C 19000000000000000000000000 + r13_0 - C 9 * r13_1 + C 16 * r13_2 - C 8 * r13_3
  let result := q0 + C (weight 6800) * f11 + C (weight 4400) * f13 - C (weight 140000) * f4
  [d0, d1, d2, d3, p0, p1, p2, result, q1]
def success (g : Series) := (check (input g) A.const).all (fun z => decide (z.rad < z.c))
theorem two_box_certificate : success .H = true ∧ success .G = true := by decide +kernel
/-! ## Reelle Semantik der ganzzahligen Affinformen -/

noncomputable section

def A.mid (z : A) (u : ℕ → ℝ) : ℝ :=
  z.c + z.a*u 3 + z.b*u 4 + z.d*u 11 + z.f*u 13 + z.g*u 16 + z.h*u 18

def Valid (u : ℕ → ℝ) (z : A) (x : ℝ) : Prop := |x - z.mid u| ≤ (z.e : ℝ)

def Bounded (u : ℕ → ℝ) : Prop := ∀ i, |u i| ≤ 1

variable {u : ℕ → ℝ} {a b : A} {x y : ℝ}

theorem Valid.bound (hu : Bounded u) (p : Valid u a x) :
    |x - (a.c : ℝ)| ≤ (a.rad : ℝ) := by
  have term (z : ℤ) (i : ℕ) : |(z:ℝ) * u i| ≤ |(z:ℝ)| := by
    rw [abs_mul]
    simpa using mul_le_mul_of_nonneg_left (hu i) (abs_nonneg (z:ℝ))
  have aux {p x q y : ℝ} (h : |p| ≤ x) (g : |q| ≤ y) : |p+q| ≤ x+y :=
    (abs_add_le _ _).trans (add_le_add h g)
  have h := aux (aux (aux (aux (aux (aux (term a.a 3) (term a.b 4)) (term a.d 11))
    (term a.f 13)) (term a.g 16)) (term a.h 18)) p
  unfold A.rad
  push_cast
  convert h using 2
  unfold A.mid
  ring

theorem Valid.positive (hu : Bounded u) (p : Valid u a x) (h : a.rad < a.c) : 0 < x := by
  have t := (abs_le.mp (p.bound hu)).1
  have g := (Int.cast_lt (R := ℝ)).mpr h
  linarith only [t, g]

theorem Valid.plus (p : Valid u a x) (q : Valid u b y) : Valid u (a+b) (x+y) := by
  change |x+y - (A.add a b).mid u| ≤ ((a.e+b.e:ℤ):ℝ)
  rw [show (A.add a b).mid u = a.mid u + b.mid u by
        simp only [A.mid, A.add, Int.cast_add]; ring,
      show x+y-(a.mid u+b.mid u) = (x-a.mid u)+(y-b.mid u) by ring, Int.cast_add]
  exact (abs_add_le _ _).trans (add_le_add p q)

theorem Valid.minus (p : Valid u a x) (q : Valid u b y) : Valid u (a-b) (x-y) := by
  change |x-y - (A.sub a b).mid u| ≤ ((a.e+b.e:ℤ):ℝ)
  rw [show (A.sub a b).mid u = a.mid u - b.mid u by
        simp only [A.mid, A.sub, Int.cast_sub]; ring,
      show x-y-(a.mid u-b.mid u) = (x-a.mid u)-(y-b.mid u) by ring, Int.cast_add]
  exact (abs_sub _ _).trans (add_le_add p q)

theorem Valid.times (hu : Bounded u) (p : Valid u a x) (q : Valid u b y) :
    Valid u (a*b) (x*y) := by
  have ident : x*y - (A.mul a b).mid u =
      (a.c:ℝ)*(y-b.mid u) + (x-a.mid u)*(b.c:ℝ) + (x-a.c)*(y-b.c) := by
    simp only [A.mid, A.mul, Int.cast_mul, Int.cast_add]
    ring
  change |x*y - (A.mul a b).mid u| ≤ ((|a.c| * b.e + a.e * |b.c| + a.rad*b.rad : ℤ) : ℝ)
  rw [ident]
  push_cast
  have aux {p x q y : ℝ} (h : |p| ≤ x) (g : |q| ≤ y) : |p+q| ≤ x+y :=
    (abs_add_le _ _).trans (add_le_add h g)
  refine aux (aux ?_ ?_) ?_
  · rw [abs_mul]
    exact mul_le_mul_of_nonneg_left q (abs_nonneg _)
  · rw [abs_mul]
    exact mul_le_mul_of_nonneg_right p (abs_nonneg _)
  · rw [abs_mul]
    exact mul_le_mul (p.bound hu) (q.bound hu) (abs_nonneg _) ((abs_nonneg _).trans (p.bound hu))

structure Certified (u : ℕ → ℝ) where
  poly : A
  val : ℝ
  proof : Valid u poly val

instance : Add (Certified u) := ⟨fun a b => ⟨a.poly+b.poly, a.val+b.val, a.proof.plus b.proof⟩⟩
instance : Sub (Certified u) := ⟨fun a b => ⟨a.poly-b.poly, a.val-b.val, a.proof.minus b.proof⟩⟩
def timesCert (hu : Bounded u) : Mul (Certified u) :=
  ⟨fun a b => ⟨a.poly*b.poly, a.val*b.val, a.proof.times hu b.proof⟩⟩

def constant (z : ℤ) : Certified u :=
  ⟨A.const z, z, by simp [Valid, A.const, A.mid]⟩

theorem transfer (hu : Bounded u) (coeff : ℕ → A) (T : ℕ → ℝ)
    (h : ∀ i, Valid u (coeff i) (T i))
    (test : (check coeff A.const).all (fun z => decide (z.rad < z.c)) = true) :
    ∀ z ∈ check T (fun z => (z:ℝ)), 0 < z := by
  letI := timesCert hu
  let v : List (Certified u) := check (fun i => ⟨coeff i, T i, h i⟩) constant
  have hp : v.map Certified.poly = check coeff A.const := by rfl
  have hv : v.map Certified.val = check T (fun z => (z:ℝ)) := by rfl
  rw [← hp] at test
  rw [← hv]
  intro z hz
  obtain ⟨c,hc,rfl⟩ := List.mem_map.mp hz
  have good := List.all_eq_true.mp test c.poly (List.mem_map.mpr ⟨c,hc,rfl⟩)
  exact c.proof.positive hu (of_decide_eq_true good)

/-! ## Zwei Quader und sechs gemeinsame Störvariablen -/
def used : List ℕ := [0,1,2,3,4,11,13,15,16,17,18,19,20]

def times (t : ℕ → ℝ) (i : ℕ) : ℝ := if i ∈ used then 1000000000000 * t i else 0

def InBox (g : Series) (t : ℕ → ℝ) : Prop :=
  ∀ i, |times t i - (input g i).c| ≤ ((input g i).rad : ℝ)

def noise (g : Series) (t : ℕ → ℝ) (i : ℕ) :=
  (times t i - (input g i).c) / ((input g i).rad : ℝ)

theorem bounded_noise {g : Series} {t : ℕ → ℝ} (h : InBox g t) : Bounded (noise g t) := by
  intro i
  unfold noise
  by_cases hz : ((input g i).rad:ℝ) = 0
  · simp [hz]
  have hp : 0 < ((input g i).rad:ℝ) :=
    lt_of_le_of_ne ((abs_nonneg _).trans (h i)) (Ne.symm hz)
  rw [abs_div, abs_of_pos hp, div_le_iff₀ hp, one_mul]
  exact h i

theorem shape (g : Series) (u : ℕ → ℝ) (i : ℕ) :
    let a := input g i
    (a.mid u = a.c ∧ a.rad = a.e) ∨
    (a.mid u = a.c + (a.rad:ℝ) * u i ∧ a.e = 0 ∧ (a.rad:ℝ) ≠ 0) := by
  dsimp only
  cases g <;> unfold input <;> split <;> norm_num [A.mid, A.rad, A.const]

theorem valid_input {g : Series} {t : ℕ → ℝ} (h : InBox g t) (i : ℕ) :
    Valid (noise g t) (input g i) (times t i) := by
  unfold Valid
  rcases shape g (noise g t) i with ⟨mid,rad⟩ | ⟨mid,e,rad⟩
  · rw [mid, ← rad]
    exact h i
  · rw [mid, noise, mul_div_cancel₀ _ rad, e]
    simp

theorem check_real {g : Series} {t : ℕ → ℝ} (h : InBox g t) :
    ∀ z ∈ check (times t) (fun z => (z:ℝ)), 0 < z := by
  exact transfer (bounded_noise h) (input g) (times t) (valid_input h)
    (by cases g; exact two_box_certificate.1; exact two_box_certificate.2)

/-! ## Explizite Zeilen in der Zeiteinheit 10⁻¹²

Die Gleichheit der drei Zeiten 4, 5 und 6 wird direkt durch die gemeinsame
Variable T 4 ausgedrückt. Dadurch haben die ersten Schichten von Zeile 11
zwei gleiche Summanden und von Zeile 13 drei gleiche Summanden.
-/

open X6.Schicht

def rows (T : ℕ → ℝ) : Rows :=
  let C := fun z : ℤ => (z:ℝ)
  let r4_0 := (T 4 - T 3) * (T 4 - T 3)
  let r4_1 := (T 4 - T 2) * (T 4 - T 2)
  let r4_2 := (T 4 - T 1) * (T 4 - T 1)
  let r4_3 := (T 4 - T 0) * (T 4 - T 0)
  let r11_0 := (T 11 - T 4) * (T 11 - T 4) + (T 11 - T 4) * (T 11 - T 4)
  let r11_1 := C 0
  let r11_2 := (T 11 - T 3) * (T 11 - T 3)
  let r11_3 := (T 11 - T 2) * (T 11 - T 2)
  let r11_4 := (T 11 - T 1) * (T 11 - T 1)
  let r11_5 := (T 11 - T 0) * (T 11 - T 0)
  let r13_0 := (T 13 - T 4) * (T 13 - T 4) + (T 13 - T 4) * (T 13 - T 4) + (T 13 - T 4) * (T 13 - T 4)
  let r13_1 := C 0
  let r13_2 := C 0
  let r13_3 := (T 13 - T 3) * (T 13 - T 3)
  let r13_4 := (T 13 - T 2) * (T 13 - T 2)
  let r13_5 := (T 13 - T 1) * (T 13 - T 1)
  let r13_6 := (T 13 - T 0) * (T 13 - T 0)
  let r16_0 := (T 16 - T 15) * (T 16 - T 15)
  let r16_1 := (T 16 - T 2) * (T 16 - T 2)
  let r16_2 := (T 16 - T 1) * (T 16 - T 1)
  let r16_3 := (T 16 - T 0) * (T 16 - T 0)
  let r18_0 := (T 18 - T 16) * (T 18 - T 16) + (T 18 - T 17) * (T 18 - T 17) + (T 18 - T 20) * (T 18 - T 20)
  let r18_1 := (T 18 - T 15) * (T 18 - T 15)
  let r18_2 := (T 18 - T 2) * (T 18 - T 2)
  let r18_3 := (T 18 - T 1) * (T 18 - T 1)
  let r18_4 := C 0
  let r18_5 := C 0
  let r18_6 := (T 18 - T 0) * (T 18 - T 0)
  let r19_0 := (T 19 - T 16) * (T 19 - T 16)
  let r19_1 := (T 19 - T 15) * (T 19 - T 15)
  let r19_2 := (T 19 - T 2) * (T 19 - T 2)
  let r19_3 := (T 19 - T 1) * (T 19 - T 1)
  let r19_4 := (T 19 - T 0) * (T 19 - T 0)
  {
    r4 := ⟨⟨r4_0, r4_1, r4_2, r4_3⟩, C 0, C 0, C 0⟩
    r11 := ⟨⟨r11_0, r11_1, r11_2, r11_3⟩, r11_4, r11_5, C 0⟩
    r13 := ⟨⟨r13_0, r13_1, r13_2, r13_3⟩, r13_4, r13_5, r13_6⟩
    r16 := ⟨⟨r16_0, r16_1, r16_2, r16_3⟩, C 0, C 0, C 0⟩
    r18 := ⟨⟨r18_0, r18_1, r18_2, r18_3⟩, r18_4, r18_5, r18_6⟩
    r19 := ⟨⟨r19_0, r19_1, r19_2, r19_3⟩, r19_4, C 0, C 0⟩
  }

def minusRow (x y : Seven) : Seven :=
  ⟨⟨x.lo.a-y.lo.a,x.lo.b-y.lo.b,x.lo.c-y.lo.c,x.lo.d-y.lo.d⟩,x.e-y.e,x.f-y.f,x.g-y.g⟩

/-- Die Elimination wird hier ohne Division durchgeführt. -/
def sweep (i : Seven → ℝ) (x y : Seven) : Seven :=
  ⟨⟨x.lo.a*i y-i x*y.lo.a, x.lo.b*i y-i x*y.lo.b,
    x.lo.c*i y-i x*y.lo.c, x.lo.d*i y-i x*y.lo.d⟩,
    x.e*i y-i x*y.e, x.f*i y-i x*y.f, x.g*i y-i x*y.g⟩

def drow (s : Rows) := minusRow s.r16 s.r4
def arow (s : Rows) := minusRow s.r18 s.r16
def brow (s : Rows) := minusRow s.r13 s.r16
def crow (s : Rows) := minusRow s.r11 s.r16
def erow (s : Rows) := minusRow s.r19 s.r16
def first (s : Rows) := sweep Seven.g (arow s) (brow s)
def second (s : Rows) := sweep Seven.f (first s) (crow s)
def finalRow (s : Rows) := sweep Seven.e (second s) (erow s)

def station (x : Seven) : ℝ :=
  ((19000000000000000000000000:ℤ):ℝ) + x.lo.a - ((9:ℤ):ℝ)*x.lo.b +
    ((16:ℤ):ℝ)*x.lo.c - ((8:ℤ):ℝ)*x.lo.d

def results (s : Rows) : List ℝ :=
  let d := (drow s).lo
  let h := (finalRow s).lo
  let r := s.r16.lo
  [d.a, d.b, d.c, d.d, pair d.a h.a d.b h.b, pair d.b h.b d.c h.c,
   pair d.c h.c d.d h.d,
   leftDet d h r + ((weight 6800 : ℤ):ℝ)*station s.r11 +
     ((weight 4400 : ℤ):ℝ)*station s.r13 -
     ((weight 140000 : ℤ):ℝ)*station s.r4,
   rightDet d h r]

theorem certified_results {g : Series} {t : ℕ → ℝ} (h : InBox g t) :
    ∀ z ∈ results (rows (times t)), 0 < z := check_real h

structure Stationary (s : Rows) : Prop where
  at4 : station s.r4 = 0
  at11 : station s.r11 = 0
  at13 : station s.r13 = 0

theorem result_minors {s : Rows} (h : Stationary s) (p : ∀ z ∈ results s, 0 < z) :
    Minors (drow s).lo (finalRow s).lo s.r16.lo := by
  simp only [results, List.forall_mem_cons, List.not_mem_nil, false_implies, implies_true,
    and_true, h.at4, h.at11, h.at13, mul_zero, add_zero, sub_zero] at p
  obtain ⟨a,b,c,d,e,f,i,j,k⟩ := p
  exact ⟨a,b,c,d,e,f,i,j,k⟩

theorem box_minors {g : Series} {t : ℕ → ℝ} (h : InBox g t)
    (st : Stationary (rows (times t))) :
    Minors (drow (rows (times t))).lo (finalRow (rows (times t))).lo
      (rows (times t)).r16.lo :=
  result_minors st (certified_results h)

theorem minus_dot {x y w : Seven} (h : Q x w = Q y w) : Q (minusRow x y) w = 0 := by
  calc
    _ = Q x w - Q y w := by simp only [minusRow, Q, dot]; ring
    _ = 0 := sub_eq_zero.mpr h

theorem sweep_dot {x y w : Seven} (i : Seven → ℝ) (p : Q x w = 0) (q : Q y w = 0) :
    Q (sweep i x y) w = 0 := by
  calc
    _ = Q x w * i y - i x * Q y w := by simp only [sweep, Q, dot]; ring
    _ = 0 := by rw [p, q]; ring

theorem sweep_constraints {s : Rows} {w : Seven} (c : SameClock s w) :
    Q (drow s) w = 0 ∧ Q (finalRow s) w = 0 :=
  ⟨minus_dot c.j4.symm, sweep_dot Seven.e
    (sweep_dot Seven.f (sweep_dot Seven.g (minus_dot c.j18) (minus_dot c.j13))
      (minus_dot c.j11)) (minus_dot c.j19)⟩

structure Shape (s : Rows) : Prop where
  q4 : low s.r4
  q16 : low s.r16
  q11 : s.r11.g = 0
  q19 : s.r19.f = 0 ∧ s.r19.g = 0

theorem shape_rows (T : ℕ → ℝ) : Shape (rows T) := by
  have z : ((0:ℤ):ℝ) = 0 := Int.cast_zero
  exact ⟨⟨z,z,z⟩,⟨z,z,z⟩,z,z,z⟩

theorem zeros {s : Rows} (h : Shape s) : low (drow s) ∧ low (finalRow s) := by
  have g₀ : (first s).g = 0 := sub_self _
  have f₁ : (second s).f = 0 := sub_self _
  have g₁ : (second s).g = 0 := by
    have v : (crow s).g = 0 := sub_eq_zero.mpr (h.q11.trans h.q16.2.2.symm)
    change (first s).g * (crow s).f - (first s).f * (crow s).g = 0
    rw [g₀, v, zero_mul, mul_zero, sub_zero]
  have e : (finalRow s).e = 0 := sub_self _
  have f : (finalRow s).f = 0 := by
    have v : (erow s).f = 0 := sub_eq_zero.mpr (h.q19.1.trans h.q16.2.1.symm)
    change (second s).f * (erow s).e - (second s).e * (erow s).f = 0
    rw [v, f₁, zero_mul, mul_zero, sub_zero]
  have g : (finalRow s).g = 0 := by
    have v : (erow s).g = 0 := sub_eq_zero.mpr (h.q19.2.trans h.q16.2.2.symm)
    change (second s).g * (erow s).e - (second s).e * (erow s).g = 0
    rw [v, g₁, zero_mul, mul_zero, sub_zero]
  refine ⟨?_,e,f,g⟩
  exact ⟨sub_eq_zero.mpr (h.q16.1.trans h.q4.1.symm),
    sub_eq_zero.mpr (h.q16.2.1.trans h.q4.2.1.symm),
    sub_eq_zero.mpr (h.q16.2.2.trans h.q4.2.2.symm)⟩

theorem combined {s : Rows} {w : Seven} {V : Array4} (shape : Shape s)
    (m : Minors (drow s).lo (finalRow s).lo s.r16.lo)
    (clock : SameClock s w) (L : Lorentz V w.lo) : 0 < Q s.r16 w := by
  obtain ⟨p,q⟩ := sweep_constraints clock
  obtain ⟨z,v⟩ := zeros shape
  rw [low_dot z] at p
  rw [low_dot v] at q
  rw [low_dot shape.q16]
  exact convexity_obstruction m p q (lorentz_signs L)

theorem box_clock_positive {g : Series} {t : ℕ → ℝ} {w : Seven} {V : Array4}
    (h : InBox g t) (st : Stationary (rows (times t)))
    (clock : SameClock (rows (times t)) w) (L : Lorentz V w.lo) :
    0 < Q (rows (times t)).r16 w :=
  combined (shape_rows _) (box_minors h st) clock L


/-! ## Rückkehr zu den ursprünglichen Zeiten und zu den einzelnen X6-Gleichungen -/

def factor : ℝ := 1000000000000^2
def magnify (v : Seven) : Seven :=
  ⟨⟨factor*v.lo.a,factor*v.lo.b,factor*v.lo.c,factor*v.lo.d⟩,
   factor*v.e,factor*v.f,factor*v.g⟩
def amplify (s : Rows) : Rows :=
  ⟨magnify s.r4,magnify s.r11,magnify s.r13,magnify s.r16,magnify s.r18,magnify s.r19⟩

theorem magnify_q (v w : Seven) : Q (magnify v) w = factor * Q v w := by
  simp only [magnify, Q, dot]
  ring

theorem scale_rows (t : ℕ → ℝ) : rows (times t) = amplify (rows t) := by
  have step (a b : ℝ) :
      (1000000000000*a-1000000000000*b)*(1000000000000*a-1000000000000*b)
      = factor*((a-b)*(a-b)) := by unfold factor; ring
  have h0 : times t 0 = 1000000000000 * t 0 := if_pos (by decide)
  have h1 : times t 1 = 1000000000000 * t 1 := if_pos (by decide)
  have h2 : times t 2 = 1000000000000 * t 2 := if_pos (by decide)
  have h3 : times t 3 = 1000000000000 * t 3 := if_pos (by decide)
  have h4 : times t 4 = 1000000000000 * t 4 := if_pos (by decide)
  have h11 : times t 11 = 1000000000000 * t 11 := if_pos (by decide)
  have h13 : times t 13 = 1000000000000 * t 13 := if_pos (by decide)
  have h15 : times t 15 = 1000000000000 * t 15 := if_pos (by decide)
  have h16 : times t 16 = 1000000000000 * t 16 := if_pos (by decide)
  have h17 : times t 17 = 1000000000000 * t 17 := if_pos (by decide)
  have h18 : times t 18 = 1000000000000 * t 18 := if_pos (by decide)
  have h19 : times t 19 = 1000000000000 * t 19 := if_pos (by decide)
  have h20 : times t 20 = 1000000000000 * t 20 := if_pos (by decide)
  simp only [rows, amplify, magnify, h0, h1, h2, h3, h4, h11, h13, h15, h16, h17, h18, h19, h20,
    step, Int.cast_zero, mul_add, mul_zero]

theorem amplify_clocks {s : Rows} {w : Seven} (h : SameClock s w) :
    SameClock (amplify s) w := by
  constructor <;> simp only [amplify, magnify_q, h.j4, h.j11, h.j13, h.j18, h.j19]

def F4 (t : ℕ → ℝ) : ℝ :=
  19 - 8*(t 4-t 0)^2 + 16*(t 4-t 1)^2 - 9*(t 4-t 2)^2 + (t 4-t 3)^2

def F11 (t : ℕ → ℝ) : ℝ :=
  19 - 8*(t 11-t 2)^2 + 16*(t 11-t 3)^2 + (t 11-t 4)^2 + (t 11-t 5)^2

def F13 (t : ℕ → ℝ) : ℝ :=
  19 - 8*(t 13-t 3)^2 + (t 13-t 4)^2 + (t 13-t 5)^2 + (t 13-t 6)^2

theorem stations {t : ℕ → ℝ} (t5 : t 5 = t 4) (t6 : t 6 = t 4)
    (f4 : F4 t = 0) (f11 : F11 t = 0) (f13 : F13 t = 0) :
    Stationary (rows (times t)) := by
  rw [scale_rows]
  constructor
  · calc
      _ = factor * F4 t := by
        norm_num [amplify, magnify, station, rows, factor, F4]
        ring
      _ = 0 := by rw [f4, mul_zero]
  · calc
      _ = factor * F11 t := by
        norm_num [amplify, magnify, station, rows, factor, F11, t5]
        ring
      _ = 0 := by rw [f11, mul_zero]
  · calc
      _ = factor * F13 t := by
        norm_num [amplify, magnify, station, rows, factor, F13, t5, t6]
        ring
      _ = 0 := by rw [f13, mul_zero]

/-- Direkter Satz in den ursprünglichen Einheiten. Die Einträge der
Zeilen 11 und 13 benutzen die bewiesene Gleichheit der drei Zeiten. -/
theorem real_clock_positive {g : Series} {t : ℕ → ℝ} {w : Seven} {V : Array4}
    (box : InBox g t) (t5 : t 5 = t 4) (t6 : t 6 = t 4)
    (f4 : F4 t = 0) (f11 : F11 t = 0) (f13 : F13 t = 0)
    (clock : SameClock (rows t) w) (L : Lorentz V w.lo) :
    0 < Q (rows t).r16 w := by
  have scaled := amplify_clocks clock
  rw [← scale_rows] at scaled
  have p := box_clock_positive box (stations t5 t6 f4 f11 f13) scaled L
  rw [scale_rows] at p
  change 0 < Q (magnify (rows t).r16) w at p
  rw [magnify_q] at p
  exact positive_factor (by norm_num [factor]) p


def chainF (t : ℕ → ℝ) (s : ℝ) :=
  19 - 8*(s-t 0)^2 + 16*(s-t 1)^2 - 9*(s-t 2)^2 + (s-t 3)^2

theorem chain_slope {g : Series} {t : ℕ → ℝ} (box : InBox g t) :
    0 < -8*t 0 + 16*t 1 - 9*t 2 + t 3 := by
  have h₀ := (abs_le.mp (box 0)).2
  have h₁ := (abs_le.mp (box 1)).1
  have h₂ := (abs_le.mp (box 2)).2
  have h₃ := (abs_le.mp (box 3)).1
  cases g <;> norm_num [times, used, input, A.rad] at h₀ h₁ h₂ h₃ <;>
    linarith only [h₀,h₁,h₂,h₃]

theorem chain_unique {g : Series} {t : ℕ → ℝ} {s : ℝ} (box : InBox g t)
    (f : F4 t = 0) (k : chainF t s = 0) : s = t 4 := by
  have ident : (-8*t 0 + 16*t 1 - 9*t 2 + t 3) * (s-t 4) = (F4 t - chainF t s)/2 := by
    unfold F4 chainF
    ring
  rw [f,k,sub_zero,zero_div] at ident
  exact sub_eq_zero.mp ((mul_eq_zero.mp ident).resolve_left (chain_slope box).ne')

/-- Hauptaussage ohne vorausgesetzte Minoren, Vorzeichen der Gewichte oder
Gleichheit der Zeiten 4, 5 und 6. Die zwei Quader sind Eingabebedingungen. -/
theorem no_timelike_in_box {g : Series} {t : ℕ → ℝ} {w : Seven} {V : Array4}
    (box : InBox g t) (f4 : F4 t = 0) (f5 : chainF t (t 5) = 0)
    (f6 : chainF t (t 6) = 0) (f11 : F11 t = 0) (f13 : F13 t = 0)
    (clock : SameClock (rows t) w) (L : Lorentz V w.lo)
    (time : Q (rows t).r16 w < 0) : False :=
  (not_lt_of_ge (real_clock_positive box (chain_unique box f4 f5) (chain_unique box f4 f6)
    f4 f11 f13 clock L).le) time

end
end X6.Minoren
