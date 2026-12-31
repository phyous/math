import Std

namespace StudyLattice

open Lean.Grind
variable {R : Type} [CommRing R]

-- Identity for the local divisor-weighted generating function.
def den (a t : R) := 1-a*t+t^2

theorem euler (a x t : R) :
    den a (x*t) - x*den a t = (1-x)*(1-x*t^2) := by
  dsimp [den]
  grind

-- Transformation of the oriented derivative term under a common map.
theorem bracket (a b c d ux uy vx vy : R) :
    (a*ux+b*uy)*(c*vx+d*vy) - (c*ux+d*uy)*(a*vx+b*vy)
    = (a*d-b*c)*(ux*vy-uy*vx) := by
  grind

-- A^2 = (7 B + 2 I)/9 where A,B are the index 2 and 4 averages.
-- Clear both filter denominators. This identity applies to values
-- f,Af,Bf of the raw data.
theorem three_levels (f af bf aaf : R)
    (h : 9*aaf = 7*bf + 2*f) :
    9*(43*43691*f - (8*43691 + 43*256)*af + 8*256*aaf) =
    (9*43*43691+2*8*256)*f - 9*(8*43691+43*256)*af + 7*8*256*bf := by
  grind

def clear (x : Rat) := (43-8*x)*(43691-256*x)

theorem filter_values :
    clear ((16+1/8:Rat)/3) = 0 ∧
    clear ((512+1/256:Rat)/3) = 0 ∧
    0 < clear ((8+1/4:Rat)/3) := by
  decide +kernel

theorem no_zero (x : Rat) (h : x ≤ 1) : clear x > 0 := by
  exact Rat.mul_pos (show 0 < 43-8*x by grind) (show 0 < 43691-256*x by grind)

#print axioms euler
#print axioms bracket
#print axioms three_levels
#print axioms filter_values
#print axioms no_zero
end StudyLattice
