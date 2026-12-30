import Std

/- Algebra of the restored-edge instability and of the two timing corrections.
   Existence of the nonlinear separating trajectory is a written result. -/
namespace StudyTwist
open Lean.Grind
variable {R : Type} [CommRing R]

-- The defect growth rate and bulk recurrence agree at r=1/3.
theorem mode (r : R) :
    (r^2+1-2*r) - r*(2-2*r) = (3*r-1)*(r-1) := by
  grind

-- At either joining site a uniform linear profile is harmonic.
-- The cubic correction below has second difference proportional to j.
def correction (j : R) := j^3 - j

theorem localProfile (j : R) :
    correction (j-1) - 2*correction j + correction (j+1) = 6*j := by
  unfold correction
  grind

-- Telescoping geometric moments on the two sides of the broken link.
def H (j : R) := 2*j + 1
def G (j : R) := 4*j^3+6*j^2+8*j+9

theorem geometric (j : R) :
    (3*H j-H (j+1)=4*j) ∧ (3*G j-G (j+1)=8*correction j) ∧
    (H (1:R)=3) ∧ (G (1:R)=27) := by
  unfold G H correction
  grind

-- c is the advance, D the edge angle and E its time derivative.
-- On the LHS the upper and lower brackets are the defect and the
-- weighted bulk projections, both scaled by 16.
theorem advance (c D E : R) :
    (32*c*D - 16*c^2*E) - (24*D + (18-24*c)*E) =
    8*(4*c-3)*D - ((4*c-3)^2+9)*E := by
  grind

-- With cosines at least 99/100, the bulk derivative at the
-- three-quarter bound is strictly smaller than the center derivative
-- times three quarters. Both sides are scaled by 800.
theorem cone :
    800 + 600 - 12*99 < 12*99 - 900 := by decide

#print axioms mode
#print axioms localProfile
#print axioms geometric
#print axioms advance
#print axioms cone
end StudyTwist
