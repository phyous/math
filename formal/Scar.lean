import Std

namespace StudyScar
open Lean.Grind

variable {R : Type} [CommRing R]

-- Opposite site signs. Components are unnormalized, XY maps
-- |+-> and |-+> to |00>. The first-order amplitude is (b-a)*s.
theorem pair (s a b : R) :
    s*(1-a)*(1+b)-s*(1+a)*(1-b) = 2*s*(b-a) := by
  grind

-- The real and imaginary parts of twice alpha use a relative sign s.
theorem oscillation (s c d : R) (sgn : s^2 = 1) (unit : c^2+d^2 = 1) :
    ((1+s)*c)^2+((s-1)*d)^2 = 2*(1+s*(c^2-d^2)) := by
  grind

-- X=|dx|^2, Y=|alpha z|^2, C=Re(dx conjugate(alpha z)),
-- Z=|z|^2. The last two hypotheses are squares.
theorem leakage (x y c z : Rat)
    (hx : 0 ≤ x) (hy : 0 ≤ y) (bound : y ≤ z)
    (plus : 0 ≤ x+4*c+4*y) (minus : 0 ≤ x-2*c+y) :
    x+z ≤ 2*(x+2*c+y+2*z) ∧ x+2*c+y+2*z ≤ 4*(x+z) := by
  grind

def weighted : List (R × R) → R
  | [] => 0
  | (w,x) :: l => w*x + weighted l

-- Abel summation for any finite list of weights and matrix coefficients.
def byParts (p u : R) : List (R × R) → R
  | [] => u*p
  | (w,x) :: l => u*(p-x)+byParts x (u+w) l

theorem summation (l : List (R × R)) (p u : R) :
    byParts p u l = u*p + weighted l := by
  induction l generalizing p u with
  | nil => dsimp [byParts,weighted]; grind
  | cons a l ih =>
    cases a with
    | mk w x =>
      simp only [byParts,weighted,ih]
      grind

theorem contraction (v step w : R) :
    v^2-(v-step*w)^2 = step*w*(2*v-step*w) := by
  grind

#print axioms pair
#print axioms oscillation
#print axioms leakage
#print axioms summation
#print axioms contraction
end StudyScar
