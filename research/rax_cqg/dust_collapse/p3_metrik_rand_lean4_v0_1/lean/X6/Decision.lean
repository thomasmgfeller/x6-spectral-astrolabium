import X6.Sample0
import X6.Sample1
import X6.Sample2
import X6.Sample3
import X6.Sample4
import X6.Sample5
/-! Finite-sample target, with no inference to a population probability. -/
namespace X6.Rows

def miss (x : Nat × Nat × Nat × Nat × Nat × Nat) :=
  100*x.2.1 < 95*x.1 ∧ 100*x.2.2.1 < 95*x.1 ∧ 100*x.2.2.2.1 < 95*x.1

def missExtra (x : Nat × Nat × Nat) :=
  100*x.2.1 < 95*x.1 ∧ 100*x.2.2 < 95*x.1

theorem below_target :
    miss (summary 32000 0 5 sample0) ∧
    miss (summary 28125 250 5 sample1) ∧
    miss (summary 24500 1000 20 sample2) ∧
    miss (summary 18000 4000 80 sample3) ∧
    missExtra (extra 250 5 sample4) ∧
    missExtra (extra 2250 45 sample5) := by
  rw [counts0, counts1, counts2, counts3, counts4, counts5]
  unfold miss missExtra
  decide +kernel

end X6.Rows
