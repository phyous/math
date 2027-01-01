import Std

namespace StudyCloud
open Lean.Grind Lean.Grind.OrderedRing
set_option maxHeartbeats 2000000
variable {R : Type} [CommRing R]

-- Factors of 8 clear denominators. The single-point weight is 3(1-P₄).
theorem spectralWeight (x : R) :
    15*(1+7*x^2)*(1-x^2)=3*(8-(35*x^4-30*x^2+3)) := by grind

-- Four times the real trace of the product of two spin projections in a
-- frame with first normal (0,0,1), second normal (a,b,t).
theorem spinOverlap (a b t : R) (h : a^2+b^2+t^2=1) :
    (1-a^2)+(1-b^2)+2*t=(1+t)^2 := by grind

-- Uniform [-1,1] even moments give E s, E x²s, E x⁴s for the
-- spectral trace s. All claims are cleared rational identities.
theorem sphericalMoments :
    15*(105+6*35-7*21)=8*105*3 ∧
    15*(105+6*63-7*45)=8*315 ∧
    15*(63+6*45-7*35)*21=8*315*11 := by decide

-- Conditional on inner product t. After averaging the second
-- direction on a circle, m2=E[s(x)y²], m4=E[s(x)y⁴].
theorem pairAverage (t m2 m4 : R)
    (h2 : m2=t^2+(1-t^2))
    (h4 : 21*m4=11*t^4+30*t^2*(1-t^2)+12*(1-t^2)^2) :
    15*(3+6*m2-7*m4)=72+(35*t^4-30*t^2+3) := by grind

-- The local test at the origin works with no preferred direction.
-- The two Jacobian terms of the curl use the shift and its derivative.
theorem localTest (a b c : R) :
    (b-(-b))*b+(c-(-c))*c+(a-(-a))*a=2*(a^2+b^2+c^2) := by grind

-- Evaluate the exact Gaussian-window polynomial after changing
-- variables to y = 1-t. This is the integrand before the exponential,
-- scaled by 32 for the independent moment recurrence.
theorem windowPolynomial (y : R) :
    (75+35*(1-y)^4-30*(1-y)^2)*(2-y)^2=
      320-640*y+1120*y^2-1360*y^3+880*y^4-280*y^5+35*y^6 := by grind

variable [LE R] [LT R] [Std.IsLinearOrder R] [Std.LawfulOrderLT R] [OrderedRing R]
-- On the support set 0 ≤ y=1-t ≤ 2, the normalized angular factor
-- f=(9+P₄(t))(1+t)²/4 lies between 10-20y and 10.
theorem angularBound (t : R) (h : -1 ≤ t) (k : t ≤ 1) :
    let F := (75+35*t^4-30*t^2)*(1+t)^2
    320-640*(1-t) ≤ F ∧ F ≤ 320 := by
  have p : 0 ≤ (1-t)*(1+t) := mul_nonneg (by grind) (by grind)
  have b : 0 ≤ (1-t)^2 := sq_nonneg
  have a : 0 ≤ (5+35*t^2)*(1-t^2) := mul_nonneg (by have : 0 ≤ t^2 := sq_nonneg; grind) (by grind)
  have d : 0 ≤ (1-t)*(3+t) := mul_nonneg (by grind) (by grind)
  have L : 0 ≤ (1-t^2)^2 := sq_nonneg
  have u : 0 ≤ (5+35*t^2)*(1-t^2)*(1+t)^2 := mul_nonneg a sq_nonneg
  have v : 0 ≤ (5+35*t^2)*(1-t^2)*((1-t)*(3+t)) := mul_nonneg a d
  dsimp
  constructor <;> grind

#print axioms spectralWeight
#print axioms spinOverlap
#print axioms sphericalMoments
#print axioms pairAverage
#print axioms localTest
#print axioms windowPolynomial
#print axioms angularBound
end StudyCloud
