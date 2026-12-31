import Std
/- Cleared resonance equations and reduction of the amplitude system.
   The polynomial factor tests and small-amplitude construction are separate. -/
namespace StudyRipples
open Lean.Grind
variable {R : Type} [CommRing R]

def f (p r : R) := r+p*(r^3-r)

theorem collinear (p r g : R) :
    (r-1)*(f p (r+1) - f p r - (2*g+1)) =
    3*(f p r - g^2) + (g*(3*g+2) - (2*g+3)*r) := by
  unfold f
  grind

def squareTriad (r u v g : R) :=
  u * (v*(r^3-g^2)+(g^2-r)*u)^2 - v^3*(g+1)^4*(r^3-r)^2

theorem two (r : R) :
    squareTriad r (4*r^2+11) 3 2 =
    4*(r^8-32*r^7-266*r^6-504*r^5+3003*r^4-1848*r^3+
        3626*r^2-1936*r+2816) := by
  unfold squareTriad
  grind

theorem three (r : R) :
    squareTriad r (5*r^2+19) 4 3 =
    5*(r^8-90*r^7-1210*r^6-2322*r^5+26904*r^4-12654*r^3+
        62490*r^2-19494*r+69255) := by
  unfold squareTriad
  grind

-- The three scaled amplitude equations imply equal modal energies
-- as soon as the linear shift is nonzero.
theorem balances (s c b e d₁ d₂ d₃ : R) :
    ((2*s*d₂*b + c*e)*b - (2*s*d₁ + c*b*e) = 2*s*(d₂*b^2-d₁)) ∧
    ((2*s*d₃*e + c*b)*e - (2*s*d₁ + c*b*e) = 2*s*(d₃*e^2-d₁)) := by
  grind

theorem jacobian (u v w : R) :
    ((u+v-w) + (u-v+w) = 2*u) ∧
    ((u+v-w) - (u-v-w) = 2*v) ∧
    ((u-v+w) - (u-v-w) = 2*w) := by grind

#print axioms collinear
#print axioms two
#print axioms three
#print axioms balances
#print axioms jacobian
end StudyRipples
