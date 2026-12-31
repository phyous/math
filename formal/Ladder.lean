import Std
namespace StudyLadder
open Lean.Grind
variable {R : Type} [CommRing R]

-- Four times the numerator at zero is N/3. Bounds 0≤z≤u≤1
-- give N≤6. The following comparisons clear the common denominator 12.
def N (u z : R) := 3+u^4+2*u*z^3

theorem low (l z u : R) :
    6*z*u*l^2-N u z*l^4 =
    6*l^2*(z*(u-l)+l*(z-l))+(6-N u z)*l^4 := by
  grind

theorem middle (l z u : R) :
    8*u*l^3-2*u*z^3-N u z*l^4 =
    2*u*(l^3-z^3)+6*l^3*(u-l)+(6-N u z)*l^4 := by
  grind

theorem high (l z u : R) :
    3*l^4+6*u^2*l^2-u^4-2*u*z^3-N u z*l^4 =
    6*u^2*(l^2-u^2)+3*u^4*(1-l^4)+2*u*(u^3-z^3)*(1+l^4) := by
  unfold N
  grind

-- Decomposition of a mixture difference into its three signed gains.
theorem mixture (a b c d p q : R) :
    (1-p)*c+p*d-((1-q)*a+q*b) =
    (1-q)*(c-a)+q*(d-b)+(p-q)*(d-c) := by
  grind

#print axioms low
#print axioms middle
#print axioms high
#print axioms mixture
end StudyLadder
