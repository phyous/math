import Std

namespace StudyBarriers

def pow3 : Nat → Int
  | 0 => 1
  | i+1 => 3*pow3 i

def lower (d : Nat → Int) : Nat → Int
  | 0 => 0
  | i+1 => lower d i + d i * pow3 i

theorem positive (i : Nat) : 1 ≤ pow3 i := by
  induction i with
  | zero => simp [pow3]
  | succ i ih => rw [pow3]; omega

/-- Signed ternary differences have magnitude at most two per digit. -/
theorem bound (d : Nat → Int) (hd : ∀ i, -2 ≤ d i ∧ d i ≤ 2) (i : Nat) :
    1-pow3 i ≤ lower d i ∧ lower d i ≤ pow3 i-1 := by
  induction i with
  | zero => simp [pow3,lower]
  | succ i ih =>
    have hp := positive i
    have hs := hd i
    have h1 := Int.mul_nonneg (show 0 ≤ 2-d i by omega) (show 0 ≤ pow3 i by omega)
    have h2 := Int.mul_nonneg (show 0 ≤ 2+d i by omega) (show 0 ≤ pow3 i by omega)
    rw [lower,pow3]
    grind

/-- The sign restriction on the active digit if the higher part vanishes. -/
theorem active (M d P l : Int) (hp : 1 ≤ P) (hd : -2 ≤ d ∧ d ≤ 2)
    (hl : 1-P ≤ l ∧ l ≤ P-1) (hk : 0 < 3*M*P+d*P+l) :
    1 ≤ M ∨ (M = 0 ∧ 0 ≤ d) := by
  have h1 := Int.mul_nonneg (show 0 ≤ 2-d by omega) (show 0 ≤ P by omega)
  by_cases h : M < 0
  · have h2 := Int.mul_nonneg (show 0 ≤ -M-1 by omega) (show 0 ≤ P by omega)
    grind
  by_cases h2 : d < 0
  · have h3 := Int.mul_nonneg (show 0 ≤ -d-1 by omega) (show 0 ≤ P by omega)
    grind
  omega

/-- Lower bound on 3E in the presence of higher digits. -/
theorem large (M l d J u : Rat) (hm : 3 ≤ M) (hl : l ≤ 1)
    (hd : -2 ≤ d ∧ d ≤ 2) (hu : 999 ≤ 10000*u)
    (hj : -u ≤ J ∧ J ≤ u) :
    18 < 100*((3*M-l)*u+3*d*J) := by
  have h1 := Rat.mul_nonneg (show 0 ≤ 3*M-l-8 by grind) (show 0 ≤ u by grind)
  have h2 := Rat.mul_nonneg (show 0 ≤ 2+d by grind) (show 0 ≤ u+J by grind)
  have h3 := Rat.mul_nonneg (show 0 ≤ 2-d by grind) (show 0 ≤ u-J by grind)
  grind

/-- Upper bound on 3E in the small interval around the turn of J. -/
theorem corner (l d J u : Rat) (hl : -1 ≤ l) (hd : 1 ≤ d)
    (hu : 0 ≤ u ∧ 10000*u ≤ 1251) (hj : 1000*J ≤ -123) :
    100*(-l*u+3*d*J) < -18 := by
  have h1 := Rat.mul_nonneg (show 0 ≤ 1+l by grind) hu.1
  have h2 := Rat.mul_nonneg (show 0 ≤ d-1 by grind) (show 0 ≤ -J by grind)
  grind

/-- A small transverse derivative at a large value forces time separation. -/
theorem separation (E slope u : Rat) (hu : 0 ≤ u ∧ 10000*u ≤ 1801)
    (hv : E*100 ≤ -6 ∨ 6 ≤ E*100)
    (hs : -1 ≤ 25*slope ∧ 25*slope ≤ 1) :
    25*(E-u*slope) ≤ -1 ∨ 1 ≤ 25*(E-u*slope) := by
  have h1 := Rat.mul_nonneg hu.1 (show 0 ≤ 1-25*slope by grind)
  have h2 := Rat.mul_nonneg hu.1 (show 0 ≤ 1+25*slope by grind)
  grind

#print axioms positive
#print axioms bound
#print axioms active
#print axioms large
#print axioms corner
#print axioms separation
end StudyBarriers
