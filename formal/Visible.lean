import Std

/-!
Two viewpoints separated by a single horizontal grid step.
For the primes 3 and 5, count allowed pairs in a fundamental cell.
Then take cyclic differences and reduce the associated intensity polynomial.
-/
namespace StudyVisible
open Lean.Grind
set_option maxHeartbeats 5000000

def kept (x y : Nat) : Bool :=
  !((x%3 < 2 && y%3 == 0) || (x%5 < 2 && y%5 == 0))

def column (x : Nat) : Nat :=
  ((List.range 15).filter (kept x)).length

def counts := [8,8,15,10,10,12,8,10,15,10,8,12,10,10,15]

theorem direct : (List.range 15).map column = counts ∧ counts.sum = 161 := by
  decide +kernel

def difference (i : Nat) : Nat :=
  ((List.range 15).map fun j =>
    counts[j]! * counts[(j+i)%15]!).sum

theorem pairs : (List.range 15).map difference =
    [1819,1696,1680,1785,1696,1712,1802,1680,1680,1802,1712,1696,1785,1680,1696] := by
  decide +kernel

def cyc {R : Type} [CommRing R] (z : R) : R :=
  z^8-z^7+z^5-z^4+z^3-z+1

def intensity {R : Type} [CommRing R] (z : R) : R :=
  1819+1696*z+1680*z^2+1785*z^3+1696*z^4+1712*z^5+1802*z^6+
    1680*z^7+1680*z^8+1802*z^9+1712*z^10+1696*z^11+
    1785*z^12+1680*z^13+1696*z^14

theorem reduction {R : Type} [CommRing R] (z : R) (hz : cyc z = 0) :
    intensity z = 2+z^6+z^9 := by
  let q := 1696*z^6+3376*z^5+5161*z^4+5161*z^3+5193*z^2+3513*z+1817
  calc
    _ = 2+z^6+z^9+q*cyc z := by unfold intensity cyc; dsimp [q]; grind
    _ = _ := by rw [hz]; grind

-- With the incorrect local entry the numerator would be 2+z^3+z^12.
-- The two answers cannot agree at a primitive fifteenth root in characteristic zero.
theorem distinguish {R : Type} [CommRing R] (z : R) (hz : cyc z = 0) :
    ((2+z^6+z^9)-(2+z^3+z^12))^2 = 5 := by
  have h : z^12+z^9+z^6+z^3+1 = 0 := by
    calc
      _ = cyc z * (z^4+z^3+z^2+z+1) := by unfold cyc; grind
      _ = 0 := by rw [hz]; grind
  calc
    _ = 5 + (z^12+z^9+z^6+z^3+1)*(z^12-3*z^9+z^6+7*z^3-5) := by grind
    _ = _ := by rw [h]; grind

#print axioms direct
#print axioms pairs
#print axioms reduction
#print axioms distinguish
end StudyVisible
