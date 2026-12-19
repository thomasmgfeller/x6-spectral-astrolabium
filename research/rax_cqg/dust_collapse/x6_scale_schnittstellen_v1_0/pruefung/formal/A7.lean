/- SPDX-License-Identifier: Apache-2.0
   X6-SCALE. Entwurf für Lean 4 mit Init. Stand der Auslieferung UNGEPRÜFT.
   Der Beweis setzt eine äquivariante Abbildung je Schritt voraus.
   Die Identifikation des Tauschs 17 ↔ 20 in N25/N26 ist davon getrennt.
-/
import Init

namespace X6.A7

universe u v w

/-- Die Typen dürfen sich bei jedem Schritt ändern. -/
def evolve {S : Nat → Type u} (step : ∀ n, S n → S (n + 1))
    (seed : S 0) : (n : Nat) → S n
  | 0 => seed
  | n + 1 => step n (evolve step seed n)

/-- Äquivarianz aller Einzelschritte impliziert Äquivarianz nach n Schritten. -/
theorem equivariantRun {S : Nat → Type u} (step : ∀ n, S n → S (n + 1))
    (τ : ∀ n, S n → S n)
    (comm : ∀ n x, τ (n + 1) (step n x) = step n (τ n x))
    (seed : S 0) (n : Nat) :
    τ n (evolve step seed n) = evolve step (τ 0 seed) n := by
  induction n with
  | zero => rfl
  | succ n ih =>
    exact (comm n (evolve step seed n)).trans (congrArg (step n) ih)

/-- Ein vom Tausch fixierter Ausgangszustand bleibt fixiert. -/
theorem fixedRun {S : Nat → Type u} (step : ∀ n, S n → S (n + 1))
    (τ : ∀ n, S n → S n)
    (comm : ∀ n x, τ (n + 1) (step n x) = step n (τ n x))
    (seed : S 0) (fixed : τ 0 seed = seed) (n : Nat) :
    τ n (evolve step seed n) = evolve step seed n :=
  (equivariantRun step τ comm seed n).trans
    (congrArg (fun a : S 0 => evolve step a n) fixed)

/-- Die erste Ausgabe des getauschten Zustands ist die zweite der Vorlage. -/
theorem equalChannels {X : Type u} {C : Type v}
    (σ : X → X) (x : X) (a b : X → C)
    (fixed : σ x = x) (readSwap : ∀ y, a (σ y) = b y) :
    a x = b x :=
  (congrArg a fixed).symm.trans (readSwap x)

/-- Beispiel D u v = v − u, Nullwert 0, Zielwert ε ≠ 0.
    Der Satz gilt auch für jede andere auf der Diagonale konstante Auswertung. -/
theorem noA7 {S : Nat → Type u} {C : Type v} {V : Type w}
    (step : ∀ n, S n → S (n + 1)) (τ : ∀ n, S n → S n)
    (comm : ∀ n x, τ (n + 1) (step n x) = step n (τ n x))
    (seed : S 0) (fixed : τ 0 seed = seed) (n : Nat)
    (a b : S n → C) (readSwap : ∀ y, a (τ n y) = b y)
    (D : C → C → V) (base target : V)
    (diag : ∀ c, D c c = base) (different : target ≠ base) :
    D (a (evolve step seed n)) (b (evolve step seed n)) ≠ target := by
  have he := equalChannels (τ n) (evolve step seed n) a b
    (fixedRun step τ comm seed fixed n) readSwap
  rw [he, diag]
  exact Ne.symm different

/-- Vorzeichenwechsel der Differenz und Invarianz des Betrags bei einem
    Tausch der zwei Eingänge. Hier ist kein Fixpunkt vorausgesetzt. -/
theorem signAndMagnitude {X : Type u} {V : Type v} {W : Type w}
    (σ : X → X) (d : X → V) (neg : V → V) (mag : V → W)
    (oddD : ∀ x, d (σ x) = neg (d x))
    (evenMag : ∀ y, mag (neg y) = mag y) (x : X) :
    d (σ x) = neg (d x) ∧ mag (d (σ x)) = mag (d x) :=
  ⟨oddD x, (congrArg mag (oddD x)).trans (evenMag (d x))⟩

#print axioms equivariantRun
#print axioms fixedRun
#print axioms equalChannels
#print axioms noA7
#print axioms signAndMagnitude

end X6.A7
