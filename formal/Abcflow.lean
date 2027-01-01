import Std

namespace StudyAbcflow
open Lean.Grind Lean.Grind.OrderedRing
set_option maxHeartbeats 2500000

-- Four signed lines with one coordinate doubled. These are the
-- diagonal and three off-diagonal Walsh moments of their weights.
variable {R : Type} [CommRing R]
def coeff (d x y z r s : R) := d + r*x + s*y + r*s*z

theorem frameMoments (d x y z : R) :
    let p := coeff d x y z 1 1
    let q := coeff d x y z 1 (-1)
    let r := coeff d x y z (-1) 1
    let s := coeff d x y z (-1) (-1)
    p+q+r+s=4*d ∧ p+q-r-s=4*x ∧ p-q+r-s=4*y ∧ p-q-r+s=4*z := by
  unfold coeff
  grind

-- Combine the three groups in the entry (1,1) and (1,2).
-- In the first equality the coefficients are multiplied by 12,
-- in the second by 10. Each outer product has denominator six.
theorem frameAssembly (a b c x : R) :
    4*(4*(6*a-(a+b+c))+(6*b-(a+b+c))+(6*c-(a+b+c)))=72*a ∧
    4*(2*(3*x)+2*(3*x)+3*x)=60*x := by grind

-- The stress of a signed pair of amplitudes in three orthogonal
-- directions, measured against a traceless test with diagonal p,q,r.
theorem signedKick (a b c p q r : R) (h : p+q+r=0) :
    c*((a+b)^2*p+(a-b)^2*q+(a-b)^2*r)=4*c*a*b*p := by
  have k : r= -p-q := by grind
  rw [k]
  grind

-- Paired normal and amplitude exponent accounting including
-- repeated half-indices.
theorem powers (m : Nat) (h : 2 ≤ m) :
    4*(m/2) - 1 + (4*((m+1)/2) - 1) + 1 = 4*m - 1 := by omega

variable [LE R] [LT R] [Std.IsLinearOrder R] [Std.LawfulOrderLT R] [OrderedRing R]

-- If the two distances to the chosen eigenvalues are within a
-- factor of five and the gap is at least 1/2, then lr ≥ 5/144.
theorem rootGap (l r : R) (hl : l ≤ 5*r) (hr : r ≤ 5*l)
    (hg : 1 ≤ 2*(l+r)) :
    5 ≤ 144*l*r := by
  have q : 0 ≤ (5*l-r)*(5*r-l) := mul_nonneg (by grind) (by grind)
  have a : 0 ≤ (2*(l+r)-1)*(2*(l+r)+1) := mul_nonneg (by grind) (by grind)
  grind

-- Sharp average bound on the inverse distances, in cleared form.
theorem meanBound (x y z a b c l r : R) (h : a*x+b*y+c*z=0)
    (s : a+b+c=1)
    (hx : 0 ≤ a*(1+l*x)*(1-r*x))
    (hy : 0 ≤ b*(1+l*y)*(1-r*y))
    (hz : 0 ≤ c*(1+l*z)*(1-r*z)) :
    l*r*(a*x^2+b*y^2+c*z^2) ≤ 1 := by
  have k : (l-r)*(a*x+b*y+c*z)=0 := by rw [h]; grind
  grind

-- If x and y are the two square-root amplitudes in a diagonal
-- update, this is the bound for the sum of four pulses.
theorem diagonalCost (x y s t u R0 : R) (hs : s+t+u=0) (hu : u ≤ R0)
    (hx : 8*x^2 ≤ 33*R0-32*s) (hy : 8*y^2 ≤ 33*R0-32*t) :
    (2*x+2*y)^2 ≤ 98*R0 := by
  have z : 0 ≤ (x-y)^2 := sq_nonneg
  grind

-- Sum over the three possible positions of the doubled coordinate.
-- There are four signs per position, each pulse having factor 12/√5.
theorem lastScalar (x y z a b c R0 : R) (ht : a+b+c=0) (hr : R0 ≤ 100)
    (hx : 4*x^2 ≤ 9*R0+8*a) (hy : 4*y^2 ≤ 9*R0+8*b)
    (hz : 4*z^2 ≤ 9*R0+8*c) :
    (8*48*(x+y+z))^2 < 5*90^4 := by
  have p : 0 ≤ (x-y)^2 := sq_nonneg
  have q : 0 ≤ (z-y)^2 := sq_nonneg
  have r : 0 ≤ (x-z)^2 := sq_nonneg
  grind

#print axioms frameMoments
#print axioms frameAssembly
#print axioms signedKick
#print axioms powers
#print axioms rootGap
#print axioms meanBound
#print axioms diagonalCost
#print axioms lastScalar
end StudyAbcflow
