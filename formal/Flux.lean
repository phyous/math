import Std

namespace StudyFlux
open Lean.Grind Lean.Grind.OrderedRing
set_option maxHeartbeats 2000000

variable {R : Type} [CommRing R]

-- Endpoint squared norms a,b, correlations f,g. d is integrated
-- dissipation in norm-squared units and q its two-point analogue.
theorem energyDefect (a b f g d q : R) :
    2*(b-g)-2*(a-f)+2*(a-b-d)+2*(d-q) = -2*(g-f+q) := by grind

-- Tensor reduction in (6). bp means r B'(r), lp means r L'(r).
theorem angularReduction (a b c bp l lp m : R)
    (ht : a+3*b+2*c=0) (hd : bp+2*b+2*c=0)
    (hl : l=6*(a+b+2*c)) (h : lp= -12*bp) (hm : m=l+4*(b+2*c)) :
    l= -12*b ∧ 3*m=4*l+lp := by grind

-- Trace-free strain eigenvalues a,b and -(a+b).
theorem strainDiscriminant (a b : R) :
    (a^2+b^2+(a+b)^2)^3 - 54*(a*b*(a+b))^2 =
    2*((a-b)*(2*a+b)*(a+2*b))^2 := by grind

-- The integrated cubic tr(S^3)-tr(S O^2), with tr(S^3)=3 det S
-- and the zero integral of tr((S+O)^3) as hypotheses.
theorem cubic (a b d : R) (ht : a=3*d) (hz : a+3*b=0) :
    3*(a-b)=12*d := by grind

-- Maximum value in (14), with a=A e^(5/4), b=B0 e^(3/4).
theorem value (a b z x : R)
    (hz : 4*z^3=a+3*b*z^2) (hx : b*z^2=a*x) :
    2*(-2*z^4+2*a*z+2*b*z^3)=a*z*(3+x) := by
  have h : (4*z^3)*z=(a+3*b*z^2)*z := by rw [hz]
  have j : (b*z^2)*z=(a*x)*z := by rw [hx]
  grind

-- Eliminate z in (14) with q=e^(1/4), before division by A^2 q^6.
theorem eliminate (a b z q x : R)
    (hz : 4*z^3=a*q^5*(1+3*x)) (hx : b*z^2=a*x*q^2) :
    a^2*q^6*(b^3*q^4*(1+3*x)^2-16*a*x^3)=0 := by
  have i : (4*z^3)^2*b^3=(a*q^5*(1+3*x))^2*b^3 := by rw [hz]
  have j : (b*z^2)^3=(a*x*q^2)^3 := by rw [hx]
  grind

-- Three rational terms of j' over denominator 32(x+3)(1+3x)^2.
theorem derivative (x : R) :
    (1+3*x)^2-3*(x+3)*(1+3*x)-8*(x+3)= -32*(1+x) := by grind

variable [LE R] [LT R] [Std.IsLinearOrder R] [Std.LawfulOrderLT R] [OrderedRing R]

theorem strainBound (a b : R) :
    54*(a*b*(a+b))^2 ≤ (a^2+b^2+(a+b)^2)^3 := by
  have h : 0 ≤ ((a-b)*(2*a+b)*(a+2*b))^2 := sq_nonneg
  have e := strainDiscriminant a b
  grind

-- The two contributions after Holder in (10), cleared by 9.
theorem absorb (y : R) (ha : 0 ≤ y) (hb : y ≤ 1) :
    (3-y)^2+5*y ≤ 9 := by
  have h : 0 ≤ y*(1-y) := mul_nonneg ha (by grind)
  grind

-- The positive stationary point really is the global maximum.
theorem maximum (a b z t : R) (ht : 0 ≤ t) (hz : 0 ≤ z)
    (ha : 3*b ≤ 4*z) (h : a=4*z^3-3*b*z^2) :
    -2*t^4+2*a*t+2*b*t^3 ≤ -2*z^4+2*a*z+2*b*z^3 := by
  have i : 0 ≤ (4*z-3*b)*(t+2*z) := mul_nonneg (by grind) (by grind)
  have j : 0 ≤ t*z := mul_nonneg ht hz
  have k : 0 ≤ t^2 := sq_nonneg
  have l : 0 ≤ z^2 := sq_nonneg
  have m : 0 ≤ t^2+2*z*t+3*z^2-b*(t+2*z) := by grind
  have n : 0 ≤ (t-z)^2*(t^2+2*z*t+3*z^2-b*(t+2*z)) :=
    mul_nonneg sq_nonneg m
  rw [h]
  grind

#print axioms energyDefect
#print axioms angularReduction
#print axioms strainDiscriminant
#print axioms cubic
#print axioms value
#print axioms eliminate
#print axioms derivative
#print axioms strainBound
#print axioms absorb
#print axioms maximum
end StudyFlux
