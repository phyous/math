import Std

namespace StudyTransport
open Lean.Grind Lean.Grind.OrderedRing
set_option maxHeartbeats 2000000

-- Operators need not commute. This is twice the Itô correction in (17).
theorem itoCoordinates {A : Type} [Ring A] (d b : A) :
    (d+b)*(d+b)+d*d-d*(d+b)-d*(d+b)=b*b+(b*d-d*b) := by
  grind

variable {R : Type} [CommRing R]

-- Restricted to the two axes' plane, square of the difference
-- of the rank-one orthogonal projections at angle (c,s).
theorem planeSquare (c s : R) (h : c^2+s^2=1) :
    (1-c^2)^2+(c*s)^2=s^2 ∧
    (1-c^2)*(-c*s)+(-c*s)*(-s^2)=0 ∧
    (c*s)^2+s^4=s^2 := by
  have hc : 1-c^2=s^2 := by grind
  rw [hc]
  have he : s^2*(c^2+s^2)=s^2 := by rw [h]; grind
  grind

-- A product of two Brownian modes: the second level on [s,t] differs
-- from the sum on [s,b],[b,t] by x*y. u is the state at s,
-- h its first increment and j the increment in the second input.
theorem sewingCancellation (u h j x y q r : R) :
    u*(q+r+x*y) - u*q - (u+h)*r - j*y
    = -(j-u*x)*y-h*r := by grind

variable [LE R] [LT R] [Std.IsLinearOrder R] [Std.LawfulOrderLT R] [OrderedRing R]

-- (16) after clearing lengths. a,b are squared lengths, d their
-- dot product and z the common transverse signed component.
theorem shiftedGap (a b d z : R) (h : z^2 ≤ a) (k : 0 ≤ a*b-d^2) :
    z^2*(a*b-d^2) ≤ a*b*(a+b-2*d) := by
  have hz : 0 ≤ z^2 := sq_nonneg
  have ha : 0 ≤ a := by grind
  have i : 0 ≤ (a-z^2)*(a*b-d^2) := mul_nonneg (by grind) k
  have j : 0 ≤ a*(b-d)^2 := mul_nonneg ha sq_nonneg
  grind

-- Standard deviation at a material point times the martingale
-- moment cost is a. Isolate the derivative increment y from its
-- dependence on the full flow derivative.
theorem derivativeAbsorb (a b y : R) (hy : 0 ≤ y) (ha : 2*a ≤ 1)
    (h : y ≤ a*(y+b)) : y ≤ 2*a*b := by
  have v : 0 ≤ y*(1-2*a) := mul_nonneg hy (by grind)
  grind

-- Budget at each later block, with k the normalized squared energy
-- and q the squared energy of the compact seed.
theorem pressureBudget (l r k q : R) (hl : 0 ≤ l) (h : l ≤ r)
    (he : l*k ≤ q*r) : l^2*(1+k) ≤ r*l*(1+q) := by
  have v : 0 ≤ l*(r+q*r-l-l*k) := mul_nonneg hl (by grind)
  grind

-- At most r² total duration by telescoping this inequality for
-- successive scales l and l*rho. The proof allows rho up to 1/2.
theorem durationStep (l rho d : R) (h : 8*d ≤ 5) (k : 4*rho^2 ≤ 1) :
    d*l^2+(l*rho)^2 ≤ l^2 := by
  have v : 0 ≤ l^2*(1-d-rho^2) := mul_nonneg sq_nonneg (by grind)
  grind

#print axioms itoCoordinates
#print axioms planeSquare
#print axioms sewingCancellation
#print axioms shiftedGap
#print axioms derivativeAbsorb
#print axioms pressureBudget
#print axioms durationStep
end StudyTransport
