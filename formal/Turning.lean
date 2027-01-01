import Std

namespace StudyTurning
open Lean.Grind Lean.Grind.OrderedRing
set_option maxHeartbeats 2600000
variable {R : Type} [CommRing R]

-- The resolvent difference on each spectral value of M, denominators cleared.
theorem resolventIncrement (t a m : R) :
    t*(1+a*m)-a*(1+t*m)=t-a := by grind

-- Cancellation between the local potential and symmetric integral kernel.
theorem nonlocalGround (u v k : R) :
    2*k*u*v-k*u^2-k*v^2 = -k*(u-v)^2 := by grind

-- Contact limit, multiplied by the limiting inverse denominator.
theorem contactResponse (t a g b : R) :
    (t*g-a*b)*g - t*g^2 = -a*b*g := by grind

-- The gap between the target in (26) and the result of inserting the
-- trial. q is p², a is t0, U is α², b=d_b, g=d_t, E=A0/L².
-- u is sqrt(D) e and w is e². Multiply through by X².
theorem finiteBalance (q a U g b E u w : R) :
    (q+U)^2*b - (q+a)*(q+U)*(b-(E+4*u+w))
    - ((q+U)^2*g - 2*(q+a)*(q+U)*(g-u)
        + (q+a)*((q+a)*g-a*b+E+q*(E+2*u+w)))
    = (U-a)^2*(b-g) + (q+a)*(U*b-E) + (q+a)*U*(E+2*u+w) := by grind

variable [LE R] [LT R] [Std.IsLinearOrder R] [Std.LawfulOrderLT R] [OrderedRing R]

-- Cauchy bound y² ≤ z*r and strictly positive coupled remainder S-q*z.
-- This is (12) after multiplication by p² times the denominator.
theorem thresholdResponse (q a y z r S g D : R)
    (hq : 0 < q) (ha : 0 < a) (hr : 0 < r)
    (cauchy : y^2 ≤ z*r) (gap : q*z < S)
    (split : (q+a)*r = q*g+a*D) :
    -(a*D)*S < q*(S*g-(q+a)*y^2) := by
  have t : 0 < q+a := by grind
  have qt := mul_pos hq t
  have e := mul_nonneg (show 0 ≤ q*(q+a) by grind) (show 0 ≤ z*r-y^2 by grind)
  have f := mul_pos (mul_pos t hr) (show 0 < S-q*z by grind)
  have h : (q+a)*r*S = (q*g+a*D)*S := by rw [split]
  grind

theorem finiteResponse (q a U g b E u w : R)
    (t : 0 ≤ q+a) (hu : 0 ≤ U) (h : g ≤ b)
    (budget : E ≤ U*b) (errors : 0 ≤ E+2*u+w) :
    (q+U)^2*g - 2*(q+a)*(q+U)*(g-u)
        + (q+a)*((q+a)*g-a*b+E+q*(E+2*u+w))
    ≤ (q+U)^2*b - (q+a)*(q+U)*(b-(E+4*u+w)) := by
  have l := finiteBalance q a U g b E u w
  have x := mul_nonneg (show 0 ≤ (U-a)^2 from sq_nonneg)
    (show 0 ≤ b-g by grind)
  have y := mul_nonneg t (show 0 ≤ U*b-E by grind)
  have z := mul_nonneg (mul_nonneg t hu) errors
  grind

-- Rounding down the analytic finite lower bound in (27) still gives 2.81.
-- db ≥ 2777/10000, δ ≤ 35/10^6, B ≤ 180006/10^5, angular factor ≥ 6873/1000.
theorem finiteAmplification :
    (2:Nat) * (5873 * 277700 - 6873 * 35) * 100 >
    181 * 180006 * 10000 := by decide +kernel

#print axioms resolventIncrement
#print axioms nonlocalGround
#print axioms contactResponse
#print axioms finiteBalance
#print axioms thresholdResponse
#print axioms finiteResponse
#print axioms finiteAmplification
end StudyTurning
