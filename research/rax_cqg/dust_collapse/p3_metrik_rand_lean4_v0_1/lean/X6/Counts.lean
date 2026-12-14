import Std
/-! Decimal arithmetic. S is the common denominator of the archived decimals.
    m and d are in thousandths, V = 32 r^3 is an integer. -/
namespace X6.Rows

def S : Int := 10^20

def insideCube (V m d a : Int) : Bool :=
  let y := V * (1000 * (S-a))^3
  decide ((m-d)^3 * (256*S^3) ≤ y ∧ y ≤ (m+d)^3 * (256*S^3))

def insideMass (m d b : Int) : Bool :=
  decide ((m-d)*S ≤ 1000*b ∧ 1000*b ≤ (m+d)*S)

abbrev Row := Int × Int × Int

def summary (V m d : Int) (rs : List Row) : Nat × Nat × Nat × Nat × Nat × Nat :=
  (rs.length,
   rs.countP (fun p => insideCube V m d p.1),
   rs.countP (fun p => insideMass m d p.2.1),
   rs.countP (fun p => insideMass m d p.2.2),
   rs.countP (fun p => insideCube V m d p.1 && insideMass m d p.2.1),
   rs.countP (fun p => decide (0 < p.1)))

def extra (m d : Int) (rs : List (Int × Int)) : Nat × Nat × Nat :=
  (rs.length, rs.countP (fun p => insideMass m d p.1),
    rs.countP (fun p => insideMass m d p.2))

end X6.Rows
